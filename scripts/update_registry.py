import csv
import os

BASE = r"d:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\02. Trade_project\vn_competitiveness_atlas"

reg = [
    ("intl_atlas_rows", "161531", "rows", "data/processed/intl_country_year_benchmarks.csv", "2026-12-13", "13 countries HS92 HS4 2015-2024"),
    ("ves_obs_total", "5481198", "firm-years", "data/processed/ves_industry_region_year.csv", "2026-12-13", "VES 2015-2024 excl 2020"),
    ("ves_firms_total", "1076926", "firms", "data/processed/ves_industry_region_year.csv", "2026-12-13", "Unique firms across VES 2015-2024"),
    ("ves_agg_rows", "4059", "rows", "data/processed/ves_region_vsic2_lq.csv", "2026-12-13", "VSIC-2 x 6 regions x 9 years"),
    ("vietfin_firms", "1970", "firms", "data/processed/vietfin_industry_master.csv", "2026-12-13", "HOSE HNX UPCOM listed firms"),
    ("wdi_rows", "777", "rows", "data/processed/wdi_macro_benchmarks.csv", "2026-12-13", "World Bank WDI/WGI 7 indicators"),
    ("crosswalk_unmatched_pct", "42.16", "%", "data/processed/merged_hs4_ves_panel.csv", "2026-12-13", "Unmatched HS4 rows on HS2-VSIC2"),
    ("vn_export_2024_usd_b", "445.17", "USD billion", "data/processed/intl_country_year_benchmarks.csv", "2026-12-13", "Vietnam 2024 total exports"),
    ("vn_export_2015_usd_b", "180.64", "USD billion", "data/processed/intl_country_year_benchmarks.csv", "2026-12-13", "Vietnam 2015 total exports"),
    ("vn_gdp_pc_2015", "2577.57", "USD 2015", "data/raw_public/wb_wdi_macro_2015_2024.csv", "2026-12-13", "Vietnam GDP per capita 2015"),
    ("vn_gdp_pc_2024", "4012.51", "USD 2015", "data/raw_public/wb_wdi_macro_2015_2024.csv", "2026-12-13", "Vietnam GDP per capita 2024"),
    ("vn_trade_pct_2024", "173.89", "%", "data/raw_public/wb_wdi_macro_2015_2024.csv", "2026-12-13", "Vietnam Trade to GDP 2024"),
    ("vn_manuf_pct_2024", "24.33", "%", "data/raw_public/wb_wdi_macro_2015_2024.csv", "2026-12-13", "Vietnam Manufacturing to GDP 2024"),
    ("twfe_m1_n", "3203", "obs", "data/processed/econometrics/model_diversification_hs4.csv", "2026-12-13", "Model 1 FE hs2 + year"),
    ("twfe_m1_density", "1.2849", "prob", "data/processed/econometrics/model_diversification_hs4.csv", "2026-12-13", "SE=0.2977 p=0.0001***"),
    ("twfe_m1_pci", "0.0397", "prob", "data/processed/econometrics/model_diversification_hs4.csv", "2026-12-13", "SE=0.0095 p=0.0002***"),
    ("twfe_m1_lq", "0.0474", "prob", "data/processed/econometrics/model_diversification_hs4.csv", "2026-12-13", "SE=0.0159 p=0.0049**"),
    ("twfe_m1_fdi", "-0.4478", "prob", "data/processed/econometrics/model_diversification_hs4.csv", "2026-12-13", "SE=0.4146 p=0.2867"),
    ("twfe_m1_lnprod", "0.0024", "prob", "data/processed/econometrics/model_diversification_hs4.csv", "2026-12-13", "SE=0.0074 p=0.7454"),
    ("twfe_m2_n", "4054", "obs", "data/processed/econometrics/model_regional_spillover_ves.csv", "2026-12-13", "Model 2 FE reg_ind + year"),
    ("twfe_m2_adj_r2", "0.5955", "R2", "data/processed/econometrics/model_regional_spillover_ves.csv", "2026-12-13", "Adjusted R2"),
    ("twfe_m2_within_r2", "0.0688", "R2", "data/processed/econometrics/model_regional_spillover_ves.csv", "2026-12-13", "Within R2"),
    ("twfe_m2_fdi", "2.4183", "log points", "data/processed/econometrics/model_regional_spillover_ves.csv", "2026-12-13", "SE=0.7509 p=0.0014**"),
    ("twfe_m2_lq", "0.6647", "log points", "data/processed/econometrics/model_regional_spillover_ves.csv", "2026-12-13", "SE=0.2202 p=0.0027**"),
    ("twfe_m2_soe", "2.6369", "log points", "data/processed/econometrics/model_regional_spillover_ves.csv", "2026-12-13", "SE=1.1553 p=0.0229*"),
    ("ml_n_obs", "6826", "obs", "data/processed/ml/ml_model_metrics.csv", "2026-12-13", "Stratified 5-fold CV"),
    ("ml_pos_rate_pct", "5.11", "%", "data/processed/ml/ml_model_metrics.csv", "2026-12-13", "Positive RCA jump rate"),
    ("ml_gb_roc_auc", "0.8383", "AUC", "data/processed/ml/ml_model_metrics.csv", "2026-12-13", "GradientBoosting ROC-AUC"),
    ("ml_gb_pr_auc", "0.2719", "AUC", "data/processed/ml/ml_model_metrics.csv", "2026-12-13", "GradientBoosting PR-AUC"),
    ("ml_rf_roc_auc", "0.8375", "AUC", "data/processed/ml/ml_model_metrics.csv", "2026-12-13", "RandomForest ROC-AUC"),
    ("ml_lr_roc_auc", "0.8213", "AUC", "data/processed/ml/ml_model_metrics.csv", "2026-12-13", "LogisticRegression ROC-AUC"),
    ("unsupervised_n_2024", "1160", "products", "data/processed/ml/eda_summary.csv", "2026-12-13", "HS4 products in 2024"),
    ("dbscan_outliers", "39", "products", "data/processed/ml/vn_products_unsupervised_classified.csv", "2026-12-13", "3.4% density outliers"),
    ("birch_subclusters", "128", "clusters", "data/processed/ml/vn_products_unsupervised_classified.csv", "2026-12-13", "Birch hierarchical subclusters"),
    ("gmm_k3_bic", "8074.57", "BIC", "data/processed/ml/ml_clustering_comparison.csv", "2026-12-13", "Minimum BIC at k=3"),
    ("gmm_k3_sil", "0.3021", "score", "data/processed/ml/ml_clustering_comparison.csv", "2026-12-13", "Silhouette at k=3"),
    ("gmm_k4_sil", "0.3382", "score", "data/processed/ml/ml_clustering_comparison.csv", "2026-12-13", "Maximum Silhouette at k=4"),
    ("shap_cog_mean", "0.1633", "SHAP", "data/processed/ml/shap_cluster_summary.csv", "2026-12-13", "Top SHAP feature for clusters"),
]

fp = os.path.join(BASE, "numbers_registry.csv")
with open(fp, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "value", "unit", "source_file", "run", "note"])
    w.writerows(reg)
print(f"Updated {fp} with {len(reg)} frozen values.")
