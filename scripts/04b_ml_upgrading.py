"""04b_ml_upgrading.py: Mô hình học máy dự báo khả năng nâng cấp sản phẩm (RCA < 1 -> RCA >= 1 trong 3 năm).
So sánh Logistic Regression, Random Forest, và Gradient Boosting bằng Stratified K-Fold CV.
Đầu ra: data/processed/ml/ml_model_metrics.csv, ml_feature_importance.csv, ml_top_predicted_candidates.csv
"""
import logging
import os
import sys
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

SEED = 42
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
OUT = os.path.join(PROC, "ml")
os.makedirs(OUT, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(os.path.join(OUT, "04b_ml_upgrading.log"), encoding="utf-8"),
              logging.StreamHandler(sys.stdout)],
)


def main() -> None:
    merged_fp = os.path.join(PROC, "merged_hs4_ves_panel.parquet")
    vn_fp = os.path.join(PROC, "vn_hs4_panel_2015_2024.parquet")
    fp = merged_fp if os.path.exists(merged_fp) else vn_fp
    if not os.path.exists(fp):
        logging.warning("Missing panel file (%s); run 04_merge_and_metrics.py first.", fp)
        return

    df = pd.read_parquet(fp)
    df["log_export"] = np.log1p(df["exportValue"].clip(lower=0))
    df["log_gms"] = np.log(df["globalMarketShare"].where(df["globalMarketShare"] > 0))
    if "prod_mVND_worker" in df.columns:
        df["ln_prod"] = np.log(df["prod_mVND_worker"].where(df["prod_mVND_worker"] > 0))

    candidate_feats = [
        "exportRca", "density", "cog", "normalizedPci", "log_export", "log_gms",
        "fdi_share", "ln_prod", "max_lq_region",
    ]
    feats = [c for c in candidate_feats if c in df.columns and df[c].notna().sum() > 100]

    train = df[(df["exportRca"] < 1.0) & df["gain_rca_lead3"].notna()].copy()
    if len(train) < 100 or train["gain_rca_lead3"].nunique() < 2:
        logging.warning("Insufficient training rows or single class (n=%d).", len(train))
        return

    X = train[feats].values
    y = train["gain_rca_lead3"].astype(int).values
    logging.info("ML dataset: n=%d, positive_rate=%.3f, features=%s", len(train), y.mean(), feats)

    models = {
        "LogisticRegression": Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("sc", StandardScaler()),
            ("clf", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEED)),
        ]),
        "RandomForest": Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("clf", RandomForestClassifier(n_estimators=300, max_depth=6, class_weight="balanced", random_state=SEED, n_jobs=-1)),
        ]),
        "GradientBoosting": Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("clf", GradientBoostingClassifier(n_estimators=200, max_depth=3, learning_rate=0.05, random_state=SEED)),
        ]),
    }

    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    metrics = []
    best_name, best_auc, best_pipe = None, -1.0, None

    for name, pipe in models.items():
        oof = np.zeros(len(y))
        for tr_idx, va_idx in skf.split(X, y):
            pipe.fit(X[tr_idx], y[tr_idx])
            oof[va_idx] = pipe.predict_proba(X[va_idx])[:, 1]
        auc = float(roc_auc_score(y, oof))
        ap = float(average_precision_score(y, oof))
        metrics.append({"model": name, "n_obs": len(y), "pos_rate": round(float(y.mean()), 4),
                        "cv_roc_auc": round(auc, 4), "cv_pr_auc": round(ap, 4)})
        logging.info("%s -> CV ROC-AUC=%.4f | PR-AUC=%.4f", name, auc, ap)
        if auc > best_auc:
            best_auc, best_name, best_pipe = auc, name, pipe

    pd.DataFrame(metrics).to_csv(os.path.join(OUT, "ml_model_metrics.csv"), index=False, encoding="utf-8-sig")

    # Fit best tree/linear model on full training set for feature importance & 2024 scoring
    best_pipe.fit(X, y)
    clf = best_pipe.named_steps["clf"]
    if hasattr(clf, "feature_importances_"):
        imp = clf.feature_importances_
    else:
        imp = np.abs(clf.coef_[0])
        imp = imp / imp.sum()

    fi = pd.DataFrame({"feature": feats, "importance": np.round(imp, 4)}).sort_values("importance", ascending=False)
    fi.to_csv(os.path.join(OUT, "ml_feature_importance.csv"), index=False, encoding="utf-8-sig")

    # Score latest year non-advantaged products (RCA < 1)
    y_max = int(df["year"].max())
    latest = df[(df["year"] == y_max) & (df["exportRca"] < 1.0) & (df["exportValue"] >= 5e7)].copy()
    if len(latest):
        latest["pred_prob_gain_rca"] = np.round(best_pipe.predict_proba(latest[feats].values)[:, 1], 4)
        top_cols = ["code", "nameEn", "exportValue", "exportRca", "cog", "normalizedPci", "pred_prob_gain_rca"]
        top = latest.sort_values("pred_prob_gain_rca", ascending=False)[top_cols].head(20)
        top.to_csv(os.path.join(OUT, "ml_top_predicted_candidates.csv"), index=False, encoding="utf-8-sig")
        logging.info("Saved top %d ML upgrading predictions for %d using %s", len(top), y_max, best_name)


if __name__ == "__main__":
    main()
