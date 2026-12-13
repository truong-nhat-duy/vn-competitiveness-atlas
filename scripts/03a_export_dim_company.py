"""03a_export_dim_company.py

Xuat `dim_company` (ticker, tax_id) tu vietfin_gold.duckdb ra mot CSV TAM de script R
`03b_vietfin_vsic_crosswalk.R` doc duoc (R 4.5.2 tren may nay KHONG co package `duckdb`).

Luu y rieng tu: tep nay chua tax_id (MST) nen duoc ghi vao thu muc tam
`data/processed/_tmp/` va bi XOA ngay sau khi 03b chay xong. Khong commit, khong
dung lam dau vao cho bat ky output cong bo nao.
"""
import logging
import os
import sys

import duckdb

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP_DIR = os.path.join(BASE, "data", "processed", "_tmp")
os.makedirs(TMP_DIR, exist_ok=True)

GOLD_PATH = (
    r"D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc"
    r"\01. Vietfin_project\vietfin\data\vietfin_gold.duckdb"
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def main() -> None:
    if not os.path.exists(GOLD_PATH):
        logging.error("Khong tim thay DuckDB: %s", GOLD_PATH)
        sys.exit(1)

    con = duckdb.connect(GOLD_PATH, read_only=True)  # read-only: khong ghi de nguon
    dim = con.execute("SELECT ticker, tax_id FROM dim_company").fetchdf()
    # Toan bo 1.970 ticker niem yet + tax_id neu co (de bao cao ty le khop tren ca 2 mau)
    joined = con.execute(
        """
        SELECT m.ticker, m.exchange, d.tax_id
        FROM company_master m
        LEFT JOIN dim_company d ON d.ticker = m.ticker
        """
    ).fetchdf()
    con.close()

    # Kiem tra bat buoc: khoa duy nhat + so dong
    assert len(dim) == 1525, f"dim_company co {len(dim)} dong, ky vong 1525"
    assert dim["ticker"].is_unique, "ticker trong dim_company khong duy nhat"
    assert len(joined) == 1970, f"company_master co {len(joined)} dong, ky vong 1970"
    assert joined["ticker"].is_unique, "ticker trong company_master khong duy nhat"

    out_fp = os.path.join(TMP_DIR, "company_master_taxid.csv")
    joined.to_csv(out_fp, index=False, encoding="utf-8")
    logging.info(
        "Da xuat %d dong (%d co tax_id) -> %s (TEP TAM, se bi xoa boi 03b)",
        len(joined), joined["tax_id"].notna().sum(), out_fp,
    )


if __name__ == "__main__":
    main()
