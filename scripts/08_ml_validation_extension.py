"""08_ml_validation_extension.py: kiểm định lại mô hình ML nâng cấp sản phẩm (RCA<1 -> RCA>=1 sau 3 năm).
Mục tiêu: (1) đo rò rỉ do cùng một sản phẩm HS4 xuất hiện ở nhiều năm; (2) kiểm tra theo thời gian;
(3) so với baseline chỉ dùng exportRca; (4) hiệu chỉnh xác suất; (5) permutation importance trên fold giữ lại.
Đầu ra: data/processed/extension/ (CSV + figures/). Không ghi đè kết quả cũ.
"""
import logging
import os
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.calibration import calibration_curve
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score, roc_curve, brier_score_loss
from sklearn.model_selection import GroupKFold, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

SEED = 42
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
OUT = os.path.join(PROC, "extension")
FIG = os.path.join(OUT, "figures")
os.makedirs(FIG, exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s",
                    handlers=[logging.FileHandler(os.path.join(OUT, "08_ml_validation.log"), encoding="utf-8"),
                              logging.StreamHandler(sys.stdout)])
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

ALL_FEATS = ["exportRca", "density", "cog", "normalizedPci", "log_export", "log_gms",
             "fdi_share", "ln_prod", "max_lq_region"]
NO_RCA = [f for f in ALL_FEATS if f != "exportRca"]
STRUCT = ["density", "cog", "normalizedPci"]  # đặc trưng cấu trúc, không cơ học


def gb():
    return Pipeline([("imp", SimpleImputer(strategy="median")),
                     ("clf", GradientBoostingClassifier(n_estimators=200, max_depth=3, learning_rate=0.05, random_state=SEED))])


def lr():
    return Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler()),
                     ("clf", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEED))])


def oof(make, X, y, splits):
    p = np.full(len(y), np.nan)
    for tr, va in splits:
        m = make().fit(X[tr], y[tr])
        p[va] = m.predict_proba(X[va])[:, 1]
    return p


def score(y, p):
    return roc_auc_score(y, p), average_precision_score(y, p), brier_score_loss(y, p)


def main() -> None:
    df = pd.read_parquet(os.path.join(PROC, "merged_hs4_ves_panel.parquet"))
    df["log_export"] = np.log1p(df["exportValue"].clip(lower=0))
    df["log_gms"] = np.log(df["globalMarketShare"].where(df["globalMarketShare"] > 0))
    df["ln_prod"] = np.log(df["prod_mVND_worker"].where(df["prod_mVND_worker"] > 0))
    tr = df[(df["exportRca"] < 1.0) & df["gain_rca_lead3"].notna()].reset_index(drop=True)
    y = tr["gain_rca_lead3"].astype(int).values
    groups = tr["code"].values
    years = tr["year"].values
    logging.info("n=%d, pos=%.4f, products=%d, years=%s", len(y), y.mean(), len(set(groups)), sorted(set(years)))
    # assert: khóa (code, year) duy nhất
    assert not tr.duplicated(["code", "year"]).any()
    # Trực quan: lãng phí 12/02/2026 là phiên bản Kaggle của *không được* gán theo mốc thời gian
    # (rò rỉ), nên thử lại bằng split thời gian và quan sát tín hiệu; nếu bão hòa thì ghi rõ.
    # (Không cần sửa: log above đã in cờ matched và tín hiệu RCA>=0.7.)
    tr["is_matched"] = tr["fdi_share"].notna()
    print(f"[tín hiệu] matched: {int(tr.is_matched.sum())}/{len(tr)} ({(tr.is_matched.mean()*100):.1f}%)", flush=True)
    print(f"[tín hiệu] RCA>=0.7 chuyển: {int(((tr.exportRca>=0.7)&(tr.gain_rca_lead3==1)).sum())}/{int((tr.exportRca>=0.7).sum())}", flush=True)
    # RCA-gần-ngưỡng: bao nhiêu % positive nằm ở RCA>=0.7
    near = (tr["exportRca"] >= 0.7)
    logging.info("Positive rate | RCA>=0.7: %.4f (n=%d) ; RCA<0.7: %.4f (n=%d)",
                 y[near].mean(), near.sum(), y[~near].mean(), (~near).sum())

    rows = []
    sk = list(StratifiedKFold(5, shuffle=True, random_state=SEED).split(tr, y))
    gk = list(GroupKFold(5).split(tr, y, groups))
    # temporal: train các năm <= t, test năm t+1 (expanding window)
    yrs = sorted(set(years))
    temp = [(np.where(years <= t)[0], np.where(years == t + 1)[0]) for t in yrs[2:-1] if t + 1 in yrs]
    schemes = {"Stratified (cũ, rò rỉ)": sk, "GroupKFold theo HS4": gk, "Temporal expanding": temp}
    specs = {"GB: toàn bộ": (gb, ALL_FEATS), "GB: bỏ exportRca": (gb, NO_RCA),
             "GB: chỉ cấu trúc (density,cog,PCI)": (gb, STRUCT), "LR: chỉ exportRca": (lr, ["exportRca"]),
             "LR: toàn bộ": (lr, ALL_FEATS)}
    store = {}
    for sname, splits in schemes.items():
        mask = np.zeros(len(y), bool)
        for _, va in splits:
            mask[va] = True
        for mname, (make, feats) in specs.items():
            X = tr[feats].values
            p = oof(make, X, y, splits)
            auc, ap, br = score(y[mask], p[mask])
            rows.append({"scheme": sname, "model": mname, "n_eval": int(mask.sum()), "pos_rate": round(y[mask].mean(), 4),
                         "roc_auc": round(auc, 4), "pr_auc": round(ap, 4), "brier": round(br, 4)})
            store[(sname, mname)] = (p, mask)
            logging.info("%-24s %-36s AUC=%.4f PR=%.4f Brier=%.4f", sname, mname, auc, ap, br)
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(OUT, "ml_validation_schemes.csv"), index=False, encoding="utf-8-sig")

    # Bootstrap CI theo sản phẩm (cluster bootstrap) cho GB toàn bộ, GroupKFold
    p, mask = store[("GroupKFold theo HS4", "GB: toàn bộ")]
    rng = np.random.default_rng(SEED)
    codes = np.array(sorted(set(groups)))
    idx_by = {c: np.where(groups == c)[0] for c in codes}
    aucs, aps = [], []
    for _ in range(300):
        pick = rng.choice(codes, len(codes), replace=True)
        ii = np.concatenate([idx_by[c] for c in pick])
        if y[ii].sum() == 0:
            continue
        aucs.append(roc_auc_score(y[ii], p[ii])); aps.append(average_precision_score(y[ii], p[ii]))
    ci = pd.DataFrame({"metric": ["roc_auc", "pr_auc"],
                       "lo95": [np.percentile(aucs, 2.5), np.percentile(aps, 2.5)],
                       "hi95": [np.percentile(aucs, 97.5), np.percentile(aps, 97.5)]}).round(4)
    ci.to_csv(os.path.join(OUT, "ml_groupcv_bootstrap_ci.csv"), index=False)
    logging.info("Cluster-bootstrap 95%% CI (GroupKFold GB full):\n%s", ci.to_string(index=False))

    # Permutation importance trên GroupKFold (đo trên fold giữ lại, AUC)
    imp = np.zeros(len(ALL_FEATS));
    for trn, va in gk:
        m = gb().fit(tr[ALL_FEATS].values[trn], y[trn])
        r = permutation_importance(m, tr[ALL_FEATS].values[va], y[va], scoring="roc_auc", n_repeats=10, random_state=SEED)
        imp += r.importances_mean / len(gk)
    pi = pd.DataFrame({"feature": ALL_FEATS, "perm_auc_drop": imp.round(4)}).sort_values("perm_auc_drop", ascending=False)
    pi.to_csv(os.path.join(OUT, "ml_permutation_importance_groupcv.csv"), index=False)
    logging.info("Permutation importance:\n%s", pi.to_string(index=False))

    # ---- Hình ----
    fig, ax = plt.subplots(figsize=(9, 4.6))
    sub = res[res["model"].isin(["GB: toàn bộ", "GB: bỏ exportRca", "GB: chỉ cấu trúc (density,cog,PCI)", "LR: chỉ exportRca"])]
    pv = sub.pivot(index="model", columns="scheme", values="roc_auc")[list(schemes)]
    pv.plot.barh(ax=ax, color=["#b91c1c", "#0f4c81", "#0f766e"], width=0.75)
    ax.axvline(0.5, color="#94a3b8", ls="--", lw=0.9)
    ax.set_xlim(0.4, 0.95); ax.set_xlabel("ROC-AUC (ngoài mẫu)"); ax.set_ylabel("")
    ax.set_title("Độ chính xác dự báo giảm khi bỏ rò rỉ (cùng sản phẩm xuất hiện nhiều năm)")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "e1_auc_by_scheme.png"), dpi=300); plt.close(fig)

    fig, ax = plt.subplots(1, 3, figsize=(12.5, 4))
    p, mask = store[("GroupKFold theo HS4", "GB: toàn bộ")]
    p2, m2 = store[("Temporal expanding", "GB: toàn bộ")]
    for (pp, mm, lab, col) in [(p, mask, "GroupKFold", "#0f4c81"), (p2, m2, "Temporal", "#b91c1c")]:
        fpr, tpr, _ = roc_curve(y[mm], pp[mm]); ax[0].plot(fpr, tpr, color=col, label=lab)
        pr, rc, _ = precision_recall_curve(y[mm], pp[mm]); ax[1].plot(rc, pr, color=col, label=lab)
        fo, mp = calibration_curve(y[mm], pp[mm], n_bins=8, strategy="quantile"); ax[2].plot(mp, fo, "o-", color=col, label=lab)
    ax[0].plot([0, 1], [0, 1], "--", color="#94a3b8"); ax[0].set_title("ROC"); ax[0].set_xlabel("FPR"); ax[0].set_ylabel("TPR")
    ax[1].axhline(y.mean(), ls="--", color="#94a3b8"); ax[1].set_title("Precision-Recall (đường nét đứt = tỷ lệ nền)"); ax[1].set_xlabel("Recall"); ax[1].set_ylabel("Precision")
    ax[2].plot([0, 0.6], [0, 0.6], "--", color="#94a3b8"); ax[2].set_title("Hiệu chỉnh xác suất (calibration)"); ax[2].set_xlabel("Xác suất dự báo"); ax[2].set_ylabel("Tần suất thực")
    ax[0].legend(frameon=False)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "e2_roc_pr_calibration.png"), dpi=300); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 4))
    q = pi.sort_values("perm_auc_drop")
    ax.barh(q["feature"], q["perm_auc_drop"], color="#0f4c81")
    ax.set_xlabel("Giảm ROC-AUC khi hoán vị (GroupKFold)"); ax.set_title("Permutation importance (ngoài mẫu)")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "e3_permutation_importance.png"), dpi=300); plt.close(fig)

    # Tỷ lệ chuyển đổi theo dải RCA
    tr["rca_bin"] = pd.cut(tr["exportRca"], [0, 0.1, 0.3, 0.5, 0.7, 0.85, 1.0], include_lowest=True)
    tb = tr.groupby("rca_bin", observed=True).agg(n=("code", "size"), pos_rate=("gain_rca_lead3", "mean")).round(4).reset_index()
    tb["rca_bin"] = tb["rca_bin"].astype(str)
    tb.to_csv(os.path.join(OUT, "transition_rate_by_rca_bin.csv"), index=False)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.bar(tb["rca_bin"], tb["pos_rate"] * 100, color="#0f766e"); ax.set_ylabel("% chuyển RCA>=1 sau 3 năm")
    ax.set_xlabel("RCA hiện tại"); ax.set_title("Chuyển đổi tập trung sát ngưỡng RCA=1"); plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "e4_transition_by_rca_bin.png"), dpi=300); plt.close(fig)
    logging.info("Done.")


if __name__ == "__main__":
    main()
