# Pipeline chạy toàn bộ dự án Vietnam Competitiveness Atlas (Windows PowerShell)
$ErrorActionPreference = "Stop"

$ProjRoot = Split-Path -Parent $PSScriptRoot
$PyExe = "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\.venv\Scripts\python.exe"

Set-Location $ProjRoot

Write-Host "=== [1/6] Tải Harvard Atlas quốc tế (VN, ASEAN, Châu Á, Toàn cầu) ===" -ForegroundColor Cyan
& $PyExe scripts/01_fetch_atlas_intl.py

Write-Host "=== [2/6] Tổng hợp ẩn danh dữ liệu doanh nghiệp VES ===" -ForegroundColor Cyan
Rscript scripts/02_extract_ves_agg.R

Write-Host "=== [3/6] Trích xuất dữ liệu Vietfin ===" -ForegroundColor Cyan
& $PyExe scripts/03_extract_vietfin.py

Write-Host "=== [4/6] Tính chỉ số quốc tế, LQ vùng và ghép đa nguồn ===" -ForegroundColor Cyan
& $PyExe scripts/04_merge_and_metrics.py

Write-Host "=== [5/6] Ước lượng kinh tế lượng (fixest) ===" -ForegroundColor Cyan
Rscript scripts/05_econometrics.R

Write-Host "=== [6/6] Đóng gói JSON cho website ===" -ForegroundColor Cyan
& $PyExe scripts/06_build_web_data.py

Write-Host "=== HOÀN TẤT PIPELINE ===" -ForegroundColor Green
