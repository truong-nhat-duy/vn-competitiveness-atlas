"""04_merge_and_metrics.py: Tính chỉ số cạnh tranh quốc tế, LQ vùng, Shift-Share và ghép đa nguồn."""
import logging
import os
import sys
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PUB = os.path.join(BASE, "data", "raw_public")
PROC = os.path.join(BASE, "data", "processed")
CFG = os.path.join(BASE, "config")
os.makedirs(PROC, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(os.path.join(PROC, "04_merge_and_metrics.log"), encoding="utf-8"),
              logging.StreamHandler(sys.stdout)],
)


def compute_intl_benchmarks() -> None:
    atlas_fp = os.path.join(RAW_PUB, "atlas_intl_hs4_2015_2024.parquet")
    if not os.path.exists(atlas_fp):
        logging.warning("Missing %s; run 01_fetch_atlas_intl.py first.", atlas_fp)
        return

    df = pd.read_parquet(atlas_fp)
    df["hs2"] = df["code"].astype(str).str.zfill(4).str[:2]
    df["density"] = 1.0 - df["distance"]
    df["has_rca"] = (df["exportRca"] >= 1.0).astype(int)

    # ECI proxy & structural metrics by country x year
    # Weighted average of normalizedPci across products with RCA >= 1
    rca_sub = df[df["exportRca"] >= 1.0].copy()
    rca_sub["w_pci"] = rca_sub["normalizedPci"] * rca_sub["exportValue"]
    country_year = (
        df.groupby(["iso3", "countryName", "regionGroup", "year"], as_index=False)
        .agg(
            total_export_usd=("exportValue", "sum"),
            n_products_exported=("exportValue", lambda s: int((s > 0).sum())),
            n_rca_ge_1=("has_rca", "sum"),
            mean_cog_non_rca=("cog", lambda s: float(s[df.loc[s.index, "exportRca"] < 1.0].mean())),
        )
    )
    pci_agg = (
        rca_sub.groupby(["iso3", "year"], as_index=False)
        .agg(w_pci_sum=("w_pci", "sum"), exp_rca_sum=("exportValue", "sum"))
    )
    pci_agg["weighted_pci_rca"] = pci_agg["w_pci_sum"] / pci_agg["exp_rca_sum"].replace(0, np.nan)
    country_year = country_year.merge(pci_agg[["iso3", "year", "weighted_pci_rca"]], on=["iso3", "year"], how="left")
    assert country_year.duplicated(subset=["iso3", "year"]).sum() == 0
    country_year.to_csv(os.path.join(PROC, "intl_country_year_benchmarks.csv"), index=False, encoding="utf-8-sig")
    logging.info("Saved intl_country_year_benchmarks.csv (%d rows)", len(country_year))

    # Vietnam HS4 panel with next-period RCA transition (t -> t+3) for econometrics
    vn = df[df["iso3"] == "VNM"].sort_values(["code", "year"]).copy()
    vn["rca_lead3"] = vn.groupby("code")["exportRca"].shift(-3)
    vn["gain_rca_lead3"] = ((vn["exportRca"] < 1.0) & (vn["rca_lead3"] >= 1.0)).astype(float)
    vn.loc[vn["rca_lead3"].isna(), "gain_rca_lead3"] = np.nan
    vn.to_parquet(os.path.join(PROC, "vn_hs4_panel_2015_2024.parquet"), index=False)
    logging.info("Saved vn_hs4_panel_2015_2024.parquet (%d rows)", len(vn))


def compute_ves_regional_metrics() -> None:
    ves_fp = os.path.join(PROC, "ves_industry_region_year.csv")
    if not os.path.exists(ves_fp):
        logging.warning("Missing %s; run 02_extract_ves_agg.R first.", ves_fp)
        return

    ves = pd.read_csv(ves_fp, dtype={"vsic2": str})
    ves["vsic2"] = ves["vsic2"].str.zfill(2)

    # Location Quotient (LQ) based on total_labor
    tot_reg = ves.groupby(["region", "year"], as_index=False)["total_labor"].sum().rename(columns={"total_labor": "reg_labor"})
    tot_ind = ves.groupby(["vsic2", "year"], as_index=False)["total_labor"].sum().rename(columns={"total_labor": "ind_labor"})
    tot_nat = ves.groupby("year", as_index=False)["total_labor"].sum().rename(columns={"total_labor": "nat_labor"})

    ves = ves.merge(tot_reg, on=["region", "year"], how="left")
    ves = ves.merge(tot_ind, on=["vsic2", "year"], how="left")
    ves = ves.merge(tot_nat, on="year", how="left")

    share_reg = ves["total_labor"] / ves["reg_labor"].replace(0, np.nan)
    share_nat = ves["ind_labor"] / ves["nat_labor"].replace(0, np.nan)
    ves["lq_labor"] = share_reg / share_nat.replace(0, np.nan)

    ves.to_csv(os.path.join(PROC, "ves_region_vsic2_lq.csv"), index=False, encoding="utf-8-sig")
    logging.info("Saved ves_region_vsic2_lq.csv (%d rows)", len(ves))

    # Merge HS2 <-> VSIC2 crosswalk with Vietnam Trade + VES
    cw_fp = os.path.join(CFG, "crosswalk_hs2_vsic2.csv")
    vn_fp = os.path.join(PROC, "vn_hs4_panel_2015_2024.parquet")
    if os.path.exists(cw_fp) and os.path.exists(vn_fp):
        cw = pd.read_csv(cw_fp, dtype={"hs2": str, "vsic2": str})
        cw["hs2"] = cw["hs2"].str.zfill(2)
        cw["vsic2"] = cw["vsic2"].str.zfill(2)

        vn = pd.read_parquet(vn_fp)
        vn_vsic2 = vn.merge(cw[["hs2", "vsic2"]].drop_duplicates(), on="hs2", how="left")
        unmatched = vn_vsic2["vsic2"].isna().mean()
        logging.info("Crosswalk HS2->VSIC2 unmatched rate on VN HS4 rows: %.2f%%", unmatched * 100)

        # Aggregate VES to national vsic2 x year for HS4 regression
        ves_nat = (
            ves.groupby(["vsic2", "year"], as_index=False)
            .agg(
                nat_firms=("n_firms", "sum"),
                nat_fdi=("n_fdi", "sum"),
                nat_labor=("total_labor", "sum"),
                nat_rev_bVND=("total_revenue_bVND", "sum"),
                max_lq_region=("lq_labor", "max"),
            )
        )
        ves_nat["fdi_share"] = ves_nat["nat_fdi"] / ves_nat["nat_firms"].replace(0, np.nan)
        ves_nat["prod_mVND_worker"] = (ves_nat["nat_rev_bVND"] * 1000) / ves_nat["nat_labor"].replace(0, np.nan)

        merged = vn_vsic2.merge(ves_nat, on=["vsic2", "year"], how="left")

        # ---- Ghep ty so tai chinh DN niem yet (Vietfin) theo (vsic2, year), quan he m:1 ----
        vf_fp = os.path.join(PROC, "vietfin_vsic2_year.csv")
        if os.path.exists(vf_fp):
            vf = pd.read_csv(vf_fp, dtype={"vsic2": str})
            vf["vsic2"] = vf["vsic2"].str.zfill(2)
            vf["year"] = vf["year"].astype(int)
            # Khoa ben phai phai duy nhat -> dam bao m:1 (khong nhan dong)
            assert not vf.duplicated(subset=["vsic2", "year"]).any(), "vietfin_vsic2_year trung khoa"
            vf_cols = [c for c in vf.columns if c.startswith("med_")] + ["n_firms_listed"]

            n_before = len(merged)
            merged = merged.merge(vf[["vsic2", "year"] + vf_cols], on=["vsic2", "year"], how="left")
            assert len(merged) == n_before, "merge Vietfin lam nhan dong (phai la m:1)"

            unm = merged["med_roa"].isna().mean()
            logging.info(
                "Vietfin VSIC2xYear -> merged_hs4_ves_panel: unmatched %.2f%% (%d/%d dong); "
                "matched %d dong tren %d nganh VSIC-2",
                100 * unm, int(merged["med_roa"].isna().sum()), len(merged),
                int(merged["med_roa"].notna().sum()),
                merged.loc[merged["med_roa"].notna(), "vsic2"].nunique(),
            )
        else:
            logging.warning("Thieu %s; bo qua buoc ghep ty so Vietfin.", vf_fp)

        # Khong pha vo cac cot hien co
        for c in ["density", "normalizedPci", "fdi_share", "max_lq_region",
                  "gain_rca_lead3", "exportRca"]:
            assert c in merged.columns, f"Mat cot bat buoc sau khi ghep: {c}"

        merged.to_parquet(os.path.join(PROC, "merged_hs4_ves_panel.parquet"), index=False)
        merged.to_csv(os.path.join(PROC, "merged_hs4_ves_panel.csv"), index=False, encoding="utf-8-sig")
        logging.info("Saved merged_hs4_ves_panel.parquet & .csv (%d rows)", len(merged))


def main() -> None:
    compute_intl_benchmarks()
    compute_ves_regional_metrics()


if __name__ == "__main__":
    main()
