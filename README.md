# Vietnam Competitiveness Atlas (2015–2024)

**Định vị Năng lực Cạnh tranh Ngành, Sản phẩm và Vùng kinh tế của Việt Nam** — dự án nghiên cứu định lượng tích hợp dữ liệu thương mại quốc tế (**Harvard Atlas**), dữ liệu điều tra doanh nghiệp toàn quốc (**VES 2018–2024**), dữ liệu tài chính doanh nghiệp niêm yết (**Vietfin**) và khung lý thuyết **Phát triển vùng & Địa phương** (Fulbright MPP 545).

---

## 1. Mục tiêu nghiên cứu

1. **Định vị Quốc tế – Châu Á – ASEAN (Macro / Product Space):** Đánh giá sự chuyển dịch cơ cấu xuất khẩu và năng lực cạnh tranh của Việt Nam (`RCA`, `PCI`, `COG`, `Distance`) giai đoạn 2015–2024 so với 12 nền kinh tế đối chiếu tại Đông Nam Á, Châu Á và Toàn cầu.
2. **Nền tảng Doanh nghiệp & Không gian Vùng (Meso / Firm & Regional):** Liên kết năng lực xuất khẩu sản phẩm (HS4/HS2) với năng suất lao động, quy mô, tỷ trọng FDI vs. doanh nghiệp nội địa (từ **VES**) và sức khỏe tài chính, đòn bẩy, khả năng đầu tư của doanh nghiệp niêm yết (từ **Vietfin**) tại **6 vùng kinh tế**, **4 vùng kinh tế trọng điểm (KEZ)** và **34 đơn vị hành chính mới (Nghị quyết 202/2025/QH15)**.
3. **Đa dạng hóa thông minh & Tư vấn chính sách (Econometrics & Policy):** Ước lượng các yếu tố thúc đẩy xác suất ngành chuyển từ `RCA < 1` sang `RCA >= 1` (`Density`, `PCI`, `FDI share`, `Location Quotient`) và mức độ lan tỏa năng suất từ khu vực FDI sang doanh nghiệp nội địa, từ đó đề xuất chính sách nâng cấp chuỗi giá trị toàn cầu (GVC) và chính sách phân biệt theo địa bàn (*Place-based Policy*).

---

## 2. Nguồn dữ liệu & Bảo mật

| Nguồn | Phạm vi & Quy mô | Đơn vị quan sát | Lưu trữ trên GitHub |
|---|---|---|---|
| **Harvard Growth Lab Atlas** (`02. Trade_project`) | 13 quốc gia (VNM, THA, MYS, IDN, PHL, SGP, CHN, KOR, JPN, IND, USA, DEU, MEX), HS92 4-digit, 2015–2024 (**161.531 dòng**) | `countryId × hs4 × year` | Chỉ cấu hình & dữ liệu tổng hợp công khai |
| **Vietnam Enterprise Survey - VES** (`HOC KY LUAN VAN`) | Doanh nghiệp toàn quốc 2018–2024 (loại năm 2020 do trùng MST 2015; ~5,47 triệu firm-years, ~1,55 triệu DN) | `mst × year` → tổng hợp ẩn danh lên `vsic2 × region × year` | **Tuyệt đối không đẩy dữ liệu vi mô** (`.dta`/`.rds` bị chặn bởi `.gitignore`); chỉ đẩy bảng tổng hợp ẩn danh |
| **Vietfin Platform** (`01. Vietfin_project`) | Doanh nghiệp niêm yết trên HOSE, HNX, UPCOM (`vietfin.duckdb` + Parquet BCTC) | `company_id × year` → tổng hợp theo `sector × industry` | Chỉ đẩy bảng tổng hợp theo ngành |

---

## 3. Khung lý thuyết tích hợp

- **Michael Porter (1990, 1998, 2008):** Năng lực cạnh tranh là năng suất; mô hình Kim cương và phân tầng 3 cấp (Yếu tố sẵn có – Năng lực địa phương – Năng lực doanh nghiệp).
- **Hausmann & Hidalgo (Product Space / Economic Complexity):** `RCA`, `PCI`, `Distance`, `COG` và đa dạng hóa phụ thuộc năng lực liên quan (*Relatedness*).
- **Global Value Chain (Gereffi et al.; World Bank WDR 2020; OECD):** Phân tách đóng góp FDI vs. nội địa và nâng cấp vị thế trong GVC.
- **Kinh tế học không gian & Chuyên môn hóa thông minh (WDR 2009; Boschma):** Chỉ số tập trung ngành theo vùng (*Location Quotient* - `LQ`), *Related Variety* và chính sách theo địa bàn (*Place-based Policy*).
- **Growth Diagnostics (Hausmann, Rodrik & Velasco):** Nhận diện nút thắt tăng trưởng về hạ tầng, thể chế, chi phí vốn và kỹ năng lao động.

---

## 4. Cấu trúc thư mục

```text
vn_competitiveness_atlas/
├── README.md
├── PROJECT_PROPOSAL.md                 # Đề án chi tiết: câu hỏi, estimand, chiến lược nhận diện
├── .gitignore                          # Chặn dữ liệu thô (.dta, .rds, .duckdb, .parquet), .env, .venv
├── config/
│   ├── countries.yaml                  # 13 quốc gia đối chiếu (Target, ASEAN, Asia, Global)
│   └── crosswalk_hs2_vsic2.csv         # Bảng đối chiếu mã ngành HS2 <-> VSIC-2 <-> ICB
├── scripts/
│   ├── 01_fetch_atlas_intl.py          # Tải dữ liệu Harvard Atlas đa quốc gia (2015–2024)
│   ├── 02_extract_ves_agg.R            # Tổng hợp ẩn danh VES theo VSIC-2 x Vùng x Năm
│   ├── 03_extract_vietfin.py           # Trích xuất & tổng hợp doanh nghiệp niêm yết từ Vietfin
│   ├── 04_merge_and_metrics.py         # Tính chỉ số quốc tế, LQ vùng và ghép panel HS4 x VES
│   ├── 05_econometrics.R               # Ước lượng fixest (Diversification & FDI Spillover)
│   ├── 06_build_web_data.py            # Đóng gói JSON nhẹ cho website tương tác
│   └── run_all.ps1                     # Chạy toàn bộ pipeline trên Windows PowerShell
├── data/
│   ├── raw_public/                     # Dữ liệu công khai tải từ API (không commit file parquet lớn)
│   └── processed/                      # Bảng tổng hợp sạch & kết quả kinh tế lượng (.csv)
└── web/                                # Website tương tác tĩnh (HTML/CSS/JS + ECharts)
    ├── index.html
    ├── style.css
    ├── app.js
    └── data/atlas_bundle.json
```

---

## 5. Hướng dẫn cài đặt và chạy Pipeline

### Yêu cầu môi trường (Windows)
- **Python 3.11+** (dùng môi trường `.venv` của `01. Vietfin_project\vietfin` có sẵn `duckdb`, `polars`, `pandas`, `pyarrow`, `pyyaml`, `requests`).
- **R 4.5.2** (`C:\Program Files\R\R-4.5.2\bin\Rscript.exe`) với các gói `data.table`, `haven`, `fixest`.
- **Git & GitHub CLI (`gh`)** để đồng bộ mã nguồn và dữ liệu tổng hợp sạch.

### Chạy toàn bộ pipeline (PowerShell)
```powershell
cd "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\02. Trade_project\vn_competitiveness_atlas"
.\scripts\run_all.ps1
```

### Xem Website tương tác cục bộ
Mở bằng live server (ví dụ Python HTTP server) để trình duyệt đọc được `web/data/atlas_bundle.json`:
```powershell
& "D:\01. HOC HANH\04. Cac du an hop tac NC\21. thay Nam_phan tich bctc\01. Vietfin_project\vietfin\.venv\Scripts\python.exe" -m http.server 8080 --directory web
```
Sau đó truy cập `http://localhost:8080`. Có thể bật **GitHub Pages** trực tiếp từ thư mục `/web` trên nhánh `master`/`main`.

---

## 6. Ghi chú phương pháp & Hạn chế hiện tại
- **Crosswalk ngành:** Bảng `crosswalk_hs2_vsic2.csv` hiện ánh xạ ở cấp 2 chữ số (`HS2 ↔ VSIC-2`) để bảo đảm độ phủ ban đầu; giai đoạn tiếp theo sẽ nâng cấp lên bảng đối chiếu có trọng số cấp 4 chữ số (`HS4 ↔ ISIC Rev.4 ↔ VSIC-4`).
- **Nhận diện kinh tế lượng:** Các hồi quy trong `05_econometrics.R` đo lường quan hệ liên kết có điều kiện (*conditional association*) với Fixed Effects hai chiều; chưa phải ước lượng nhân quả thuần túy (cần biến công cụ *shift-share* hoặc thiết kế *event study* ở bước mở rộng).
- **Tài liệu chi tiết:** Xem thêm tại [PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md).
