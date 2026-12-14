$py = "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\.venv\Scripts\python.exe"
$rs = "C:\Program Files\R\R-4.5.2\bin\Rscript.exe"
& $py ".\scripts\03a_export_dim_company.py"
if ($LASTEXITCODE -ne 0) { throw "03a that bai" }
& $rs ".\scripts\03b_vietfin_vsic_crosswalk.R"
