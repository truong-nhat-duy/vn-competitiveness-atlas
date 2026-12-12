"""03_extract_vietfin.py: Tổng hợp dữ liệu BCTC doanh nghiệp niêm yết (Vietfin) theo Ngành (Sector/Industry) x Năm."""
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
BRONZE_DIR = os.path.join(VIETFIN_DIR, "bronze", "financial_statements")

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def main() -> None:
    if not os.path.exists(DUCKDB_PATH):
        logging.error("Không tìm thấy DuckDB tại %s", DUCKDB_PATH)
        sys.exit(1)

    con = duckdb.connect(DUCKDB_PATH, read_only=True)
    master = con.execute(
        "SELECT company_id, ticker, company_name, exchange, sector, industry, status FROM company_master"
    ).fetchdf()
    con.close()
    logging.info("Loaded company_master: %d rows, %d sectors, %d industries",
                 len(master), master["sector"].nunique(), master["industry"].nunique())

    # Lưu bảng phân ngành tóm tắt
    sec_summary = (
        master.groupby(["sector", "industry"], dropna=False)
        .agg(n_listed=("company_id", "count"), exchanges=("exchange", lambda x: ",".join(sorted(set(x)))))
        .reset_index()
    )
    sec_summary.to_csv(os.path.join(OUT_DIR, "vietfin_industry_master.csv"), index=False, encoding="utf-8-sig")

    # Đọc các file ratio/year/*.parquet nếu có
    ratio_files = glob.glob(os.path.join(BRONZE_DIR, "ratio", "year", "*.parquet"))
    if not ratio_files:
        logging.warning("Chưa có file parquet tại %s", os.path.join(BRONZE_DIR, "ratio", "year"))
        return

    ratios = []
    for fp in ratio_files:
        ticker = os.path.basename(fp).split("_")[0]
        try:
            df = pd.read_parquet(fp)
            df["ticker"] = ticker
            ratios.append(df)
        except Exception as exc:
            logging.warning("Skip %s: %s", fp, exc)

    if not ratios:
        return

    all_r = pd.concat(ratios, ignore_index=True)
    merged = all_r.merge(master[["ticker", "sector", "industry", "exchange"]], on="ticker", how="left")
    for col in merged.select_dtypes(include=["object"]).columns:
        merged[col] = merged[col].astype(str)
    out_path = os.path.join(OUT_DIR, "vietfin_ratios_raw_merged.parquet")
    merged.to_parquet(out_path, index=False)
    logging.info("Saved %d ratio rows across %d tickers to %s", len(merged), merged["ticker"].nunique(), out_path)


if __name__ == "__main__":
    main()
