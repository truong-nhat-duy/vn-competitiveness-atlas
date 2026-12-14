"""03_extract_vietfin.py

Tong hop AN DANH ty so tai chinh cua DN niem yet (Vietfin) theo VSIC-2 x Nam.

Thay doi so voi ban cu:
  - Nguon ty so: `fact_ratio_summary` trong `vietfin_gold.duckdb`, loc
    `ratio_type = 'RATIO_YEAR'` va `year_report` 2018-2024.
    KHONG dung bang `financial_ratios` (2.819 dong) vi cac cot bi hoan vi/lech nhan
    (vi du `total_assets` chua 53.02 con `roe_pct` chua 3.2e+10).
  - Phan nganh: ghep crosswalk VSIC-2 tu `vietfin_vsic2_crosswalk.csv`
    (do scripts/03b_vietfin_vsic_crosswalk.R tao), thay cho `sector`/`industry`
    trong `company_master` vi hai cot nay NULL toan bo.
  - Tong hop bang TRUNG VI (robust voi outlier) va chi giu o co
    n_firms_listed >= 3 (k-anonymity) de khong lo danh tinh DN.

Output:
  - data/processed/vietfin_vsic2_year.csv
  - data/processed/vietfin_industry_master.csv (bo sung cot vsic2)
  - data/processed/vietfin_ratios_raw_merged.parquet (giu nguyen hanh vi cu neu co parquet bronze)
"""
import glob
import logging
import os
import sys

import duckdb
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, "data", "processed")
os.makedirs(OUT_DIR, exist_ok=True)

VIETFIN_DIR = r"D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\data"
DUCKDB_PATH = os.path.join(VIETFIN_DIR, "vietfin.duckdb")
GOLD_PATH = os.path.join(VIETFIN_DIR, "vietfin_gold.duckdb")
BRONZE_DIR = os.path.join(VIETFIN_DIR, "bronze", "financial_statements")
CROSSWALK_FP = os.path.join(OUT_DIR, "vietfin_vsic2_crosswalk.csv")

YEAR_MIN, YEAR_MAX = 2018, 2024
K_ANON = 3  # so DN toi thieu moi o (vsic2 x year)

RATIOS = {
    "roa": "med_roa",
    "roe": "med_roe",
    "gross_margin": "med_gross_margin",
    "ebit_margin": "med_ebit_margin",
    "debt_to_equity": "med_debt_to_equity",
    "asset_turnover": "med_asset_turnover",
    "current_ratio": "med_current_ratio",
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(OUT_DIR, "03_extract_vietfin.log"), encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)


def load_crosswalk() -> pd.DataFrame:
    """Doc crosswalk ticker -> vsic2 (khong chua MST/ten DN)."""
    if not os.path.exists(CROSSWALK_FP):
        logging.error("Thieu crosswalk %s; chay truoc scripts/03b_vietfin_vsic_crosswalk.R", CROSSWALK_FP)
        sys.exit(1)
    cw = pd.read_csv(CROSSWALK_FP, dtype={"vsic2": str, "vsic5": str, "prov_base": str})
    assert cw["ticker"].is_unique, "ticker trong crosswalk khong duy nhat"
    cw["vsic2"] = cw["vsic2"].str.zfill(2).where(cw["vsic2"].notna())
    # Mien gia tri: vsic2 phai la 2 ky tu so (hoac NA)
    bad = cw["vsic2"].dropna()
    assert bad.str.fullmatch(r"\d{2}").all(), "vsic2 khong dung dinh dang 2 chu so"
    logging.info("Crosswalk: %d ticker, %d co vsic2 (%.2f%%)",
                 len(cw), cw["vsic2"].notna().sum(), 100 * cw["vsic2"].notna().mean())
    return cw


def build_industry_master(cw: pd.DataFrame) -> None:
    """Giu vietfin_industry_master.csv nhung thay sector/industry (NULL) bang vsic2."""
    con = duckdb.connect(DUCKDB_PATH, read_only=True)
    master = con.execute(
        "SELECT company_id, ticker, exchange, sector, industry, status FROM company_master"
    ).fetchdf()
    con.close()
    assert len(master) == 1970, f"company_master co {len(master)} dong, ky vong 1970"
    logging.info("company_master: %d dong | sector non-null=%d | industry non-null=%d",
                 len(master), master["sector"].notna().sum(), master["industry"].notna().sum())

    n_before = len(master)
    master = master.merge(cw[["ticker", "vsic2", "region", "match_source"]], on="ticker", how="left")
    assert len(master) == n_before, "merge crosswalk lam nhan dong (phai la 1:1)"

    summary = (
        master.groupby(["vsic2", "match_source"], dropna=False)
        .agg(n_listed=("company_id", "count"),
             exchanges=("exchange", lambda x: ",".join(sorted(set(map(str, x))))))
        .reset_index()
        .sort_values(["vsic2", "match_source"])
    )
    fp = os.path.join(OUT_DIR, "vietfin_industry_master.csv")
    summary.to_csv(fp, index=False, encoding="utf-8-sig")
    logging.info("Da ghi %s (%d dong)", fp, len(summary))


def build_vsic2_year(cw: pd.DataFrame) -> None:
    """Tong hop trung vi ty so theo vsic2 x year, loc k-anonymity."""
    if not os.path.exists(GOLD_PATH):
        logging.error("Khong tim thay %s", GOLD_PATH)
        sys.exit(1)

    con = duckdb.connect(GOLD_PATH, read_only=True)
    cols = ", ".join(RATIOS)
    fr = con.execute(
        f"""
        SELECT ticker, CAST(year_report AS INTEGER) AS year, {cols}
        FROM fact_ratio_summary
        WHERE ratio_type = 'RATIO_YEAR'
          AND year_report BETWEEN {YEAR_MIN} AND {YEAR_MAX}
        """
    ).fetchdf()
    con.close()

    # Kiem tra khoa duy nhat (ticker, year)
    assert not fr.duplicated(subset=["ticker", "year"]).any(), "trung khoa (ticker, year) trong RATIO_YEAR"
    assert fr["year"].between(YEAR_MIN, YEAR_MAX).all()
    logging.info("fact_ratio_summary RATIO_YEAR %d-%d: %d dong, %d ticker, %d nam",
                 YEAR_MIN, YEAR_MAX, len(fr), fr["ticker"].nunique(), fr["year"].nunique())

    n_before = len(fr)
    fr = fr.merge(cw[["ticker", "vsic2"]], on="ticker", how="left")  # m:1
    assert len(fr) == n_before, "merge crosswalk lam nhan dong (phai la m:1)"
    unmatched = fr["vsic2"].isna().mean()
    logging.info("Ty le dong ratio khong co vsic2: %.2f%% (%d/%d dong)",
                 100 * unmatched, int(fr["vsic2"].isna().sum()), len(fr))

    fr = fr[fr["vsic2"].notna()].copy()

    agg = (
        fr.groupby(["vsic2", "year"], as_index=False)
        .agg(n_firms_listed=("ticker", "nunique"),
             **{out: (src, "median") for src, out in RATIOS.items()})
    )
    n_all = len(agg)
    agg = agg[agg["n_firms_listed"] >= K_ANON].copy()
    logging.info("Tong hop vsic2 x year: %d o, con %d o sau loc k-anonymity (n >= %d)",
                 n_all, len(agg), K_ANON)

    # Kiem tra mien gia tri cua trung vi (canh bao, khong chan)
    assert agg["med_roa"].between(-1, 1).all(), "med_roa ngoai khoang [-1, 1] - kiem tra don vi"
    for c in ("med_roe", "med_gross_margin", "med_ebit_margin"):
        out_of_range = agg.loc[~agg[c].between(-2, 2), c]
        if len(out_of_range):
            logging.warning("%s co %d o ngoai khoang [-2, 2]: %s", c, len(out_of_range),
                            out_of_range.round(3).tolist())
    assert (agg["med_current_ratio"] >= 0).all(), "med_current_ratio am"
    assert agg.duplicated(subset=["vsic2", "year"]).sum() == 0

    cols_out = ["vsic2", "year", "n_firms_listed"] + list(RATIOS.values())
    fp = os.path.join(OUT_DIR, "vietfin_vsic2_year.csv")
    agg[cols_out].sort_values(["vsic2", "year"]).to_csv(fp, index=False, encoding="utf-8-sig")
    logging.info("Da ghi %s (%d dong, %d nganh VSIC-2, nam %d-%d)",
                 fp, len(agg), agg["vsic2"].nunique(), agg["year"].min(), agg["year"].max())


def build_raw_merged(cw: pd.DataFrame) -> None:
    """Giu hanh vi cu: gop parquet bronze neu co (khong bat buoc)."""
    ratio_files = glob.glob(os.path.join(BRONZE_DIR, "ratio", "year", "*.parquet"))
    if not ratio_files:
        logging.info("Khong co parquet bronze tai %s; bo qua buoc raw_merged.",
                     os.path.join(BRONZE_DIR, "ratio", "year"))
        return
    ratios = []
    for fp in ratio_files:
        ticker = os.path.basename(fp).split("_")[0]
        try:
            df = pd.read_parquet(fp)
            df["ticker"] = ticker
            ratios.append(df)
        except Exception as exc:  # tep hong -> bo qua, ghi canh bao
            logging.warning("Skip %s: %s", fp, exc)
    if not ratios:
        return
    all_r = pd.concat(ratios, ignore_index=True)
    merged = all_r.merge(cw[["ticker", "vsic2", "region"]], on="ticker", how="left")
    for col in merged.select_dtypes(include=["object"]).columns:
        merged[col] = merged[col].astype(str)
    out_path = os.path.join(OUT_DIR, "vietfin_ratios_raw_merged.parquet")
    merged.to_parquet(out_path, index=False)
    logging.info("Da ghi %d dong ratio (%d ticker) -> %s",
                 len(merged), merged["ticker"].nunique(), out_path)


def main() -> None:
    cw = load_crosswalk()
    build_industry_master(cw)
    build_vsic2_year(cw)
    build_raw_merged(cw)


if __name__ == "__main__":
    main()
