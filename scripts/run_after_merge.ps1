$ErrorActionPreference = "Stop"
$ProjRoot = Split-Path -Parent $PSScriptRoot
$PyExe = "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\.venv\Scripts\python.exe"
$RExe = "C:\Program Files\R\R-4.5.2\bin\Rscript.exe"
Set-Location $ProjRoot

Write-Host "=== 04b_ml_upgrading ===" -ForegroundColor Cyan
& $PyExe scripts/04b_ml_upgrading.py

Write-Host "=== 04c_unsupervised_cluster_discovery ===" -ForegroundColor Cyan
& $PyExe scripts/04c_unsupervised_cluster_discovery.py

Write-Host "=== 05_econometrics ===" -ForegroundColor Cyan
& $RExe scripts/05_econometrics.R

Write-Host "=== 05c_robustness_econometrics ===" -ForegroundColor Cyan
& $RExe scripts/05c_robustness_econometrics.R

Write-Host "=== 05b_export_paper_assets ===" -ForegroundColor Cyan
& $PyExe scripts/05b_export_paper_assets.py

Write-Host "=== 06_build_web_data ===" -ForegroundColor Cyan
& $PyExe scripts/06_build_web_data.py

Write-Host "=== DONE ===" -ForegroundColor Green
