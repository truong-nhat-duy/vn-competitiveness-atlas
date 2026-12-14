# -*- coding: utf-8 -*-
"""05f: ve do heso TWFE + 3 bien tai chinh Vietfin (1 anh, dung cho Latex va web)."""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "processed", "econometrics")
os.makedirs(OUT, exist_ok=True)

m3 = pd.read_csv(os.path.join(OUT, "model_vietfin_multilevel.csv"))
m2 = pd.read_csv(os.path.join(OUT, "model_regional_spillover_ves.csv"))
m1 = pd.read_csv(os.path.join(OUT, "model_diversification_hs4.csv"))

rows = [
    ("density", "Mật độ năng lực liên quan", m1[m1.term == "density"].iloc[0]),
    ("normalizedPci", "Độ phức tạp sản phẩm (PCI)", m1[m1.term == "normalizedPci"].iloc[0]),
    ("max_lq_region", "Kết tụ cụm vùng", m1[m1.term == "max_lq_region"].iloc[0]),
]
vf = m3[m3.model == "vietfin_multilevel"]
for t, lab in [("med_roa", "ROA trung vị (Vietfin)"),
               ("med_gross_margin", "Biên LN gộp (Vietfin)"),
               ("med_debt_to_equity", "Nợ/VCSH (Vietfin)")]:
    rows.append((t, lab, vf[vf.term == t].iloc[0]))

def pfmt(p):
    return "p < 0,001" if p < 0.001 else "p = " + f"{p:.3f}".replace(".", ",")

def panel(ax, sub, title):
    y = list(range(len(sub)))[::-1]
    for yi, (key, lab, r) in zip(y, sub):
        e, se, p = float(r.Estimate), float(r["Std. Error"]), float(r["Pr(>|t|)"])
        col = "#1f4e79" if p < 0.05 else "#7f7f7f"
        ax.errorbar(e, yi, xerr=1.96 * se, fmt="o", color=col, ecolor=col,
                    elinewidth=1.3, capsize=3, ms=6, zorder=3)
        ax.annotate(f"{e:+.4f}".replace(".", ",") + f"  ({pfmt(p)})", (e, yi),
                    textcoords="offset points", xytext=(0, 9), ha="center", fontsize=7.5)
    ax.axvline(0, color="#333333", lw=1.0, ls="--")
    ax.set_yticks(y)
    ax.set_yticklabels([r[1] for r in sub], fontsize=8.5)
    ax.set_ylim(-0.7, len(sub) - 0.3)
    ax.set_title(title, fontsize=10, pad=8)
    ax.grid(axis="x", ls=":", lw=0.6, alpha=0.7)
    ax.set_axisbelow(True)
    ax.set_xlabel("Hệ số và khoảng tin cậy 95%", fontsize=8.5)

fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.2, 6.2), dpi=300,
                             gridspec_kw={"height_ratios": [3, 3]})
panel(a1, rows[:3], "A. Mô hình 1 (toàn mẫu, N = 3.203)")
panel(a2, rows[3:], "B. Mô hình 3, ba tỷ số tài chính Vietfin (N = 1.488)")
fig.tight_layout(h_pad=2.0)
out = os.path.join(OUT, "fig_coef_hs2_vs_vietfin.png")
fig.savefig(out, bbox_inches="tight")
print("saved", out)

# Fig 2: 3 bien Moc 2 - GDP productivity
d2 = m2.copy()
fig2, ax2 = plt.subplots(figsize=(7.4, 3.9), dpi=300)
x = range(len(d2))
ax2.bar([i - 0.19 for i in x], d2.Estimate, width=0.38, color="#1f4e79", label="Điểm ước lượng")
ax2.errorbar([i - 0.19 for i in x], d2.Estimate, yerr=1.96 * d2["Std. Error"],
             fmt="none", ecolor="#333333", capsize=3, lw=1.1)
ax2.axhline(0, color="#333333", lw=1.0)
ax2.set_xticks(list(x))
ax2.set_xticklabels([t.replace("_", " ") for t in d2.term], fontsize=9)
ax2.set_ylabel("Hệ số (đơn vị sản lượng lao động)", fontsize=9.5)
ax2.set_title("Mô hình 2: FDI, kết tụ vùng và doanh nghiệp nhà nước (N = 4.054)", fontsize=11)
ax2.grid(axis="y", ls=":", lw=0.6, alpha=0.7)
ax2.set_axisbelow(True)
ax2.legend(fontsize=8.5)
fig2.tight_layout()
out2 = os.path.join(OUT, "fig_regional_spillover_coef.png")
fig2.savefig(out2, bbox_inches="tight")
print("saved", out2)
