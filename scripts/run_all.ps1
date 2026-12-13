# Pipeline chay toan bo du an Vietnam Competitiveness Atlas (Windows PowerShell)
$ErrorActionPreference = "Stop"

$ProjRoot = Split-Path -Parent $PSScriptRoot
$PyExe = "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\.venv\Scripts\python.exe"
$RExe = "C:\Program Files\R\R-4.5.2\bin\Rscript.exe"

Set-Location $ProjRoot

if (-not (Test-Path "data/raw_public/atlas_intl_hs4_2015_2024.parquet")) {
    Write-Host "=== [1/6] Fetch Harvard Atlas (VN, ASEAN, Asia, Global) ===" -ForegroundColor Cyan
    & $PyExe scripts/01_fetch_atlas_intl.py
} else {
    Write-Host "=== [1/6] Harvard Atlas cache found, skipping fetch ===" -ForegroundColor Yellow
}

if (-not (Test-Path "data/raw_public/wb_wdi_macro_2015_2024.csv")) {
    Write-Host "=== [1b/6] Fetch World Bank WDI/WGI macro indicators ===" -ForegroundColor Cyan
    & $PyExe scripts/01b_fetch_wdi_macro.py
} else {
    Write-Host "=== [1b/6] World Bank WDI cache found, skipping fetch ===" -ForegroundColor Yellow
}

if (-not (Test-Path "data/processed/ves_industry_region_year.csv")) {
    Write-Host "=== [2/8] Aggregate VES microdata (anonymized) ===" -ForegroundColor Cyan
    & $RExe scripts/02_extract_ves_agg.R
} else {
    Write-Host "=== [2/8] VES aggregate cache found, skipping R extraction ===" -ForegroundColor Yellow
}

Write-Host "=== [3/6] Extract Vietfin listed firm data ===" -ForegroundColor Cyan
& $PyExe scripts/03_extract_vietfin.py

Write-Host "=== [4/7] Merge & compute intl benchmarks, LQ, panel ===" -ForegroundColor Cyan
& $PyExe scripts/04_merge_and_metrics.py

Write-Host "=== [4b/8] Train ML upgrading models (Stratified 5-Fold CV) ===" -ForegroundColor Cyan
& $PyExe scripts/04b_ml_upgrading.py

Write-Host "=== [4c/8] Unsupervised discovery: EDA, Factor Analysis, DBSCAN, BIRCH & SHAP ===" -ForegroundColor Cyan
& $PyExe scripts/04c_unsupervised_cluster_discovery.py

Write-Host "=== [5/8] Run econometrics (fixest) ===" -ForegroundColor Cyan
& $RExe scripts/05_econometrics.R
& $RExe scripts/05c_robustness_econometrics.R

Write-Host "=== [5b/8] Export 300-DPI figures & LaTeX tables ===" -ForegroundColor Cyan
& $PyExe scripts/05b_export_paper_assets.py

Write-Host "=== [6/8] Build web JSON bundle ===" -ForegroundColor Cyan
& $PyExe scripts/06_build_web_data.py

Write-Host "=== [7/8] Copy Gemini illustrations to web/assets/ ===" -ForegroundColor Cyan
$PicSrc = "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\02. Trade_project\picture"
$PicDst = "$ProjRoot\web\assets\pictures"
if (Test-Path $PicSrc) {
    New-Item -ItemType Directory -Force -Path $PicDst | Out-Null
    Copy-Item "$PicSrc\*.png" -Destination $PicDst -Force
}

Write-Host "=== PIPELINE COMPLETED ===" -ForegroundColor Green
