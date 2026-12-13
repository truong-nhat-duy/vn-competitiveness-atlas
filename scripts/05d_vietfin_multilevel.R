# ==============================================================================
# 05d_vietfin_multilevel.R
# Mo hinh da tang: ghep ty so tai chinh doanh nghiep niem yet (Vietfin) theo
# (vsic2, year) vao Mo hinh 1 da dang hoa Product Space.
# So sanh 3 cot:
#   (1) Baseline toan mau (2015-2024, khong co bien tai chinh)
#   (2) Baseline cung mau Vietfin (2018-2024, cac nganh co >=3 DN niem yet)
#   (3) Mo rong Vietfin (bo sung med_roa, med_gross_margin, med_debt_to_equity)
# ==============================================================================

suppressMessages({
  library(data.table)
  library(fixest)
})

BASE    <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas"
PROC    <- file.path(BASE, "data", "processed")
OUT_CSV <- file.path(PROC, "econometrics")
OUT_TEX <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/Latex/tables"
dir.create(OUT_CSV, recursive = TRUE, showWarnings = FALSE)
dir.create(OUT_TEX, recursive = TRUE, showWarnings = FALSE)

log_con <- file(file.path(OUT_CSV, "05d_vietfin_multilevel.log"), open = "wt")
sink(log_con, split = TRUE)
cat("Run started:", format(Sys.time()), "\n")

hs4_fp <- file.path(PROC, "merged_hs4_ves_panel.csv")
if (!file.exists(hs4_fp)) stop("Missing ", hs4_fp)
dt <- fread(hs4_fp)

sub_base <- dt[exportRca < 1.0 & !is.na(gain_rca_lead3) & !is.na(density) & !is.na(fdi_share)]
sub_base[, ln_prod := log(pmax(prod_mVND_worker, 1e-6))]
sub_base[, hs2 := as.factor(hs2)]

sub_vf <- sub_base[!is.na(med_roa) & !is.na(med_gross_margin) & !is.na(med_debt_to_equity)]

cat(sprintf("Baseline obs: %d (%d HS2 clusters, years: %s)\n",
            nrow(sub_base), uniqueN(sub_base$hs2), paste(sort(unique(sub_base$year)), collapse=",")))
cat(sprintf("Vietfin-matched obs: %d (%d HS2 clusters, %d VSIC2, years: %s)\n",
            nrow(sub_vf), uniqueN(sub_vf$hs2), uniqueN(sub_vf$vsic2), paste(sort(unique(sub_vf$year)), collapse=",")))

m1_full <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
                 data = sub_base, cluster = ~hs2)
m1_same <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
                 data = sub_vf, cluster = ~hs2)
m1_vf   <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region +
                   med_roa + med_gross_margin + med_debt_to_equity | hs2 + year,
                 data = sub_vf, cluster = ~hs2)

cat("\n=== (1) Baseline toan mau ===\n"); print(summary(m1_full))
cat("\n=== (2) Baseline cung mau Vietfin ===\n"); print(summary(m1_same))
cat("\n=== (3) Mo rong Vietfin ===\n"); print(summary(m1_vf))

# Kiem dinh Wald dong thoi 3 bien tai chinh Vietfin
wt <- wald(m1_vf, keep = c("med_roa", "med_gross_margin", "med_debt_to_equity"))
cat("\nWald test (joint significance of Vietfin financial ratios):\n")
print(wt)

# Luu CSV ket qua
extract_m <- function(m, label) {
  ct <- as.data.table(coeftable(m), keep.rownames = "term")
  ct[, `:=`(model = label, n_obs = nobs(m), adj_r2 = fitstat(m, "ar2")[[1]], within_r2 = fitstat(m, "wr2")[[1]])]
  ct
}
res_all <- rbindlist(list(
  extract_m(m1_full, "baseline_full"),
  extract_m(m1_same, "baseline_vietfin_sample"),
  extract_m(m1_vf,   "vietfin_multilevel")
))
fwrite(res_all, file.path(OUT_CSV, "model_vietfin_multilevel.csv"))
cat("Saved:", file.path(OUT_CSV, "model_vietfin_multilevel.csv"), "\n")

# Xuat bang LaTeX chuan tap chi
etable(
  list("Baseline (2015--2021)" = m1_full,
       "Cùng mẫu Vietfin"      = m1_same,
       "Đa tầng + Vietfin"     = m1_vf),
  tex = TRUE,
  file = file.path(OUT_TEX, "tab_vietfin_multilevel.tex"),
  replace = TRUE,
  fitstat = ~ n + sq.cor + bic,
  fontsize = "small",
  dict = c(
    density            = "Mật độ năng lực (Density)",
    normalizedPci      = "Độ phức tạp (PCI)",
    fdi_share          = "Tỷ trọng DN FDI",
    ln_prod            = "$\\ln$(Năng suất LĐ)",
    max_lq_region      = "Định vị cụm vùng ($\\text{LQ}^{\\max}$)",
    med_roa            = "ROA trung vị niêm yết (\\%)",
    med_gross_margin   = "Biên LN gộp trung vị (\\%)",
    med_debt_to_equity = "Nợ/VCSH trung vị (lần)"
  ),
  title = "Mô hình đa tầng: Bổ sung năng lực tài chính doanh nghiệp niêm yết (Vietfin) vào xác suất đạt $\\text{RCA}_{p,t+3} \\ge 1$",
  label = "tab:vietfin_multilevel"
)
cat("Exported tab_vietfin_multilevel.tex\n")
sink()
close(log_con)
