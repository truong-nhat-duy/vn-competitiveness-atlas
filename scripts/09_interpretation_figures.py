"""09_interpretation_figures.py: vẽ 3 hình minh họa các diễn giải mục 5.0 từ CSV đã có (không ước lượng lại).
  e9  : density và PCI qua các đặc tả (baseline, kiểm soát RCA toàn mẫu, kiểm soát RCA mẫu khớp VES) -> khoảng 0,43-0,68
  e10 : ROC-AUC theo nhóm mô hình (cấu trúc đơn / bỏ exportRca / chỉ exportRca / đầy đủ), GroupKFold và theo thời gian
  e11 : LPM so với hiệu ứng biên Logit FE (AME)
Đầu ra: data/processed/extension/figures/e9..e11 (300 dpi). Số liệu đọc từ CSV; không bịa.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(BASE, "data", "processed", "extension")
ECO = os.path.join(BASE, "data", "processed", "econometrics")
FIG = os.path.join(EXT, "figures")
os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
BLUE, RED, TEAL, GREY = "#0f4c81", "#b91c1c", "#0f766e", "#94a3b8"


def coef(fp, term):
    d = pd.read_csv(fp).set_index("term")
    r = d.loc[term]
    return r["Estimate"], r["Std. Error"]


# ---- e9: density / PCI qua ba đặc tả ---------------------------------------
base = pd.read_csv(os.path.join(ECO, "model_diversification_hs4.csv"))
spec = [
    ("Baseline (N=3.203)", os.path.join(ECO, "model_diversification_hs4.csv"), {"density": "density", "pci": "normalizedPci"}),
    ("+RCA, RCA², mẫu khớp VES (N=3.203)", os.path.join(EXT, "model_with_rca_control_matched.csv"), {"density": "density", "pci": "normalizedPci"}),
    ("+RCA, RCA², toàn mẫu (N=6.826)", os.path.join(EXT, "model_with_rca_control_full.csv"), {"density": "density", "pci": "normalizedPci"}),
]
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.8))
for k, (var, lab) in enumerate([("density", "Mật độ năng lực (density)"), ("pci", "Độ phức tạp (normalizedPci)")]):
    for i, (name, fp, m) in enumerate(spec):
        b, se = coef(fp, m[var])
        ax[k].errorbar(b, i, xerr=1.96 * se, fmt="o", color=[BLUE, TEAL, RED][i], capsize=3)
        ax[k].text(b, i + 0.18, f"{b:.4f}", ha="center", fontsize=8)
    ax[k].axvline(0, color=GREY, ls="--", lw=0.9)
    ax[k].set_yticks(range(3)); ax[k].set_yticklabels([s[0] for s in spec] if k == 0 else [])
    ax[k].invert_yaxis(); ax[k].set_title(lab)
    ax[k].set_xlabel("Hệ số LPM TWFE (CI 95%, phân cụm HS2)")
# vùng 0,43-0,68 cho density
ax[0].axvspan(0.4275, 0.6804, color=TEAL, alpha=0.12)
ax[0].text(0.55, 2.55, "khoảng 0,43–0,68", ha="center", fontsize=8, color=TEAL)
fig.suptitle("Hệ số density và PCI nhạy với đặc tả và mẫu: đọc theo khoảng, không theo một số", fontsize=10.5)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "e9_coef_rca_control_range.png"), dpi=300); plt.close(fig)

# ---- e10: ROC-AUC theo nhóm mô hình ---------------------------------------
sc = pd.read_csv(os.path.join(EXT, "ml_validation_schemes.csv"))
ci = pd.read_csv(os.path.join(EXT, "ml_groupcv_bootstrap_ci.csv")).set_index("metric")
groups = [
    ("GB: toàn bộ", "GB đầy đủ"),
    ("GB: bỏ exportRca", "GB bỏ exportRca"),
    ("LR: chỉ exportRca", "LR chỉ exportRca"),
    ("GB: chỉ cấu trúc (density,cog,PCI)", "GB chỉ density, COG, PCI"),
]
fig, ax = plt.subplots(figsize=(8.6, 4.2))
w = 0.38
for j, (sch, col, lab) in enumerate([("GroupKFold theo HS4", BLUE, "GroupKFold HS4"), ("Temporal expanding", RED, "Theo thời gian")]):
    vals = [sc[(sc.scheme == sch) & (sc.model == m)].roc_auc.iloc[0] for m, _ in groups]
    xs = np.arange(len(groups)) + (j - 0.5) * w
    ax.bar(xs, vals, w, color=col, label=lab)
    for x, v in zip(xs, vals):
        ax.text(x, v + 0.008, f"{v:.3f}", ha="center", fontsize=8)
lo, hi = ci.loc["roc_auc", "lo95"], ci.loc["roc_auc", "hi95"]
ax.axhspan(lo, hi, color=GREY, alpha=0.25)
ax.text(len(groups) - 0.5, hi + 0.005, f"CI 95% bootstrap cụm của GB đầy đủ: {lo:.3f}–{hi:.3f}", ha="right", fontsize=8, color="#475569")
ax.axhline(0.5, color=GREY, ls="--", lw=0.9)
ax.set_xticks(range(len(groups))); ax.set_xticklabels([g[1] for g in groups], fontsize=9)
ax.set_ylim(0.45, 0.9); ax.set_ylabel("ROC-AUC ngoài mẫu")
ax.set_title("Mô hình một biến exportRca gần bằng mô hình đầy đủ; bỏ exportRca và chỉ cấu trúc thì suy giảm")
ax.legend(frameon=False, loc="lower left")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "e10_auc_by_model_group.png"), dpi=300); plt.close(fig)

# ---- e11: LPM so với AME Logit --------------------------------------------
lg = pd.read_csv(os.path.join(ECO.replace("econometrics", "extension"), "logit_ame_vs_lpm.csv"))
lab = {"density": "density", "normalizedPci": "normalizedPci", "fdi_share": "fdi_share", "ln_prod": "ln_prod", "max_lq_region": "max_lq_region"}
lg["lab"] = lg["term"].map(lab)
fig, ax = plt.subplots(figsize=(8.2, 3.9))
x = np.arange(len(lg)); w = 0.38
ax.bar(x - w / 2, lg["lpm_beta"], w, color=BLUE, label="LPM TWFE (N=3.203)")
ax.bar(x + w / 2, lg["ame"], w, color=TEAL, label="AME Logit FE (N=2.546)")
for xi, a, b in zip(x, lg["lpm_beta"], lg["ame"]):
    ax.text(xi - w / 2, a + (0.04 if a >= 0 else -0.09), f"{a:.3f}", ha="center", fontsize=8)
    ax.text(xi + w / 2, b + (0.04 if b >= 0 else -0.09), f"{b:.3f}", ha="center", fontsize=8)
ax.axhline(0, color="#475569", lw=0.8)
ax.set_xticks(x); ax.set_xticklabels(lg["lab"], fontsize=9)
ax.set_ylabel("Hệ số / hiệu ứng biên trung bình")
ax.set_title("Dấu của LPM và Logit FE (AME) nhất quán; độ lớn Logit lớn hơn do nền thấp")
ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "e11_lpm_vs_logit_ame.png"), dpi=300); plt.close(fig)
print("done:", os.listdir(FIG))
