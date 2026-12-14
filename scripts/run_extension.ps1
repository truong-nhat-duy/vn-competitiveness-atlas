$ErrorActionPreference = "Continue"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
& "$root\.venv\Scripts\python.exe" "$root\scripts\08_ml_validation_extension.py"
& "C:\Program Files\R\R-4.5.2\bin\Rscript.exe" "$root\scripts\08b_econometrics_extension.R"
