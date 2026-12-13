# ==============================================================================
# 02_extract_ves_agg.R
# Tổng hợp ẩn danh dữ liệu vi mô VES (2015-2024, loại năm 2020) thành bảng cấp ngành x vùng x năm.
# Nguồn:
#   - 2015-2017: derived/dn2015_fin.rds, dn2016_fin.rds, dn2017_fin.rds (đã trích từ raw .dta)
#   - 2018-2024: VES_est_2018_2024.rds (loại năm 2020 vì trùng 99.9996% MST với năm 2015)
#   - Giảm phát giá 2018 bằng cpi.dta
# KHÔNG lưu dữ liệu vi mô (MST). Chỉ xuất số tổng và trung vị.
# ==============================================================================

suppressMessages({
  library(data.table)
  library(haven)
  library(bit64)
})

RAW_DIR <- "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline/02. Data VES 2018_2024"
DER_DIR <- "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline/03. replication_output/derived"
PANEL_RDS <- Sys.getenv(
  "VES_PANEL_RDS",
  "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline/03. replication_output/VES_est_2018_2024.rds"
)
OUT_DIR <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas/data/processed"
dir.create(OUT_DIR, recursive = TRUE, showWarnings = FALSE)

log_con <- file(file.path(OUT_DIR, "02_extract_ves_agg.log"), open = "wt")
sink(log_con, split = TRUE)
cat("Run started:", format(Sys.time()), "\n")

source("D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/06. ban cuoi nop truong/02_Ma_nguon_va_ket_qua/01_code_R/00_regions.R")

# ---- Helpers (dong bo voi 01_build_panel.R) ----------------------------------
num <- function(v) {
  if (inherits(v, "integer64")) return(as.numeric(v))
  if (is.factor(v)) v <- as.character(v)
  if (is.character(v)) {
    s <- gsub("[[:space:]]", "", v); s[!nzchar(s)] <- NA_character_
    nc <- nchar(s) - nchar(gsub(",", "", s, fixed = TRUE)); hasdot <- grepl(".", s, fixed = TRUE)
    dec <- !is.na(s) & nc == 1 & !hasdot
    s[dec] <- sub(",", ".", s[dec], fixed = TRUE)
    th <- !is.na(s) & nc >= 1 & !dec
    s[th] <- gsub(",", "", s[th], fixed = TRUE)
    return(suppressWarnings(as.numeric(s)))
  }
  as.numeric(v)
}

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

# ---- Doc CPI (nam goc 2018) ---------------------------------------------------
cpi <- as.data.table(read_dta(file.path(RAW_DIR, "cpi.dta")))
cpi_2018 <- cpi[year == 2018, CPI]
cpi[, defl := cpi_2018 / CPI]

# ---- 1. Doc 2015-2017 tu derived/dn20xx_fin.rds -------------------------------
read_early <- function(y) {
  fp <- file.path(DER_DIR, sprintf("dn%d_fin.rds", y))
  if (!file.exists(fp)) stop("Thieu file: ", fp)
  x <- as.data.table(readRDS(fp))
  n_raw <- nrow(x)
  if (y %in% c(2015L, 2016L)) {
    rev_v <- num(x$kqkd5); prof_v <- num(x$kqkd20)
  } else {
    rev_v <- num(x$kqkd3); prof_v <- num(x$kqkd7)
  }
  o <- data.table(
    mst      = fix_mst(x$ma_thue),
    prov_str = fix_prov(x$tinh),
    vsic5    = fix_vsic(x$nganh_kd),
    labor    = num(x$ld11),
    revenue  = rev_v,
    profit   = prof_v,
    assets   = num(x$ts12),
    sh_state = num(x$von_nntw) + num(x$von_nndp),
    sh_for   = num(x$von_nn),
    lh       = sub("\\.0+$", "", trimws(as.character(x$lhdn))),
    year     = as.integer(y)
  )
  o <- o[!is.na(mst)]
  setorder(o, mst, -assets, -labor, na.last = TRUE)
  o <- o[!duplicated(mst)]

  d_fac <- cpi[year == y, defl]
  o[, `:=`(
    r_revenue  = revenue * d_fac,
    r_assets   = assets * d_fac,
    profitable = fifelse(!is.na(profit), as.integer(profit > 0), NA_integer_),
    is_fdi     = as.integer(lh == "10" | (!is.na(sh_for) & sh_for >= 50)),
    is_soe     = as.integer(lh %in% c("1", "2", "3") | (!is.na(sh_state) & sh_state > 50)),
    vsic2      = substr(vsic5, 1, 2),
    region     = assign_region(prov_str, REGION6)
  )]
  cat(sprintf("[%d] raw=%d | kept_unique_mst=%d\n", y, n_raw, nrow(o)))
  o[, .(mst, year, vsic2, region, is_fdi, is_soe, labor, r_revenue, r_assets, profitable)]
}

dt_early <- rbindlist(lapply(2015:2017, read_early))

# ---- 2. Doc 2018-2024 tu VES_est_2018_2024.rds (loai 2020) --------------------
if (!file.exists(PANEL_RDS)) stop("Khong tim thay file panel VES: ", PANEL_RDS)
cat("Dang doc panel VES 2018-2024:", PANEL_RDS, "\n")
dt_late <- as.data.table(readRDS(PANEL_RDS))
n_2020 <- dt_late[year == 2020L, .N]
dt_late <- dt_late[year != 2020L]
cat(sprintf("Da loai nam 2020 (%d dong) vi trung 99.9996%% MST voi nam 2015.\n", n_2020))

prov_col <- intersect(c("prov_base", "province", "matinh"), names(dt_late))[1]
dt_late[, prov_str := sprintf("%02d", as.integer(get(prov_col)))]
dt_late[, region := assign_region(prov_str, REGION6)]

if (!"vsic2" %in% names(dt_late)) {
  vcol <- intersect(c("vsic5_base", "vsic5"), names(dt_late))[1]
  dt_late[, vsic2 := substr(as.character(get(vcol)), 1, 2)]
}
dt_late[, vsic2 := sprintf("%02d", as.integer(vsic2))]

if ("fdi_base" %in% names(dt_late)) {
  dt_late[, is_fdi := as.integer(fdi_base %in% TRUE)]
} else if ("ownership" %in% names(dt_late)) {
  dt_late[, is_fdi := as.integer(ownership == "FDI")]
} else {
  dt_late[, is_fdi := 0L]
}

if ("soe_base" %in% names(dt_late)) {
  dt_late[, is_soe := as.integer(soe_base %in% TRUE)]
} else if ("ownership" %in% names(dt_late)) {
  dt_late[, is_soe := as.integer(ownership == "SOE")]
} else {
  dt_late[, is_soe := 0L]
}

if (!"labor" %in% names(dt_late) && "ln_labor" %in% names(dt_late)) dt_late[, labor := exp(ln_labor)]
if (!"r_revenue" %in% names(dt_late) && "ln_rev" %in% names(dt_late)) dt_late[, r_revenue := exp(ln_rev)]
if (!"r_assets" %in% names(dt_late) && "ln_assets" %in% names(dt_late)) dt_late[, r_assets := exp(ln_assets)]
if (!"profitable" %in% names(dt_late)) dt_late[, profitable := NA_integer_]

dt_late <- dt_late[, .(mst, year = as.integer(year), vsic2, region, is_fdi, is_soe, labor, r_revenue, r_assets, profitable)]

# ---- 3. Gop chuoi 2015-2024 (khong 2020) & tinh thong ke ----------------------
dt <- rbindlist(list(dt_early, dt_late), use.names = TRUE)
rm(dt_early, dt_late); invisible(gc())

cat("\n=== TONG HOP CHUOI VES 2015-2024 (LOAI 2020) ===\n")
cat("Tong quan sat (firm-years):", nrow(dt), "\n")
cat("So doanh nghiep duy nhat (unique MST):", uniqueN(dt$mst), "\n")
print(dt[, .(n_obs = .N, n_fdi = sum(is_fdi, na.rm = TRUE), n_soe = sum(is_soe, na.rm = TRUE)), by = year][order(year)])

agg <- dt[!is.na(vsic2) & !is.na(region), .(
  n_firms            = .N,
  n_fdi              = sum(is_fdi, na.rm = TRUE),
  n_soe              = sum(is_soe, na.rm = TRUE),
  total_labor        = sum(labor, na.rm = TRUE),
  med_labor          = as.numeric(median(labor, na.rm = TRUE)),
  total_revenue_bVND = sum(r_revenue, na.rm = TRUE) / 1000,
  med_revenue_mVND   = as.numeric(median(r_revenue, na.rm = TRUE)),
  total_assets_bVND  = sum(r_assets, na.rm = TRUE) / 1000,
  share_profitable   = mean(profitable, na.rm = TRUE)
), by = .(vsic2, region, year)]

agg[, `:=`(
  fdi_firm_share          = round(n_fdi / n_firms, 4),
  soe_firm_share          = round(n_soe / n_firms, 4),
  revenue_per_worker_mVND = round(total_revenue_bVND * 1000 / pmax(total_labor, 1), 2)
)]

out_csv <- file.path(OUT_DIR, "ves_industry_region_year.csv")
fwrite(agg[order(year, region, vsic2)], out_csv)
cat("Da ghi tong hop VES:", out_csv, "| So dong:", nrow(agg), "\n")
sink()
close(log_con)
