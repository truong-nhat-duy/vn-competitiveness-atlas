# Biên dịch bài nghiên cứu và đề cương LaTeX bằng XeLaTeX
$ErrorActionPreference = "Stop"
$ScriptDir = $PSScriptRoot
$AtlasDir = Split-Path -Parent $ScriptDir
$LatexDir = Join-Path (Split-Path -Parent $AtlasDir) "Latex"

Set-Location $LatexDir

Write-Host "=== Biên dịch luan_an_toan_dien_2015_2024.tex ===" -ForegroundColor Cyan
& xelatex -interaction=nonstopmode luan_an_toan_dien_2015_2024.tex | Out-Null
& biber luan_an_toan_dien_2015_2024
& xelatex -interaction=nonstopmode luan_an_toan_dien_2015_2024.tex | Out-Null
& xelatex -interaction=nonstopmode luan_an_toan_dien_2015_2024.tex | Out-Null

if (Test-Path "luan_an_toan_dien_2015_2024.pdf") {
    Write-Host "Biên dịch thành công: luan_an_toan_dien_2015_2024.pdf" -ForegroundColor Green
} else {
    Write-Host "Biên dịch thất bại!" -ForegroundColor Red
}

Write-Host "=== Biên dịch de_cuong_nghien_cuu.tex ===" -ForegroundColor Cyan
& xelatex -interaction=nonstopmode de_cuong_nghien_cuu.tex | Out-Null
& biber de_cuong_nghien_cuu
& xelatex -interaction=nonstopmode de_cuong_nghien_cuu.tex | Out-Null
& xelatex -interaction=nonstopmode de_cuong_nghien_cuu.tex | Out-Null

if (Test-Path "de_cuong_nghien_cuu.pdf") {
    Write-Host "Biên dịch thành công: de_cuong_nghien_cuu.pdf" -ForegroundColor Green
} else {
    Write-Host "Biên dịch thất bại!" -ForegroundColor Red
}
