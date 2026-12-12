# ==============================================================================
# 05_econometrics.R
# Ước lượng mô hình kinh tế lượng bằng fixest:
#   1) Product Space Diversification: Xác suất sản phẩm chưa có lợi thế (RCA < 1)
#      đạt ngưỡng RCA >= 1 sau 3 năm, giải thích bởi Density, COG, FDI share,
#      năng suất nội địa và mức độ kết tụ vùng (max LQ).
#   2) Regional Spillover (trên bảng tổng hợp ngành x vùng x năm từ VES):
#      Liên kết giữa mật độ FDI và năng suất lao động vùng, kiểm soát Region FE + Year FE.
# ==============================================================================

suppressMessages({
  library(data.table)
  library(fixest)
  library(arrow)
})

BASE <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas"
PROC <- file.path(BASE, "data", "processed")
OUT  <- file.path(PROC, "econometrics")
dir.create(OUT, recursive = TRUE, showWarnings = FALSE)

log_con <- file(file.path(OUT, "05_econometrics.log"), open = "wt")
sink(log_con, split = TRUE)
cat("Run started:", format(Sys.time()), "\n")

# ---- 1. Diversification Model (HS4 x Year) ------------------------------------
hs4_fp <- file.path(PROC, "merged_hs4_ves_panel.parquet")
if (file.exists(hs4_fp)) {
  dt <- as.data.table(read_parquet(hs4_fp))
  sub <- dt[exportRca < 1.0 & !is.na(gain_rca_lead3) & !is.na(density) & !is.na(fdi_share)]
  sub[, ln_prod := log(pmax(prod_mVND_worker, 1e-6))]
  sub[, hs2 := as.factor(hs2)]

  if (nrow(sub) > 100) {
    m1 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year,
                data = sub, cluster = ~hs2)
    print(summary(m1))
    res1 <- as.data.table(coeftable(m1), keep.rownames = "term")
    res1[, n_obs := nobs(m1)]
    fwrite(res1, file.path(OUT, "model_diversification_hs4.csv"))
  } else {
    cat("Skip model 1: insufficient merged observations (N =", nrow(sub), ")\n")
  }
} else {
  cat("Missing", hs4_fp, "\n")
}

# ---- 2. Regional Spillover & Agglomeration (VSIC2 x Region x Year) ------------
ves_fp <- file.path(PROC, "ves_region_vsic2_lq.csv")
if (file.exists(ves_fp)) {
  ves <- fread(ves_fp)
  ves[, ln_prod := log(pmax(revenue_per_worker_mVND, 1e-6))]
  ves[, ln_lq   := log(pmax(lq_labor, 1e-6))]
  ves[, reg_ind := paste0(region, "_", vsic2)]

  m2 <- feols(ln_prod ~ fdi_firm_share + ln_lq + soe_firm_share | reg_ind + year,
              data = ves, cluster = ~reg_ind)
  print(summary(m2))
  res2 <- as.data.table(coeftable(m2), keep.rownames = "term")
  res2[, n_obs := nobs(m2)]
  fwrite(res2, file.path(OUT, "model_regional_spillover_ves.csv"))
} else {
  cat("Missing", ves_fp, "\n")
}

cat("Run finished:", format(Sys.time()), "\n")
sink()
close(log_con)
