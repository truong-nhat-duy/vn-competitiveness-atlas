# ==============================================================================
# 02_extract_ves_agg.R
# Tổng hợp dữ liệu vi mô VES (2018-2024) thành bảng tổng hợp cấp ngành x vùng x năm.
# KHÔNG lưu dữ liệu vi mô (cấp doanh nghiệp/MST). Chỉ lưu số tổng và giá trị trung vị
# để bảo mật tuyệt đối, phục vụ tích hợp với Harvard Atlas và phân tích vùng.
#
# Đầu ra:
#   - data/processed/ves_industry_region_year.csv
#   - data/processed/ves_p34_summary_2024.csv
# ==============================================================================

suppressMessages({
  library(data.table)
  library(haven)
})

# Đường dẫn tới thư mục Luận án UEH (VES pipeline)
ROOT_VES <- Sys.getenv("VES_ROOT", "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/02. data & code pipeline")
VES_DERIVED <- file.path(ROOT_VES, "03. replication_output", "derived")
PANEL_RDS <- Sys.getenv("VES_PANEL_RDS", "D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/06. ban cuoi nop truong/02_Ma_nguon_va_ket_qua/02_ket_qua/panel_clean.rds")

OUT_DIR <- file.path(dirname(dirname(sys.frame(1)$ofile)), "data", "processed")
if (!dir.exists(OUT_DIR)) OUT_DIR <- "D:/01. HOC HANH/04. Cac du an hop tac NC/21. thay Nam_phan tich bctc/02. Trade_project/vn_competitiveness_atlas/data/processed"
dir.create(OUT_DIR, recursive = TRUE, showWarnings = FALSE)

cat("Bắt đầu tổng hợp dữ liệu VES...\n")

# Định nghĩa 6 vùng kinh tế và 4 KEZ (từ 00_regions.R)
source("D:/01. HOC HANH/13. UEH/05. MON HOC/HOC KY LUAN VAN/06. ban cuoi nop truong/02_Ma_nguon_va_ket_qua/01_code_R/00_regions.R")

# Đọc panel nếu đã có, hoặc tạo từ các file năm đã extract
if (file.exists(PANEL_RDS)) {
  cat("Đọc panel sạch có sẵn:", PANEL_RDS, "\n")
  dt <- readRDS(PANEL_RDS)
} else {
  cat("Đang đọc và gộp các file rds năm từ VES_DERIVED...\n")
  files <- list.files(VES_DERIVED, pattern = "dn20[0-9]{2}_fin\\.rds$", full.names = TRUE)
  # Loại năm 2020 do lỗi nhầm file
  files <- grep("dn2020", files, value = TRUE, invert = TRUE)
  dt_list <- lapply(files, readRDS)
  dt <- rbindlist(dt_list, fill = TRUE)
}

# Chuẩn hóa biến ngành và vùng
if (!"region" %in% names(dt) && "province" %in% names(dt)) {
  dt[, region := assign_region(sprintf("%02d", as.integer(province)), REGION6)]
  dt[, kez := assign_region(sprintf("%02d", as.integer(province)), KEZ)]
}

if (!"vsic2" %in% names(dt) && "vsic5" %in% names(dt)) {
  dt[, vsic2 := substr(as.character(vsic5), 1, 2)]
}

# Tổng hợp ẩn danh cấp Ngành (VSIC-2) x Vùng (Region) x Năm
agg <- dt[!is.na(vsic2) & !is.na(region), .(
  n_firms = .N,
  n_fdi = sum(as.integer(fdi_code | (!is.na(sh_for) & sh_for >= 50)), na.rm = TRUE),
  n_soe = sum(as.integer(soe_code | (!is.na(sh_state) & sh_state > 50)), na.rm = TRUE),
  total_labor = sum(labor, na.rm = TRUE),
  med_labor = as.numeric(median(labor, na.rm = TRUE)),
  total_revenue_bVND = sum(revenue, na.rm = TRUE) / 1000,
  med_revenue_mVND = as.numeric(median(revenue, na.rm = TRUE)),
  total_assets_bVND = sum(assets, na.rm = TRUE) / 1000,
  med_wage_per_worker = as.numeric(median(wage / pmax(labor, 1), na.rm = TRUE)),
  share_loss = mean(profit < 0, na.rm = TRUE)
), by = .(vsic2, region, year)]

# Tính tỷ trọng FDI và SOE
agg[, `:=`(
  fdi_firm_share = round(n_fdi / n_firms, 4),
  soe_firm_share = round(n_soe / n_firms, 4),
  revenue_per_worker_mVND = round(total_revenue_bVND * 1000 / pmax(total_labor, 1), 2)
)]

out_csv <- file.path(OUT_DIR, "ves_industry_region_year.csv")
fwrite(agg[order(year, region, vsic2)], out_csv)
cat("Đã ghi tổng hợp VES:", out_csv, "| Số dòng:", nrow(agg), "\n")
