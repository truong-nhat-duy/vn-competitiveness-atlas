# ==============================================================================
# 05c_robustness_econometrics.R
# Kiểm định độ bền (Robustness Checks) cho mô hình đa dạng hóa Product Space:
#   (1) Baseline TWFE (HS2 + Year FE, cluster HS2)
#   (2) Two-way cluster (HS2 & Year)
#   (3) Logit Fixed Effects (feglm binomial)
#   (4) Loại năm COVID 2020-2021
#   (5) Subsample Nhóm C tiềm năng (exportRca >= 0.3 & < 1.0)
# Xuất bảng LaTeX chuẩn tạp chí: ../Latex/tables/tab_twfe_robust.tex
# ==============================================================================

suppressMessages({
  library(data.table)
  library(fixest)
})

BASE <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas"
PROC <- file.path(BASE, "data", "processed")
OUT_CSV <- file.path(PROC, "econometrics")
OUT_TEX <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/Latex/tables"
dir.create(OUT_CSV, recursive = TRUE, showWarnings = FALSE)
dir.create(OUT_TEX, recursive = TRUE, showWarnings = FALSE)

hs4_fp <- file.path(PROC, "merged_hs4_ves_panel.csv")
if (!file.exists(hs4_fp)) stop("Missing ", hs4_fp)

dt <- fread(hs4_fp)
sub <- dt[exportRca < 1.0 & !is.na(gain_rca_lead3) & !is.na(density) & !is.na(fdi_share)]
sub[, ln_prod := log(pmax(prod_mVND_worker, 1e-6))]
sub[, hs2 := as.factor(hs2)]

m1 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
            data = sub, cluster = ~hs2)
m2 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
            data = sub, cluster = ~hs2 + year)
m3 <- feglm(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
            data = sub, family = binomial(link = "logit"), cluster = ~hs2)
m4 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
            data = sub[!year %in% c(2020L, 2021L)], cluster = ~hs2)
m5 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
            data = sub[exportRca >= 0.3], cluster = ~hs2)

etable(
  list("Baseline TWFE" = m1, "2-Way Cluster" = m2, "FE Logit" = m3, "Excl. COVID" = m4, "RCA >= 0.3" = m5),
  tex = TRUE,
  file = file.path(OUT_TEX, "tab_twfe_robust.tex"),
  replace = TRUE,
  fitstat = ~ n + sq.cor + bic,
  fontsize = "small",
  title = "Kiểm định độ bền mô hình đa dạng hóa Product Space ($\\Pr(\\text{RCA}_{p,t+3} \\ge 1)$)",
  label = "tab:twfe_robust"
)
cat("Exported tab_twfe_robust.tex\n")
