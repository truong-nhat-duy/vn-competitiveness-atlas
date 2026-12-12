"""06_build_web_data.py: Đóng gói dữ liệu sạch đã tổng hợp thành JSON nhẹ cho website tĩnh (web/data/atlas_bundle.json)."""
import json
import os
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
RAW_PUB = os.path.join(BASE, "data", "raw_public")
OUT_JSON = os.path.join(BASE, "web", "data", "atlas_bundle.json")
os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)


def main() -> None:
    bundle = {"status": "partial", "sources": {}}

    atlas_fp = os.path.join(RAW_PUB, "atlas_intl_hs4_2015_2024.parquet")
    if os.path.exists(atlas_fp):
        df = pd.read_parquet(atlas_fp)
        # Tổng hợp tổng xuất khẩu và số sản phẩm RCA>=1 theo nước x năm
        summary = (
            df.groupby(["iso3", "countryName", "regionGroup", "year"])
            .agg(
                total_export_usd=("exportValue", "sum"),
                n_rca_ge_1=("exportRca", lambda s: int((s >= 1.0).sum())),
                mean_pci_rca=("normalizedPci", lambda s: float(s[df.loc[s.index, "exportRca"] >= 1.0].mean()) if (df.loc[s.index, "exportRca"] >= 1.0).any() else None),
            )
            .reset_index()
        )
        bundle["sources"]["atlas_intl"] = summary.to_dict(orient="records")

    ves_fp = os.path.join(PROC, "ves_industry_region_year.csv")
    if os.path.exists(ves_fp):
        ves = pd.read_csv(ves_fp)
        reg = (
            ves.groupby(["region", "year"])
            .agg(
                n_firms=("n_firms", "sum"),
                n_fdi=("n_fdi", "sum"),
                total_labor=("total_labor", "sum"),
                total_revenue_bVND=("total_revenue_bVND", "sum"),
            )
            .reset_index()
        )
        bundle["sources"]["ves_regions"] = reg.to_dict(orient="records")

    vf_fp = os.path.join(PROC, "vietfin_industry_master.csv")
    if os.path.exists(vf_fp):
        vf = pd.read_csv(vf_fp)
        bundle["sources"]["vietfin_sectors"] = vf.to_dict(orient="records")

    intl_fp = os.path.join(PROC, "intl_country_year_benchmarks.csv")
    if os.path.exists(intl_fp):
        bundle["sources"]["intl_benchmarks"] = pd.read_csv(intl_fp).to_dict(orient="records")

    wdi_fp = os.path.join(RAW_PUB, "wb_wdi_macro_2015_2024.csv")
    if os.path.exists(wdi_fp):
        wdi = pd.read_csv(wdi_fp)
        wdi_piv = wdi.pivot_table(index=["iso3", "year"], columns="indicator", values="value", aggfunc="first").reset_index()
        bundle["sources"]["wb_macro"] = wdi_piv.to_dict(orient="records")

    econ_dir = os.path.join(PROC, "econometrics")
    econ = {}
    for name in ("model_diversification_hs4.csv", "model_regional_spillover_ves.csv"):
        fp = os.path.join(econ_dir, name)
        if os.path.exists(fp):
            econ[name.replace(".csv", "")] = pd.read_csv(fp).to_dict(orient="records")
    if econ:
        bundle["sources"]["econometrics"] = econ

    ml_dir = os.path.join(PROC, "ml")
    ml = {}
    for name in (
        "ml_model_metrics.csv", "ml_feature_importance.csv", "ml_top_predicted_candidates.csv",
        "eda_summary.csv", "ml_clustering_comparison.csv", "natural_cluster_profiles.csv",
        "shap_cluster_summary.csv", "shap_feature_importance.csv",
    ):
        fp = os.path.join(ml_dir, name)
        if os.path.exists(fp):
            ml[name.replace(".csv", "")] = pd.read_csv(fp).to_dict(orient="records")
    if ml:
        bundle["sources"]["ml"] = ml

    if all(k in bundle["sources"] for k in ("atlas_intl", "ves_regions", "vietfin_sectors")):
        bundle["status"] = "complete"

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, indent=2)
    print("Wrote", OUT_JSON)


if __name__ == "__main__":
    main()
