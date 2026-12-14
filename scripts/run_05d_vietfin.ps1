$ErrorActionPreference = "Stop"
$ProjRoot = Split-Path -Parent $PSScriptRoot
$RExe = "C:\Program Files\R\R-4.5.2\bin\Rscript.exe"
Set-Location $ProjRoot
& $RExe scripts/05d_vietfin_multilevel.R
