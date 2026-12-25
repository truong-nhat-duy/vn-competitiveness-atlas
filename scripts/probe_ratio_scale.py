"""probe_ratio_scale.py: Kiem tra thang do (don vi) cua cac ty so trong fact_ratio_summary."""
import duckdb

GOLD = (
    r"D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc"
    r"\01. Vietfin_project\vietfin\data\vietfin_gold.duckdb"
)
COLS = ["roa", "roe", "gross_margin", "ebit_margin", "debt_to_equity",
        "asset_turnover", "current_ratio"]
con = duckdb.connect(GOLD, read_only=True)
sel = ", ".join(
    f"MIN({c}) AS min_{c}, MEDIAN({c}) AS med_{c}, MAX({c}) AS max_{c}, COUNT({c}) AS n_{c}"
    for c in COLS
)
df = con.execute(
    f"SELECT {sel} FROM fact_ratio_summary WHERE ratio_type='RATIO_YEAR' "
    "AND year_report BETWEEN 2018 AND 2024"
).fetchdf().T
print(df.to_string())
print("\n-- so dong & ticker theo nam (RATIO_YEAR)")
print(con.execute(
    "SELECT year_report, COUNT(*) n_rows, COUNT(DISTINCT ticker) n_tickers "
    "FROM fact_ratio_summary WHERE ratio_type='RATIO_YEAR' GROUP BY 1 ORDER BY 1"
).fetchdf().to_string())
print("\n-- trung lap (ticker, year_report) trong RATIO_YEAR")
print(con.execute(
    "SELECT COUNT(*) FROM (SELECT ticker, year_report FROM fact_ratio_summary "
    "WHERE ratio_type='RATIO_YEAR' GROUP BY 1,2 HAVING COUNT(*)>1)"
).fetchone()[0])
con.close()
