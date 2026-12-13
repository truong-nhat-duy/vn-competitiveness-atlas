import pandas as pd
import os

BASE = r"d:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\02. Trade_project\vn_competitiveness_atlas"
ves = pd.read_csv(os.path.join(BASE, "data/processed/ves_industry_region_year.csv"))
print("=== VES BY YEAR (2015-2024) ===")
print(ves.groupby("year").agg(
    n_firms=("n_firms", "sum"),
    n_fdi=("n_fdi", "sum"),
    n_soe=("n_soe", "sum"),
    total_labor=("total_labor", "sum"),
    total_rev_bVND=("total_revenue_bVND", "sum"),
))

print("\n=== VES BY REGION (2024) ===")
v24 = ves[ves["year"] == 2024].groupby("region").agg(
    n_firms=("n_firms", "sum"),
    n_fdi=("n_fdi", "sum"),
    total_labor=("total_labor", "sum"),
    total_rev_bVND=("total_revenue_bVND", "sum"),
)
v24["fdi_pct"] = (v24["n_fdi"] / v24["n_firms"] * 100).round(2)
v24["rev_per_worker_mVND"] = (v24["total_rev_bVND"] * 1000 / v24["total_labor"]).round(2)
print(v24.sort_values("total_rev_bVND", ascending=False))

wdi = pd.read_csv(os.path.join(BASE, "data/raw_public/wb_wdi_macro_2015_2024.csv"))
vnm = wdi[wdi["iso3"] == "VNM"].pivot(index="year", columns="indicator", values="value")
print("\n=== WDI VNM (2015, 2019, 2024) ===")
print(vnm.loc[[2015, 2019, 2023, 2024]].round(2).T)
