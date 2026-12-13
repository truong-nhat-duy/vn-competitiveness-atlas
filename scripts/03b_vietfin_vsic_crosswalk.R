# ==============================================================================
# 03b_vietfin_vsic_crosswalk.R
# Xay crosswalk ticker -> VSIC-2 cho 1.970 DN niem yet (Vietfin) bang cach ghep MST
# (tax_id trong dim_company cua vietfin_gold.duckdb) voi du lieu vi mo VES.
#
# LUU Y VE CACH DOC DUCKDB: R 4.5.2 tren may nay KHONG cai package `duckdb`
# (requireNamespace('duckdb') == FALSE). Vi vay buoc doc `dim_company` duoc lam
# bang Python (scripts/03a_export_dim_company.py) xuat ra CSV tam
# `data/processed/_tmp/company_master_taxid.csv`, script nay doc CSV do roi XOA
# tep tam o cuoi (tep do chua MST - nguyen tac rieng tu cua du an).
#
# Nguon VSIC-2:
#   - VES_est_2018_2024.rds (uu tien): cot `mst`, `vsic5_base`, `prov_base`, `year`
#   - dn2015_fin.rds ... dn2018_fin.rds (bo sung): cot tho `ma_thue`, `nganh_kd`, `tinh`
# Cac ham chuan hoa fix_mst / fix_vsic / fix_prov COPY NGUYEN VAN tu
# scripts/02_extract_ves_agg.R.
#
# Output: data/processed/vietfin_vsic2_crosswalk.csv
#         cot: ticker, vsic2, vsic5, prov_base, region, match_source
#         (KHONG xuat mst / tax_id / company_name)
# Log:    data/processed/03b_vietfin_vsic_crosswalk.log
# ==============================================================================

suppressMessages({
  library(data.table)
  library(bit64)
})

set.seed(20261213)  # khong co buoc ngau nhien, ghi seed de tai lap

BASE     <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas"
PROC     <- file.path(BASE, "data", "processed")
TMP_DIR  <- file.path(PROC, "_tmp")
DER_DIR  <- "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline/03. replication_output/derived"
PANEL_RDS <- "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline/03. replication_output/VES_est_2018_2024.rds"
REGIONS_R <- "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/06. ban cuoi nop truong/02_Ma_nguon_va_ket_qua/01_code_R/00_regions.R"

dir.create(PROC, recursive = TRUE, showWarnings = FALSE)
log_con <- file(file.path(PROC, "03b_vietfin_vsic_crosswalk.log"), open = "wt")
sink(log_con, split = TRUE)
cat("Run started:", format(Sys.time()), "\n")
cat("Seed: 20261213\n\n")

source(REGIONS_R)

# ---- Helpers: COPY NGUYEN VAN tu 02_extract_ves_agg.R ------------------------
fix_mst <- function(v) {
  s <- if (inherits(v, "integer64")) as.character(v) else trimws(as.character(v))
  s <- gsub("\\.0+$", "", s)
  digits <- grepl("^[0-9]+$", s)
  s[digits & nchar(s) < 10 & nchar(s) >= 8] <- formatC(as.numeric(s[digits & nchar(s) < 10 & nchar(s) >= 8]), width = 10, flag = "0", format = "f", digits = 0)
  s[!(digits & nchar(s) == 10)] <- NA_character_
  s
}

fix_prov <- function(x) {
  x <- trimws(as.character(x))
  ifelse(grepl("^[0-9]+$", x), sprintf("%02d", as.integer(x)), x)
}

fix_vsic <- function(v) {
  s <- trimws(as.character(v)); s <- gsub("\\.0+$", "", s)
  ok <- grepl("^[0-9]+$", s)
  s[ok & nchar(s) == 4] <- paste0("0", s[ok & nchar(s) == 4])
  s[!(ok & nchar(s) == 5)] <- NA_character_
  s
}

# ---- 1. Doc danh sach DN niem yet (CSV tam tu 03a) ---------------------------
tmp_fp <- file.path(TMP_DIR, "company_master_taxid.csv")
if (!file.exists(tmp_fp)) {
  stop("Thieu tep tam: ", tmp_fp, "\nChay truoc: scripts/03a_export_dim_company.py")
}
cm <- fread(tmp_fp, colClasses = "character")
n_master <- nrow(cm)
stopifnot(n_master == 1970L)
stopifnot(!any(duplicated(cm$ticker)))

cm[, mst := fix_mst(tax_id)]
n_taxid_raw   <- sum(!is.na(cm$tax_id) & nzchar(cm$tax_id))
n_mst_valid   <- sum(!is.na(cm$mst))
cat(sprintf("DN niem yet trong company_master: %d\n", n_master))
cat(sprintf("Co tax_id tho (dim_company): %d\n", n_taxid_raw))
cat(sprintf("MST hop le sau fix_mst (10 chu so): %d (%.2f%% tren 1970)\n\n",
            n_mst_valid, 100 * n_mst_valid / n_master))

# MST co the trung (cong ty me/con cung MST) -> de-duplicate khoa truoc khi merge 1:1
dup_mst <- cm[!is.na(mst), .N, by = mst][N > 1]
if (nrow(dup_mst) > 0) {
  cat(sprintf("CANH BAO: %d MST xuat hien o >1 ticker (tong %d ticker).\n",
              nrow(dup_mst), sum(dup_mst$N)))
  print(dup_mst[order(-N)][1:min(10, nrow(dup_mst))])
  cat("\n")
}

# ---- 2. Bang tra MST -> VSIC5 tu VES -----------------------------------------
# 2a. Nguon uu tien: VES_est_2018_2024.rds (vsic5_base, prov_base), lay nam MOI NHAT moi MST
if (!file.exists(PANEL_RDS)) stop("Khong tim thay panel VES: ", PANEL_RDS)
ves <- as.data.table(readRDS(PANEL_RDS))
cat(sprintf("VES_est_2018_2024.rds: %d dong, %d MST duy nhat\n", nrow(ves), uniqueN(ves$mst)))

vcol <- intersect(c("vsic5_base", "vsic5"), names(ves))[1]
pcol <- intersect(c("prov_base", "province", "matinh"), names(ves))[1]
lk_panel <- ves[, .(mst = fix_mst(mst),
                    vsic5 = fix_vsic(get(vcol)),
                    prov_base = fix_prov(get(pcol)),
                    year = as.integer(year))]
lk_panel <- lk_panel[!is.na(mst) & !is.na(vsic5)]
setorder(lk_panel, mst, -year)
lk_panel <- lk_panel[!duplicated(mst)]                    # de-dup khoa -> merge 1:1
lk_panel[, `:=`(match_source = "VES_est_2018_2024", year = NULL)]
stopifnot(!any(duplicated(lk_panel$mst)))
cat(sprintf("  -> bang tra (uu tien): %d MST duy nhat co vsic5\n", nrow(lk_panel)))

# 2b. Nguon bo sung: dn2015_fin.rds ... dn2018_fin.rds (cot tho)
read_early_lookup <- function(y) {
  fp <- file.path(DER_DIR, sprintf("dn%d_fin.rds", y))
  if (!file.exists(fp)) { cat(sprintf("  [%d] thieu tep, bo qua: %s\n", y, fp)); return(NULL) }
  x <- as.data.table(readRDS(fp))
  o <- data.table(mst       = fix_mst(x$ma_thue),
                  vsic5     = fix_vsic(x$nganh_kd),
                  prov_base = fix_prov(x$tinh),
                  year      = as.integer(y))
  o <- o[!is.na(mst) & !is.na(vsic5)]
  cat(sprintf("  [%d] raw=%d | mst+vsic5 hop le=%d\n", y, nrow(x), nrow(o)))
  o
}
cat("\nDoc nguon bo sung dn2015-2018_fin.rds:\n")
lk_early <- rbindlist(lapply(2015:2018, read_early_lookup), use.names = TRUE)
setorder(lk_early, mst, -year)
lk_early <- lk_early[!duplicated(mst)]                    # de-dup khoa -> merge 1:1
lk_early[, `:=`(match_source = "VES_dn2015_2018", year = NULL)]
stopifnot(!any(duplicated(lk_early$mst)))
cat(sprintf("  -> bang tra (bo sung): %d MST duy nhat co vsic5\n\n", nrow(lk_early)))

# ---- 3. Merge 1:1 (uu tien panel, bo sung bang early) ------------------------
cw <- cm[, .(ticker, exchange, mst)]
n_before <- nrow(cw)

cw <- merge(cw, lk_panel, by = "mst", all.x = TRUE, sort = FALSE)
stopifnot(nrow(cw) == n_before)            # merge 1:1, khong nhan dong

# Bo sung cho cac ticker chua khop
cw <- merge(cw, lk_early, by = "mst", all.x = TRUE, sort = FALSE,
            suffixes = c("", "_e"))
stopifnot(nrow(cw) == n_before)
need <- is.na(cw$vsic5) & !is.na(cw$vsic5_e)
cw[need, `:=`(vsic5 = vsic5_e, prov_base = prov_base_e, match_source = match_source_e)]
cw[, c("vsic5_e", "prov_base_e", "match_source_e") := NULL]

cw[is.na(match_source), match_source := fifelse(is.na(mst), "no_tax_id", "unmatched_in_VES")]
cw[, vsic2 := substr(vsic5, 1, 2)]
cw[, region := assign_region(prov_base, REGION6)]

# ---- 4. Kiem tra bat buoc ----------------------------------------------------
stopifnot(nrow(cw) == 1970L)
stopifnot(!any(duplicated(cw$ticker)))
stopifnot(all(is.na(cw$vsic2) | grepl("^[0-9]{2}$", cw$vsic2)))
stopifnot(all(is.na(cw$vsic5) | grepl("^[0-9]{5}$", cw$vsic5)))

# ---- 5. Bao cao --------------------------------------------------------------
n_matched <- cw[!is.na(vsic2), .N]
cat("=== TY LE KHOP MST -> VSIC-2 ===\n")
cat(sprintf("Khop / 1970 DN niem yet       : %d (%.2f%%)\n", n_matched, 100 * n_matched / 1970))
cat(sprintf("Khop / %d DN co MST hop le  : %d (%.2f%%)\n",
            n_mst_valid, n_matched, 100 * n_matched / max(n_mst_valid, 1)))
cat("\nPhan theo nguon khop:\n")
print(cw[, .N, by = match_source][order(-N)])

cat("\nPhan bo VSIC-2 (top 20):\n")
print(cw[!is.na(vsic2), .N, by = vsic2][order(-N)][1:min(20, .N)])
cat(sprintf("\nTong so nganh VSIC-2 khac nhau: %d\n", cw[!is.na(vsic2), uniqueN(vsic2)]))

cat("\nPhan bo vung (region):\n")
print(cw[, .N, by = region][order(-N)])

# ---- 6. Xuat (khong co mst / tax_id / company_name) --------------------------
out <- cw[, .(ticker, vsic2, vsic5, prov_base, region, match_source)]
stopifnot(!any(c("mst", "tax_id", "company_name", "address", "phone") %in% names(out)))
out_fp <- file.path(PROC, "vietfin_vsic2_crosswalk.csv")
fwrite(out[order(ticker)], out_fp)
cat("\nDa ghi crosswalk:", out_fp, "| So dong:", nrow(out), "\n")

# ---- 7. Xoa tep tam chua MST -------------------------------------------------
unlink(tmp_fp)
if (length(list.files(TMP_DIR)) == 0) unlink(TMP_DIR, recursive = TRUE)
cat("Da xoa tep tam chua MST:", tmp_fp, "\n")

cat("Run finished:", format(Sys.time()), "\n")
sink()
close(log_con)
