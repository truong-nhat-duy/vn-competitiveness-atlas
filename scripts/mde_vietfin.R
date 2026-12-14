# ==============================================================================
# 05e_mde_vietfin.R
# MDE (80% power, 5% two-sided) cho bien phu thuoc tai chinh trong mau Vietfin.
# ==============================================================================
suppressMessages({library(data.table); library(fixest)})
BASE <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas"
PROC <- file.path(BASE,"data","processed")
logc <- file(file.path(PROC,"econometrics","05e_mde_vietfin.log"),open="wt")
sink(logc, split=TRUE)
cat("Run started:",format(Sys.time()),"\n")

dt  <- fread(file.path(PROC,"merged_hs4_ves_panel.csv"))
sub <- dt[exportRca < 1 & !is.na(gain_rca_lead3) & !is.na(med_roa) &
          !is.na(med_gross_margin) & !is.na(med_debt_to_equity)]
sub[, `:=`(hs2 = factor(hs2), ln_prod = log(pmax(prod_mVND_worker, 1e-6)))]
cat(sprintf("Mau Vietfin: N=%d, %d cacm HS2, nam: %s\n", nrow(sub), uniqueN(sub$hs2),
            paste(sort(unique(sub$year)), collapse=",")))

m1 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region + med_roa |
              hs2 + year, data=sub, cluster=~hs2)
m3 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region |
              hs2 + year, data=sub, cluster=~hs2)
m2 <- feols(gain_rca_lead3 ~ density + normalizedPci + fdi_share + ln_prod + max_lq_region +
              med_roa + med_gross_margin + med_debt_to_equity | hs2 + year,
            data=sub, cluster=~hs2)

cat("\n--- (3) Mo rong Vietfin ---\n"); print(summary(m2))
cat("\n--- (2) Baseline cung mau ---\n"); print(summary(m3))

names_b <- c("med_roa","med_gross_margin","med_debt_to_equity")
se2 <- sqrt(diag(vcov(m2)))[names_b]
cat("\nMDE (1.96+0.8416)*SE, moi bien:\n")
print(data.table(bien=names_b, estimate=coef(m2)[names_b], se=se2,
                mde=(1.96+0.8416)*se2))

cat(sprintf("\nSigma residual: %d bien = %.4f ; 1 bien = %.4f\n",
            3, sd(residuals(m2)), sd(residuals(m1))))
cat("SD med_roa trong mau:", sd(sub$med_roa), "\n")
cat("SD med_gross_margin trong mau:", sd(sub$med_gross_margin), "\n")
cat("SD med_debt_to_equity trong mau:", sd(sub$med_debt_to_equity), "\n")
cat("Di lan tinh moi bien (IQR-based, 1.349*IQR):\n")
print(c(med_roa=1.349*IQR(sub$med_roa), med_gross_margin=1.349*IQR(sub$med_gross_margin),
        med_debt_to_equity=1.349*IQR(sub$med_debt_to_equity)))
sink(); close(logc)
cat("Done. Log:", file.path(PROC,"econometrics","05e_mde_vietfin.log"),"\n")
