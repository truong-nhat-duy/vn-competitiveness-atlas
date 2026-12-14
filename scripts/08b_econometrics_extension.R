# ==============================================================================
# 08b_econometrics_extension.R
# Mở rộng/kiểm định mô hình đa dạng hóa (LPM TWFE, cấp HS4 x năm, cluster HS2):
#  A. Selection: mẫu khớp VES (N=3203) vs toàn mẫu RCA<1 (N=6826) - mô hình chỉ density+PCI
#  B. Marginal effects từ logit FE (so với LPM)
#  C. Jackknife bỏ từng HS2 (độ nhạy theo cụm ảnh hưởng)
#  D. Hệ số theo năm (ổn định thời gian), bậc RCA (non-linearity), tương tác density x PCI
#  E. Chẩn đoán: VIF, tương quan, residual vs fitted
# Đầu ra: data/processed/extension/ (CSV, PNG). Seed cố định.
# ==============================================================================
suppressMessages({library(data.table); library(fixest); library(ggplot2)})
set.seed(42)
BASE <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas"
PROC <- file.path(BASE, "data", "processed")
OUT  <- file.path(PROC, "extension"); FIG <- file.path(OUT, "figures")
dir.create(FIG, recursive = TRUE, showWarnings = FALSE)
sink(file.path(OUT, "08b_econometrics.log"), split = TRUE)
cat("Run started:", format(Sys.time()), "\n")

dt <- fread(file.path(PROC, "merged_hs4_ves_panel.csv"), colClasses = list(character = c("code", "hs2", "vsic2")))
stopifnot(!anyDuplicated(dt[, .(code, year)]))
full <- dt[exportRca < 1 & !is.na(gain_rca_lead3) & !is.na(density)]
full[, ln_prod := log(pmax(prod_mVND_worker, 1e-6))]
full[, hs2 := factor(hs2)]
base <- full[!is.na(fdi_share)]
cat(sprintf("Full RCA<1: N=%d | Matched VES: N=%d (%.1f%%)\n", nrow(full), nrow(base), 100 * nrow(base) / nrow(full)))

# ---- A. Selection ------------------------------------------------------------
cat("\n=== A. Selection: matched vs unmatched (density+PCI only) ===\n")
fA <- gain_rca_lead3 ~ density + normalizedPci | hs2 + year
mA_full <- feols(fA, full, cluster = ~hs2)
mA_base <- feols(fA, base, cluster = ~hs2)
etable(mA_full, mA_base, headers = c("Full N=6826", "VES-matched"), fitstat = ~ n + wr2)
full[, matched := !is.na(fdi_share)]
sel <- full[, .(n = .N, pos_rate = mean(gain_rca_lead3), mean_density = mean(density), mean_pci = mean(normalizedPci),
                mean_rca = mean(exportRca)), by = matched]
print(sel); fwrite(sel, file.path(OUT, "selection_matched_vs_unmatched.csv"))
cat("Test chênh lệch tỷ lệ chuyển đổi (matched vs not), cluster HS2:\n")
print(feols(gain_rca_lead3 ~ matched | year, full, cluster = ~hs2))

# ---- B. Logit FE marginal effects --------------------------------------------
cat("\n=== B. LPM vs Logit FE (average marginal effects, base sample) ===\n")
f1 <- gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region | hs2 + year
m_lpm <- feols(f1, base, cluster = ~hs2)
m_lgt <- feglm(f1, base, family = binomial, cluster = ~hs2)
# AME thủ công: beta * mean(p(1-p)) trên mẫu thực sự dùng (loại hs2 FE separation do fixest)
eta <- predict(m_lgt, type = "link"); p <- plogis(eta)
used <- obs(m_lgt)
ame_scale <- mean(p * (1 - p))
ame <- data.table(term = names(coef(m_lgt)), logit_beta = coef(m_lgt), ame = coef(m_lgt) * ame_scale,
                  lpm_beta = coef(m_lpm)[names(coef(m_lgt))])
cat(sprintf("Logit N used = %d (LPM N = %d); mean p(1-p) = %.4f\n", length(used), nobs(m_lpm), ame_scale))
print(ame); fwrite(ame, file.path(OUT, "logit_ame_vs_lpm.csv"))

# ---- C. Jackknife bỏ từng HS2 ------------------------------------------------
cat("\n=== C. Jackknife leave-one-HS2-out ===\n")
terms <- c("density", "normalizedPci", "fdi_share", "ln_prod", "max_lq_region")
jk <- rbindlist(lapply(levels(droplevels(base$hs2)), function(h) {
  m <- feols(f1, base[hs2 != h], cluster = ~hs2)
  ct <- coeftable(m)
  data.table(drop_hs2 = h, term = rownames(ct), est = ct[, 1], p = ct[, 4])
}))
jks <- jk[, .(min = min(est), max = max(est), share_p05 = mean(p < 0.05)), by = term]
print(jks); fwrite(jk, file.path(OUT, "jackknife_hs2.csv")); fwrite(jks, file.path(OUT, "jackknife_hs2_summary.csv"))
worst <- jk[term == "density"][order(est)][1]; cat("Density thấp nhất khi bỏ HS2 =", worst$drop_hs2, ":", round(worst$est, 4), "\n")

# ---- D. Theo năm, phi tuyến, tương tác ---------------------------------------
cat("\n=== D. Heterogeneity ===\n")
by_year <- rbindlist(lapply(sort(unique(base$year)), function(yy) {
  m <- feols(gain_rca_lead3 ~ density + normalizedPci | hs2, base[year == yy], cluster = ~hs2)
  ct <- coeftable(m); ci <- confint(m)
  data.table(year = yy, term = rownames(ct), est = ct[, 1], lo = ci[, 1], hi = ci[, 2], n = nobs(m))
}))
print(by_year); fwrite(by_year, file.path(OUT, "coef_by_year.csv"))

full[, rca_c := fcase(exportRca < 0.3, "RCA<0.3", exportRca < 0.7, "0.3-0.7", default = "0.7-1.0")]
full[, rca_c := factor(rca_c, levels = c("RCA<0.3", "0.3-0.7", "0.7-1.0"))]
mD1 <- feols(gain_rca_lead3 ~ i(rca_c, density, ref = "RCA<0.3") + i(rca_c, normalizedPci, ref = "RCA<0.3") + density + normalizedPci | hs2 + year,
             full, cluster = ~hs2)
cat("Tương tác theo dải RCA (toàn mẫu):\n"); print(summary(mD1))
mD2 <- feols(gain_rca_lead3 ~ density * normalizedPci | hs2 + year, full, cluster = ~hs2)
cat("Tương tác density x PCI:\n"); print(summary(mD2))
mD3 <- feols(gain_rca_lead3 ~ density + normalizedPci + exportRca + I(exportRca^2) | hs2 + year, full, cluster = ~hs2)
cat("Kiểm soát RCA hiện tại (mean reversion/ngưỡng):\n"); print(summary(mD3))
mD3b <- feols(gain_rca_lead3 ~ density + normalizedPci + exportRca + I(exportRca^2) | hs2 + year, base, cluster = ~hs2)
etable(mD3, mD3b, headers = c("Full", "VES-matched"))
fwrite(as.data.table(coeftable(mD3), keep.rownames = "term"), file.path(OUT, "model_with_rca_control_full.csv"))

# Mô hình có kiểm soát RCA trên mẫu khớp VES (N = 3.203)
mD4 <- feols(gain_rca_lead3 ~ density + normalizedPci + exportRca + I(exportRca^2) | hs2 + year, base, cluster = ~hs2)
fwrite(as.data.table(coeftable(mD4), keep.rownames = "term"), file.path(OUT, "model_with_rca_control_matched.csv"))
cat("\n=== Mô hình có kiểm soát RCA trên mẫu khớp VES ===\n"); print(summary(mD4))

# ---- E. Chẩn đoán ------------------------------------------------------------
cat("\n=== E. Diagnostics ===\n")
Xc <- cor(base[, .(density, normalizedPci, fdi_share, ln_prod, max_lq_region)], use = "complete.obs"); print(round(Xc, 3))
vif <- sapply(names(base[, .(density, normalizedPci, fdi_share, ln_prod, max_lq_region)]), function(v) {
  o <- setdiff(c("density", "normalizedPci", "fdi_share", "ln_prod", "max_lq_region"), v)
  1 / (1 - summary(lm(reformulate(o, v), data = base))$r.squared)
}); cat("VIF:\n"); print(round(vif, 2))
cat("Số HS2 cluster:", uniqueN(base$hs2), "| số năm:", uniqueN(base$year), "(2022-24 không có lead3; 2020 loại do VES trùng)\n")
res <- data.table(fit = fitted(m_lpm), r = resid(m_lpm))
cat("Fitted LPM ngoài [0,1]:", sum(res$fit < 0 | res$fit > 1), "/", nrow(res), "\n")
cat("Breusch-Pagan-like: cor(r^2, fit) =", round(cor(res$r^2, res$fit), 3), " => cluster SE cần thiết\n")

# ---- Hình --------------------------------------------------------------------
th <- theme_classic(base_size = 11)
# 1. Coef plot chuẩn hóa
sdv <- sapply(terms, function(v) sd(base[[v]], na.rm = TRUE))
ci <- as.data.table(confint(m_lpm), keep.rownames = "term"); setnames(ci, c("term", "lo", "hi"))
ci[, est := coef(m_lpm)[term]][, `:=`(est = est * sdv[term], lo = lo * sdv[term], hi = hi * sdv[term])]
p1 <- ggplot(ci, aes(est * 100, reorder(term, est))) + geom_vline(xintercept = 0, lty = 2, col = "grey50") +
  geom_pointrange(aes(xmin = lo * 100, xmax = hi * 100), col = "#0f4c81") +
  labs(x = "Hiệu ứng của +1 SD (điểm phần trăm xác suất chuyển RCA>=1), CI 95% cluster HS2", y = NULL,
       title = "Hệ số chuẩn hóa (LPM TWFE, VES-matched)") + th
ggsave(file.path(FIG, "e5_coef_standardized.png"), p1, width = 7.5, height = 4, dpi = 300)
# 2. Jackknife density
p2 <- ggplot(jk[term %in% c("density", "normalizedPci", "max_lq_region")], aes(est)) + geom_histogram(bins = 25, fill = "#0f766e", col = "white") +
  facet_wrap(~term, scales = "free") + geom_vline(xintercept = 0, lty = 2) + labs(x = "Hệ số khi bỏ từng HS2", y = "Số lần", title = "Jackknife leave-one-HS2-out") + th
ggsave(file.path(FIG, "e6_jackknife.png"), p2, width = 9, height = 3.5, dpi = 300)
# 3. Theo năm
p3 <- ggplot(by_year, aes(year, est)) + geom_hline(yintercept = 0, lty = 2, col = "grey50") +
  geom_pointrange(aes(ymin = lo, ymax = hi), col = "#b91c1c") + facet_wrap(~term, scales = "free_y") +
  labs(x = "Năm gốc t", y = "Hệ số (FE HS2)", title = "Ổn định theo năm của density và PCI") + th
ggsave(file.path(FIG, "e7_coef_by_year.png"), p3, width = 9, height = 3.6, dpi = 300)
# 4. Residual vs fitted
p4 <- ggplot(res, aes(fit, r)) + geom_point(alpha = .25, size = .8, col = "#334155") + geom_smooth(se = FALSE, col = "#b91c1c") +
  labs(x = "Giá trị dự báo LPM", y = "Phần dư", title = "Phần dư vs dự báo (LPM, dị phương sai theo cấu trúc)") + th
ggsave(file.path(FIG, "e8_resid_fitted.png"), p4, width = 6.5, height = 4, dpi = 300)
cat("Run finished:", format(Sys.time()), "\n"); sink()
