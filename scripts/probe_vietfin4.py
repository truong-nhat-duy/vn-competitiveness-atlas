"""probe_vietfin4.py: Khao sat schema dim_company, fact_ratio_summary, company_master."""
import duckdb

GOLD = r"D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\data\vietfin_gold.duckdb"
con = duckdb.connect(GOLD, read_only=True)
print(con.execute("SHOW TABLES").fetchdf().to_string())
for t in ("dim_company", "fact_ratio_summary", "company_master"):
    print("\n==", t)
    print(con.execute(f"DESCRIBE {t}").fetchdf()[["column_name", "column_type"]].to_string())
    print("n =", con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
print("\n-- dim_company sample keys")
print(con.execute("SELECT * FROM dim_company LIMIT 3").fetchdf().to_string())
print("\n-- ratio_type")
print(con.execute("SELECT ratio_type, COUNT(*) n, MIN(year_report), MAX(year_report) FROM fact_ratio_summary GROUP BY 1").fetchdf().to_string())
con.close()
