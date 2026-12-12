# ==============================================================================
# 02_extract_ves_agg.R
# Tổng hợp ẩn danh dữ liệu vi mô VES (2018-2024) thành bảng cấp ngành x vùng x năm.
# KHÔNG lưu dữ liệu vi mô (MST). Chỉ xuất số tổng và trung vị.
# ==============================================================================

suppressMessages({
  library(data.table)
})

PANEL_RDS <- Sys.getenv(
  "VES_PANEL_RDS",
  "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline/03. replication_output/VES_est_2018_2024.rds"
)
OUT_DIR <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas/data/processed"
dir.create(OUT_DIR, recursive = TRUE, showWarnings = FALSE)

source("D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/06. ban cuoi nop truong/02_Ma_nguon_va_ket_qua/01_code_R/00_regions.R")

if (!file.exists(PANEL_RDS)) {
  stop("Khong tim thay file panel VES: ", PANEL_RDS)
}

cat("Dang doc panel VES:", PANEL_RDS, "\n")
dt <- as.data.table(readRDS(PANEL_RDS))
cat("So dong:", nrow(dt), "| So cot:", ncol(dt), "\n")
cat("Cac cot co san:", paste(head(names(dt), 40), collapse = ", "), "\n")

# Chuan hoa ma tinh -> 6 vung kinh te
prov_col <- intersect(c("prov_base", "province", "matinh"), names(dt))[1]
if (is.na(prov_col)) stop("Khong tim thay cot ma tinh trong VES panel")
dt[, prov_str := sprintf("%02d", as.integer(get(prov_col)))]
dt[, region := assign_region(prov_str, REGION6)]

# Chuan hoa VSIC-2
if (!"vsic2" %in% names(dt)) {
  vcol <- intersect(c("vsic5_base", "vsic5"), names(dt))[1]
  dt[, vsic2 := substr(as.character(get(vcol)), 1, 2)]
}
dt[, vsic2 := sprintf("%02d", as.integer(vsic2))]

# Chuan hoa bien so huu & quy mo (dung cot goc hoac khoi phuc tu log)
if ("fdi_base" %in% names(dt)) {
  dt[, is_fdi := as.integer(fdi_base %in% TRUE)]
} else if ("ownership" %in% names(dt)) {
  dt[, is_fdi := as.integer(ownership == "FDI")]
} else {
  dt[, is_fdi := 0L]
}

if ("soe_base" %in% names(dt)) {
  dt[, is_soe := as.integer(soe_base %in% TRUE)]
} else if ("ownership" %in% names(dt)) {
  dt[, is_soe := as.integer(ownership == "SOE")]
} else {
  dt[, is_soe := 0L]
}

if (!"labor" %in% names(dt) && "ln_labor" %in% names(dt)) dt[, labor := exp(ln_labor)]
if (!"r_revenue" %in% names(dt) && "ln_rev" %in% names(dt)) dt[, r_revenue := exp(ln_rev)]
if (!"r_assets" %in% names(dt) && "ln_assets" %in% names(dt)) dt[, r_assets := exp(ln_assets)]
if (!"profitable" %in% names(dt)) dt[, profitable := NA_integer_]

# Tong hop an danh theo vsic2 x region x year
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
