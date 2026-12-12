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

Write-Host "=== [2/6] Aggregate VES microdata (anonymized) ===" -ForegroundColor Cyan
& $RExe scripts/02_extract_ves_agg.R

Write-Host "=== [3/6] Extract Vietfin listed firm data ===" -ForegroundColor Cyan
& $PyExe scripts/03_extract_vietfin.py

Write-Host "=== [4/6] Merge & compute intl benchmarks, LQ, panel ===" -ForegroundColor Cyan
& $PyExe scripts/04_merge_and_metrics.py

Write-Host "=== [5/6] Run econometrics (fixest) ===" -ForegroundColor Cyan
& $RExe scripts/05_econometrics.R

Write-Host "=== [6/6] Build web JSON bundle ===" -ForegroundColor Cyan
& $PyExe scripts/06_build_web_data.py

Write-Host "=== PIPELINE COMPLETED ===" -ForegroundColor Green
