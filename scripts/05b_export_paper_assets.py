"""05b_export_paper_assets.py: Xuất đồ thị chuẩn tạp chí (300 DPI) và bảng LaTeX từ kết quả đã chạy."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
LATEX_DIR = os.path.join(os.path.dirname(BASE), "Latex")
FIG_DIR = os.path.join(LATEX_DIR, "figures")
TAB_DIR = os.path.join(LATEX_DIR, "tables")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(TAB_DIR, exist_ok=True)

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def plot_intl_positioning() -> None:
    fp = os.path.join(PROC, "intl_country_year_benchmarks.csv")
    if not os.path.exists(fp):
        return
    df = pd.read_csv(fp)
    y_max = int(df["year"].max())
    sub = df[df["year"] == y_max].copy()

    colors = {"Target": "#b91c1c", "ASEAN": "#0f4c81", "Asia": "#0f766e", "Global": "#64748b"}
    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    for grp, gdf in sub.groupby("regionGroup"):
        ax.scatter(
            gdf["n_rca_ge_1"], gdf["weighted_pci_rca"],
            s=np.clip(gdf["total_export_usd"] / 8e9, 40, 480),
            color=colors.get(grp, "#475569"), alpha=0.82, label=grp, edgecolors="white", linewidth=0.8
        )
    for _, r in sub.iterrows():
        ax.annotate(r["iso3"], (r["n_rca_ge_1"], r["weighted_pci_rca"]),
                    xytext=(5, 4), textcoords="offset points", fontsize=8.5, fontweight="bold" if r["iso3"] == "VNM" else "normal")
    ax.axhline(0, color="#94a3b8", ls="--", lw=0.9)
    ax.set_xlabel("Số sản phẩm HS4 có Lợi thế so sánh (RCA >= 1)")
    ax.set_ylabel("Chỉ số Phức tạp Sản phẩm gia quyền (Weighted PCI)")
    ax.set_title(f"Định vị Quốc tế & ASEAN năm {y_max} (kích thước = tổng kim ngạch xuất khẩu)")
    leg = ax.legend(frameon=False, loc="lower right")
    for h in leg.legend_handles:
        h.set_sizes([70])
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig1_intl_positioning.png"), dpi=300)
    plt.close(fig)


def plot_gmm_scan() -> None:
    fp = os.path.join(PROC, "ml", "ml_clustering_comparison.csv")
    if not os.path.exists(fp):
        return
    df = pd.read_csv(fp)
    fig, ax = plt.subplots(1, 2, figsize=(9.5, 4.0))
    ax[0].plot(df["k"], df["BIC"], "o-", color="#0f4c81", lw=2)
    ax[0].axvline(df.loc[df["BIC"].idxmin(), "k"], color="#b91c1c", ls="--", lw=1)
    ax[0].set_title("Chỉ số BIC theo số cụm k (thấp hơn tốt hơn)")
    ax[0].set_xlabel("Số cụm (k)"); ax[0].set_ylabel("BIC")

    ax[1].plot(df["k"], df["Silhouette"], "s-", color="#0f766e", lw=2)
    ax[1].axvline(df.loc[df["Silhouette"].idxmax(), "k"], color="#b91c1c", ls="--", lw=1)
    ax[1].set_title("Chỉ số Silhouette theo số cụm k (cao hơn tốt hơn)")
    ax[1].set_xlabel("Số cụm (k)"); ax[1].set_ylabel("Silhouette Score")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig2_gmm_bic_silhouette.png"), dpi=300)
    plt.close(fig)


def plot_shap_and_ml() -> None:
    fp_shap = os.path.join(PROC, "ml", "shap_cluster_summary.csv")
    fp_fi = os.path.join(PROC, "ml", "ml_feature_importance.csv")
    if not (os.path.exists(fp_shap) and os.path.exists(fp_fi)):
        return
    sh = pd.read_csv(fp_shap).sort_values("mean_abs_shap", ascending=True)
    fi = pd.read_csv(fp_fi).sort_values("importance", ascending=True)

    fig, ax = plt.subplots(1, 2, figsize=(10.0, 4.2))
    ax[0].barh(sh["feature"], sh["mean_abs_shap"], color="#0f4c81")
    ax[0].set_title("SHAP Mean |Value| (Phân tách cụm tự nhiên)")
    ax[0].set_xlabel("Mean |SHAP|")

    ax[1].barh(fi["feature"], fi["importance"], color="#0f766e")
    ax[1].set_title("GB Feature Importance (RCA >= 1)")
    ax[1].set_xlabel("Relative Importance")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig3_shap_ml_importance.png"), dpi=300)
    plt.close(fig)


def plot_twfe_coefplot() -> None:
    fp = os.path.join(PROC, "econometrics", "model_diversification_hs4.csv")
    if not os.path.exists(fp):
        return
    df = pd.read_csv(fp)
    df["ci95"] = 1.96 * df["Std. Error"]
    large = df[df["term"].isin(["density", "fdi_share"])].iloc[::-1].reset_index(drop=True)
    small = df[~df["term"].isin(["density", "fdi_share"])].iloc[::-1].reset_index(drop=True)

    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.8))
    for i, sub in enumerate([large, small]):
        ax[i].errorbar(sub["Estimate"], range(len(sub)), xerr=sub["ci95"], fmt="o", color="#0f4c81",
                       ecolor="#475569", elinewidth=1.6, capsize=4)
        ax[i].axvline(0, color="#b91c1c", ls="--", lw=1)
        ax[i].set_yticks(range(len(sub)))
        ax[i].set_yticklabels(sub["term"])
        ax[i].set_xlabel("Hệ số TWFE & KTC 95%")
    ax[0].set_title("Biến tỷ trọng / mật độ (thang rộng)")
    ax[1].set_title("Biến cấu trúc / địa phương (thang chi tiết)")
    fig.suptitle("Liên hệ có điều kiện tới xác suất đạt RCA >= 1 sau 3 năm", fontsize=11, y=1.02)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig4_twfe_coefplot.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_ves_regions() -> None:
    fp = os.path.join(PROC, "ves_region_vsic2_lq.csv")
    if not os.path.exists(fp):
        return
    df = pd.read_csv(fp)
    y_max = int(df["year"].max())
    vi_map = {
        "Red River Delta": "Đồng bằng sông Hồng",
        "Southeast": "Đông Nam Bộ",
        "North Central and Central Coast": "Bắc Trung Bộ & DHMT",
        "Mekong River Delta": "Đồng bằng sông Cửu Long",
        "Northern Midlands and Mountains": "Trung du & MN phía Bắc",
        "Central Highlands": "Tây Nguyên",
    }
    reg = (
        df[df["year"] == y_max]
        .groupby("region", as_index=False)
        .agg(n_firms=("n_firms", "sum"), n_fdi=("n_fdi", "sum"), total_labor=("total_labor", "sum"))
        .sort_values("n_firms", ascending=True)
    )
    reg["region_vi"] = reg["region"].map(lambda x: vi_map.get(x, x))
    y = np.arange(len(reg))
    h = 0.36
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ax.barh(y + h / 2, reg["n_firms"] / 1000, height=h, color="#0f4c81", label="Tổng DN (nghìn)")
    ax.barh(y - h / 2, reg["n_fdi"] / 1000, height=h, color="#0284c7", label="DN FDI (nghìn)")
    for yi, (_, r) in enumerate(reg.iterrows()):
        ax.text(r["n_fdi"] / 1000 + 3, yi - h / 2, f"{r['n_fdi']/1000:.1f}k", va="center", fontsize=8, color="#0369a1")
    ax.set_yticks(y)
    ax.set_yticklabels(reg["region_vi"])
    ax.set_xlabel("Số lượng doanh nghiệp (nghìn DN)")
    ax.set_title(f"Phân bổ doanh nghiệp và khu vực FDI theo 6 vùng kinh tế VES ({y_max})")
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig5_ves_regions.png"), dpi=300)
    plt.close(fig)


def export_latex_tables() -> None:
    ml_fp = os.path.join(PROC, "ml", "ml_top_predicted_candidates.csv")
    if os.path.exists(ml_fp):
        top = pd.read_csv(ml_fp, dtype={"code": str}).head(10).copy()
        top["code"] = top["code"].astype(str).str.strip().str.zfill(4)
        top["exportValue"] = (top["exportValue"] / 1e6).round(1)
        top["name_short"] = top["nameEn"].astype(str).str.slice(0, 36)
        lines = [
            r"\begin{table}[htbp]",
            r"\centering",
            r"\caption{Top 10 sản phẩm Nhóm C có xác suất đạt $RCA \ge 1$ cao nhất theo Gradient Boosting (2024)}",
            r"\label{tab:ml_top10}",
            r"\resizebox{\textwidth}{!}{%",
            r"\begin{tabular}{llrrrr}",
            r"\toprule",
            r"Mã HS4 & Tên sản phẩm (rút gọn) & XK (\$M) & RCA & COG & Xác suất \\",
            r"\midrule",
        ]
        for _, r in top.iterrows():
            nm = str(r["name_short"]).replace("&", r"\&").replace("%", r"\%")
            lines.append(f"{r['code']} & {nm} & {r['exportValue']:.1f} & {r['exportRca']:.3f} & {r['cog']:.3f} & {r['pred_prob_gain_rca']*100:.2f}\\% \\\\")
        lines.extend([r"\bottomrule", r"\end{tabular}%", r"}", r"\end{table}"])
        with open(os.path.join(TAB_DIR, "tab_ml_top10.tex"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))


def main() -> None:
    plot_intl_positioning()
    plot_gmm_scan()
    plot_shap_and_ml()
    plot_twfe_coefplot()
    plot_ves_regions()
    export_latex_tables()
    print("Exported figures and LaTeX tables to", LATEX_DIR)


if __name__ == "__main__":
    main()
