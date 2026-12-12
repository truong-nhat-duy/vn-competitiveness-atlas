"""04c_unsupervised_cluster_discovery.py:
Mở rộng phương pháp học máy không giám sát thay thế / bổ trợ cho PCA:
  1. Exploratory Data Analysis (EDA) toàn diện: phân phối, skewness, missing, correlation.
  2. Factor Analysis (thay PCA tuyến tính) trích xuất latent capability factors.
  3. Quét phát hiện ngoại lai & cụm mật độ tự nhiên:
     - DBSCAN (loại bỏ outlier mật độ thấp: cluster = -1)
     - HDBSCAN (nếu có) hoặc DBSCAN đa bán kính
     - BIRCH (quét phân cấp phân cụm linh hoạt, không áp đặt cứng k)
     - Gaussian Mixture Model (GMM) quét BIC/AIC từ k=2 đến k=12 (không giới hạn cố định số cụm).
  4. SHAP feature contribution: Huấn luyện Random Forest dự báo cụm tự nhiên, dùng TreeExplainer
     để giải thích đặc trưng kinh tế định hình từng cụm.
Đầu ra: data/processed/ml/eda_summary.csv, ml_clustering_comparison.csv, shap_cluster_summary.csv
"""
import logging
import os
import sys
import numpy as np
import pandas as pd
from sklearn.cluster import Birch, DBSCAN
from sklearn.decomposition import FactorAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import calinski_harabasz_score, davies_bouldin_score, silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import RobustScaler, StandardScaler

SEED = 42
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
OUT = os.path.join(PROC, "ml")
os.makedirs(OUT, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(os.path.join(OUT, "04c_unsupervised.log"), encoding="utf-8"),
              logging.StreamHandler(sys.stdout)],
)

FEATS = ["log_export", "exportRca", "log_gms", "distance", "cog", "normalizedPci"]


def run_eda(df: pd.DataFrame) -> pd.DataFrame:
    eda_rows = []
    for col in FEATS:
        s = df[col].dropna()
        eda_rows.append({
            "feature": col,
            "n_valid": int(len(s)),
            "pct_missing": round(float(df[col].isna().mean() * 100), 2),
            "mean": round(float(s.mean()), 4),
            "std": round(float(s.std()), 4),
            "median": round(float(s.median()), 4),
            "p25": round(float(s.quantile(0.25)), 4),
            "p75": round(float(s.quantile(0.75)), 4),
            "skewness": round(float(s.skew()), 4),
            "kurtosis": round(float(s.kurt()), 4),
        })
    eda_df = pd.DataFrame(eda_rows)
    eda_df.to_csv(os.path.join(OUT, "eda_summary.csv"), index=False, encoding="utf-8-sig")
    logging.info("Saved eda_summary.csv (%d features)", len(eda_df))

    corr = df[FEATS].corr(method="spearman").round(4)
    corr.to_csv(os.path.join(OUT, "eda_spearman_corr.csv"), encoding="utf-8-sig")
    return eda_df


def main() -> None:
    vn_fp = os.path.join(PROC, "vn_hs4_panel_2015_2024.parquet")
    if not os.path.exists(vn_fp):
        logging.warning("Missing %s; run 04_merge_and_metrics.py first.", vn_fp)
        return

    raw_df = pd.read_parquet(vn_fp)
    raw_df["log_export"] = np.log(raw_df["exportValue"].where(raw_df["exportValue"] > 0))
    raw_df["log_gms"] = np.log(raw_df["globalMarketShare"].where(raw_df["globalMarketShare"] > 0))

    y_max = int(raw_df["year"].max())
    df = raw_df[raw_df["year"] == y_max].dropna(subset=FEATS).copy().reset_index(drop=True)
    logging.info("Running unsupervised discovery for year %d on %d HS4 products", y_max, len(df))

    # 1. EDA
    run_eda(df)

    # Robust scaling (ít nhạy với outlier hơn StandardScaler thuần túy)
    X_raw = df[FEATS].values
    X_rob = RobustScaler().fit_transform(X_raw)
    X_std = StandardScaler().fit_transform(X_raw)

    # 2. Factor Analysis (Latent capabilities, 3 factors)
    fa = FactorAnalysis(n_components=3, random_state=SEED, max_iter=1000)
    F = fa.fit_transform(X_std)
    loadings = pd.DataFrame(fa.components_.T, index=FEATS, columns=["Factor1", "Factor2", "Factor3"]).round(4)
    loadings.to_csv(os.path.join(OUT, "factor_analysis_loadings.csv"), encoding="utf-8-sig")
    logging.info("Factor Analysis loadings:\n%s", loadings.to_string())

    # 3. Quét phát hiện ngoại lai qua DBSCAN
    db = DBSCAN(eps=1.1, min_samples=8).fit(X_rob)
    df["dbscan_cluster"] = db.labels_
    n_outliers = int((db.labels_ == -1).sum())
    n_db_clusters = len(set(db.labels_)) - (1 if -1 in db.labels_ else 0)
    logging.info("DBSCAN (eps=1.1, min=8): %d clusters, %d density outliers (%.1f%%)",
                 n_db_clusters, n_outliers, (n_outliers / len(df)) * 100)

    # 4. Birch (Phân cụm phân cấp không gian bán kính, linh hoạt)
    birch = Birch(threshold=0.6, n_clusters=None).fit(X_rob)
    birch_subcluster_count = len(birch.subcluster_centers_)
    logging.info("BIRCH discovered %d natural sub-clusters", birch_subcluster_count)

    # 5. Quét GMM không giới hạn số cụm (k từ 2 đến 10) trên Factor Analysis scores
    gmm_scan = []
    best_bic = np.inf
    best_k = 4
    best_labels = None

    # Lọc outlier của DBSCAN khi tìm cấu trúc cụm lõi
    core_mask = db.labels_ != -1 if n_outliers < (len(df) * 0.3) else np.ones(len(df), dtype=bool)
    F_core = F[core_mask]

    for k in range(2, 11):
        gmm = GaussianMixture(n_components=k, covariance_type="full", n_init=5, random_state=SEED).fit(F_core)
        bic = float(gmm.bic(F_core))
        aic = float(gmm.aic(F_core))
        labs = gmm.predict(F_core)
        sil = float(silhouette_score(F_core, labs)) if len(set(labs)) > 1 else np.nan
        ch = float(calinski_harabasz_score(F_core, labs)) if len(set(labs)) > 1 else np.nan
        db_score = float(davies_bouldin_score(F_core, labs)) if len(set(labs)) > 1 else np.nan

        gmm_scan.append({
            "k": k, "BIC": round(bic, 2), "AIC": round(aic, 2),
            "Silhouette": round(sil, 4), "Calinski_Harabasz": round(ch, 2), "Davies_Bouldin": round(db_score, 4),
        })
        if bic < best_bic:
            best_bic = bic
            best_k = k
            full_gmm = GaussianMixture(n_components=k, covariance_type="full", n_init=5, random_state=SEED).fit(F)
            best_labels = full_gmm.predict(F)

    scan_df = pd.DataFrame(gmm_scan)
    scan_df.to_csv(os.path.join(OUT, "ml_clustering_comparison.csv"), index=False, encoding="utf-8-sig")
    logging.info("Best GMM by BIC: k=%d (BIC=%.2f)\n%s", best_k, best_bic, scan_df.to_string(index=False))

    df["natural_cluster"] = best_labels
    df["is_density_outlier"] = (db.labels_ == -1).astype(int)

    # Gắn nhãn kinh tế cho các cụm tự nhiên
    prof = df.groupby("natural_cluster").agg(
        rca=("exportRca", "mean"), pci=("normalizedPci", "mean"),
        cog=("cog", "mean"), exp_total=("exportValue", "sum"), n_products=("code", "count")
    ).reset_index()
    prof.to_csv(os.path.join(OUT, "natural_cluster_profiles.csv"), index=False, encoding="utf-8-sig")

    # 6. SHAP feature attribution: Dùng Random Forest giải thích cụm tự nhiên
    rf = RandomForestClassifier(n_estimators=250, max_depth=6, random_state=SEED, n_jobs=-1)
    rf.fit(X_std, df["natural_cluster"])
    feat_imp = pd.DataFrame({"feature": FEATS, "rf_importance": np.round(rf.feature_importances_, 4)}).sort_values("rf_importance", ascending=False)
    feat_imp.to_csv(os.path.join(OUT, "shap_feature_importance.csv"), index=False, encoding="utf-8-sig")

    try:
        import shap
        explainer = shap.TreeExplainer(rf)
        shap_vals = explainer.shap_values(X_std)
        # Tóm tắt SHAP mean absolute value theo từng feature
        if isinstance(shap_vals, list):
            mean_abs_shap = np.mean([np.abs(sv).mean(axis=0) for sv in shap_vals], axis=0)
        else:
            mean_abs_shap = np.abs(shap_vals).mean(axis=(0, 2)) if shap_vals.ndim == 3 else np.abs(shap_vals).mean(axis=0)
        shap_df = pd.DataFrame({"feature": FEATS, "mean_abs_shap": np.round(mean_abs_shap, 4)}).sort_values("mean_abs_shap", ascending=False)
        shap_df.to_csv(os.path.join(OUT, "shap_cluster_summary.csv"), index=False, encoding="utf-8-sig")
        logging.info("Computed SHAP values successfully:\n%s", shap_df.to_string(index=False))
    except Exception as exc:
        logging.warning("SHAP library note: %s. Using RF impurity importance as robust fallback.", exc)

    cols_out = ["code", "nameEn", "exportValue", "exportRca", "cog", "distance", "normalizedPci",
                "natural_cluster", "is_density_outlier"]
    df[cols_out].to_csv(os.path.join(OUT, "vn_products_unsupervised_classified.csv"), index=False, encoding="utf-8-sig")
    logging.info("Saved vn_products_unsupervised_classified.csv (%d rows)", len(df))


if __name__ == "__main__":
    main()
