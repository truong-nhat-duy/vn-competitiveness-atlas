# ĐỀ ÁN NGHIÊN CỨU: NĂNG LỰC CẠNH TRANH NGÀNH, SẢN PHẨM VÀ VÙNG KINH TẾ CỦA VIỆT NAM (2015–2024)
**Kết hợp dữ liệu thương mại quốc tế (Harvard Atlas), doanh nghiệp toàn quốc (VES), doanh nghiệp niêm yết (Vietfin) và khung lý thuyết Phát triển vùng (Fulbright)**

> **Trạng thái hiện tại:** Bản phác thảo thiết kế nghiên cứu & kiến trúc kỹ thuật (chưa chạy pipeline tích hợp; các số liệu từ `02. Trade_project` và `HOC KY LUAN VAN` trích từ kết quả đã lưu sẵn, phần tích hợp mới ghi `[Cần chạy để có số liệu]`).

---

## 1. Bối cảnh và Câu hỏi nghiên cứu

Việt Nam đối mặt bài toán chuyển dịch từ tăng trưởng dựa vào thâm dụng lao động, gia công lắp ráp và thu hút FDI sang nâng cấp năng lực nội địa và vị thế trong chuỗi giá trị toàn cầu (GVC). Dữ liệu đơn lẻ không trả lời đủ:
- **Harvard Atlas (`02. Trade_project`)** chỉ cho thấy *kết quả xuất khẩu* ở cấp quốc gia (HS4), không thấy nội lực doanh nghiệp nội địa so với FDI, sức khỏe tài chính, hay phân bố không gian cấp tỉnh/vùng.
- **VES (`HOC KY LUAN VAN`)** cho thấy *năng suất, tiền lương, vốn, sở hữu, địa bàn* của ~1,55 triệu doanh nghiệp (VSIC-5, 63 tỉnh / 34 đơn vị hành chính mới), nhưng thiếu chuẩn so sánh năng lực cạnh tranh sản phẩm với Quốc tế, Châu Á và ASEAN.
- **Vietfin (`01. Vietfin_project`)** cho thấy *cấu trúc tài chính, đòn bẩy, dòng tiền, ROE/ROA* của doanh nghiệp niêm yết (HOSE, HNX, UPCOM), đại diện cho khu vực doanh nghiệp nội địa quy mô lớn, nhưng thiếu liên kết với vị thế xuất khẩu và chuỗi giá trị.

### Câu hỏi nghiên cứu cốt lõi
1. **Định vị quốc tế (Macro / Product Space):** Trong giai đoạn 2015–2024, các ngành và sản phẩm thế mạnh (`RCA >= 1`) và tiềm năng (`COG` cao, `RCA < 1`) của Việt Nam có vị thế như thế nào khi so sánh với **Thế giới**, **Châu Á** (Trung Quốc, Hàn Quốc, Nhật Bản, Ấn Độ) và **ASEAN** (Thái Lan, Malaysia, Indonesia, Philippines, Singapore)?
2. **Nền tảng vi mô & không gian (Meso / Regional & Firm):** Năng lực cạnh tranh sản phẩm xuất khẩu (HS4) tương ứng với năng suất lao động, TFP, tỷ trọng nội địa vs. FDI (từ **VES**) và sức khỏe tài chính/khả năng đầu tư (từ **Vietfin**) tại **6 vùng kinh tế**, **4 vùng kinh tế trọng điểm (KEZ)** và **34 đơn vị hành chính (Nghị quyết 202/2025/QH15)** như thế nào?
3. **Đa dạng hóa thông minh & Nâng cấp GVC (Policy):** Dựa trên khoảng cách năng lực (`Distance`), độ phức tạp (`PCI`/`COG`), mức độ kết tụ không gian (Location Quotient - `LQ`, Related Variety) và nút thắt thể chế/hạ tầng, Việt Nam nên ưu tiên cụm ngành và địa bàn nào để nâng cấp chuỗi giá trị?

---

## 2. Khung lý thuyết Phát triển vùng (từ `18. Phát trien vung` - Fulbright MPP 545)

Dự án tích hợp 5 trụ cột lý thuyết từ giáo trình TS. Vũ Thành Tự Anh:

1. **Microeconomics of Competitiveness & Mô hình Kim cương (Michael Porter, 1990, 1998, 2008):**
   - Năng lực cạnh tranh (NLCT) thực chất là **năng suất** (giá trị gia tăng trên một đơn vị lao động/vốn).
   - Phân tầng 3 cấp: (i) Yếu tố sẵn có của địa phương; (ii) NLCT cấp độ địa phương (hạ tầng, thể chế, chính sách tài khóa/tín dụng); (iii) NLCT cấp độ doanh nghiệp (môi trường kinh doanh, cụm ngành, chiến lược DN).
2. **Economic Complexity & Product Space (Hausmann & Hidalgo):**
   - Đo lường năng lực tiềm ẩn qua `RCA` (Revealed Comparative Advantage), `ECI` (Economic Complexity Index), `PCI` (Product Complexity Index), `Distance` (khoảng cách năng lực), `COG` (Complexity Outlook Gain).
3. **Global Value Chain (GVC) & Nâng cấp chuỗi giá trị (Gereffi et al.; World Bank WDR 2020; OECD FDI Qualities):**
   - Phân tách đóng góp xuất khẩu của khối **FDI** vs. **Doanh nghiệp nội địa** (từ VES & Vietfin) để nhận diện "bẫy gia công" và mức độ lan tỏa công nghệ.
4. **Kinh tế học không gian, Kết tụ kinh tế & Chuyên môn hóa thông minh (World Bank WDR 2009; Boschma / Related Variety; Place-based Policy):**
   - Đo mức độ tập trung không gian (`LQ` - Location Quotient), độ đa dạng liên quan (`Related Variety`), và dịch chuyển cơ cấu (`Shift-Share Analysis`) theo 6 vùng, 4 KEZ, và 34 tỉnh/thành mới.
5. **Growth Diagnostics (Hausmann, Rodrik & Velasco) & Regional Resilience:**
   - Nhận diện nút thắt tăng trưởng (chi phí vốn, hạ tầng, lao động kỹ năng, rào cản thuế quan MFN) và khả năng chống chịu của cụm ngành trước cú sốc toàn cầu.

---

## 3. Kiến trúc dữ liệu hợp nhất (Data Architecture)

| Nguồn | Phạm vi hiện có | Đơn vị quan sát | Khóa liên kết (Crosswalk) | Biến chính rút trích |
|---|---|---|---|---|
| **1. Harvard Atlas** (`02. Trade_project`) | HS92 4-digit, 2015–2024, hiện có VN (704) + World + WITS MFN 2023 | `country_id × hs4 × year` | `HS4` → `ISIC Rev.3/4` → `VSIC-4/5` (bảng đối chiếu UNSD/GSO) | `exportValue`, `exportRca`, `globalMarketShare`, `distance`, `cog`, `normalizedPci`, `eci`, `world_cagr`, `mfn_tariff` |
| **2. VES** (`HOC KY LUAN VAN`) | 2018–2024 (loại 2020 do lỗi trùng MST 2015), ~5,47 triệu firm-years | `mst × year` (tổng hợp lên `vsic4 × region/p34 × year`) | `VSIC-5` → `VSIC-4` → `HS4`; `matinh` → `REGION6` / `KEZ` / `P34` | Số DN, lao động, doanh thu thực, VA/lao động (năng suất), lương/người, tài sản cố định/lao động, tỷ trọng FDI/SOE/Tư nhân, tỷ lệ lỗ |
| **3. Vietfin** (`01. Vietfin_project`) | DN niêm yết HOSE, HNX, UPCOM (`vietfin.duckdb` + Parquet) | `company_id × year/quarter` | `industry` (ICB) → `VSIC-2/4` → `HS4` | Doanh thu, biên lợi nhuận gộp/ròng, ROA, ROE, đòn bẩy tài chính (`Debt/Equity`), CapEx, dòng tiền hoạt động (OCF) |

### Quy tắc liên kết & Khử nhiễu
- **Crosswalk nhiều-nhiều (`HS4 ↔ VSIC`):** Sử dụng bảng đối chiếu chuẩn quốc tế (UN Comtrade HS92 → ISIC Rev.3 → ISIC Rev.4 → VSIC 2018) với trọng số phân bổ hoặc tổng hợp ở cấp **VSIC 2–4 chữ số / HS 2–4 chữ số** (tránh `m:m` merge mù; ghi rõ tỷ lệ unmatched).
- **Bảo mật dữ liệu:** Dữ liệu thô VES không đẩy lên GitHub; chỉ đẩy **dữ liệu tổng hợp cấp ngành × vùng × năm** (đã ẩn danh hoàn toàn, tuân thủ quy tắc bảo mật vi mô) và dữ liệu công khai từ Harvard Atlas / Vietfin tổng hợp ngành.

---

## 4. Phương pháp & Chiến lược nhận diện (Empirical Strategy)

### Giai đoạn 1: Định vị Quốc tế – Châu Á – Đông Nam Á (Benchmarking)
- Mở rộng truy vấn Harvard Atlas GraphQL cho nhóm so sánh:
  - **ASEAN:** VNM (704), THA (764), MYS (458), IDN (360), PHL (608), SGP (702).
  - **Châu Á:** CHN (156), KOR (410), JPN (392), IND (356), TWN (158).
  - **Thế giới:** USA, DEU, MEX (mẫu chuẩn sản xuất).
- Tính `ECI`, quỹ đạo chuyển dịch 4 nhóm (A: Lợi thế mạnh, B: Lợi thế vừa, C: Phức tạp chưa có lợi thế, D: Không xuất khẩu) giai đoạn 2015–2024.
- **Lưu ý dữ liệu hiện tại (`02. Trade_project`):** Tỷ trọng nhóm A của VN giảm từ 56,1% (2018) xuống 29,69% (2024) trong khi nhóm B tăng từ 33,15% lên 58,67% — cần kiểm định lại định nghĩa cụm GMM qua các năm và so sánh với rổ đối thủ ASEAN.

### Giai đoạn 2: Kết tụ vùng & Năng suất nội địa (Regional & Firm Foundations)
- **Location Quotient (`LQ_{r,i,t}`)** & **Shift-Share Analysis** trên dữ liệu VES theo 6 vùng / 4 KEZ / 34 tỉnh mới.
- **TFP / Năng suất lao động** theo ngành `VSIC-4` × loại hình (`FDI` vs `Nội địa`) × `Vùng`.
- **Sức khỏe tài chính nội địa (`Vietfin`):** Đối chiếu biên lợi nhuận, đòn bẩy, đầu tư tài sản cố định của DN niêm yết trong các ngành thuộc Nhóm A, B, C.

### Giai đoạn 3: Mô hình Kinh tế lượng giải thích Năng lực cạnh tranh & Đa dạng hóa
- **Estimand 1 (Product Space Diversification):** Xác suất một ngành `p` đạt lợi thế so sánh (`RCA >= 1` vào năm `t+k`) phụ thuộc vào mật độ năng lực liên quan (`Density = 1 - Distance`), mức độ kết tụ vùng (`LQ` của ngành liên quan), tỷ trọng FDI, và năng suất nội địa:
  $$\Pr(\text{RCA}_{p, t+k} \ge 1) = f(\text{Density}_{p,t}, \text{LQ}^{\text{related}}_{p,r,t}, \text{Prod}^{\text{dom}}_{p,t}, \text{FDI\_share}_{p,t}, \text{Tariff}_{p,t}, \alpha_p, \gamma_t)$$
- **Estimand 2 (Spillover & Upgrading):** Tác động của mật độ cụm ngành FDI tại địa phương lên năng suất lao động và biên lợi nhuận của doanh nghiệp nội địa (VES + Vietfin), kiểm soát Fixed Effects (`firm` + `region × year`, cluster theo `province × industry`).
- **Hạn chế nhận diện:** Phân tích Giai đoạn 1–2 mang tính mô tả cấu trúc (descriptive/structural); Giai đoạn 3 ước lượng quan hệ liên kết có điều kiện (conditional association), cần instrumental variables (ví dụ: shift-share nhu cầu thế giới) hoặc event study nếu muốn tuyên bố nhân quả.

---

## 5. Tài liệu tham khảo nền tảng (từ thư mục Fulbright & kinh tế lượng)

- **Porter, M. E. (1990, 1998, 2008).** *The Competitive Advantage of Nations*; *On Competition* (Chapters 2, 6, 7). `[Có trong 18. Phát trien vung/Bài 02-04]`
- **Vũ Thành Tự Anh.** *Khung phân tích năng lực cạnh tranh địa phương* (FSPPM). `[Có trong 18. Phát trien vung/Bài 04]`
- **Hausmann, R., Rodrik, D., & Velasco, A. (2005/2008).** *Growth Diagnostics* & *Getting the Diagnosis Right*. `[Có trong 18. Phát trien vung/Bài 08]`
- **Gereffi, G., Humphrey, J., & Sturgeon, T. (2005).** *The Governance of Global Value Chains*. `[Có trong 18. Phát trien vung/Bài 06]`
- **World Bank (2009, 2020, 2024).** *WDR 2009: Reshaping Economic Geography*; *WDR 2020: Trading for Development in the Age of Global Value Chains*; *Viet Nam 2045: Trading up in a changing world*. `[Có trong 18. Phát trien vung/Bài 01, 06, 10]`
- **Hausmann, R., Hidalgo, C. A., et al. (2011/2014).** *The Atlas of Economic Complexity*. `[Cần kiểm chứng trích dẫn chi tiết từ web khi mạng sẵn sàng]`
- **Boschma, R. & Frenken, K. (2011).** *Technological relatedness and regional branching* (Smart Specialization / Related Variety). `[Cần kiểm chứng DOI/năm xuất bản qua Crossref/Exa]`

---

## 6. Thiết kế Hệ thống, Website Tương tác & GitHub

### Cấu trúc thư mục dự án mới (tại `02. Trade_project\vn_competitiveness_atlas\`)
```text
vn_competitiveness_atlas/
├── README.md
├── PROJECT_PROPOSAL.md
├── .gitignore                 # Chặn dữ liệu thô VES (.dta/.rds), .env, .venv
├── config/
│   ├── countries.yaml         # VN, ASEAN-6, Asia-5, Benchmark-3
│   └── crosswalk_hs4_vsic.csv # Bảng đối chiếu HS4 <-> VSIC <-> ICB
├── scripts/
│   ├── 01_fetch_atlas_intl.py # Tải Harvard Atlas đa quốc gia (2015–2024)
│   ├── 02_extract_ves_agg.R   # Tổng hợp VES theo VSIC-4 x Vùng/P34 x Năm (ẩn danh)
│   ├── 03_extract_vietfin.py  # Truy xuất DuckDB Vietfin theo ngành ICB x Năm
│   ├── 04_merge_and_metrics.py# Tính ECI, LQ, Shift-Share, Related Variety, Panel
│   ├── 05_econometrics.R      # Ước lượng Diversification & Spillover (fixest)
│   └── 06_build_web_data.py   # Xuất JSON tối ưu (<5MB) cho website
├── data/
│   ├── raw_public/            # Cache Harvard Atlas & WITS
│   └── processed/             # Dữ liệu tổng hợp sạch (có kiểm tra assert/isid)
└── web/                       # Website tương tác (HTML/CSS/JS tĩnh, deploy GitHub Pages)
    ├── index.html             # 4 Tab: (1) Định vị Quốc tế/ASEAN, (2) Không gian Sản phẩm & Cơ hội, (3) Bản đồ Vùng & Doanh nghiệp (VES+Vietfin), (4) Tư vấn Chính sách
    ├── app.js                 # ECharts / Chart.js / D3 + KaTeX
    ├── style.css
    └── data/atlas_bundle.json
```

### Kế hoạch triển khai & Đẩy lên GitHub
1. **Bước 1:** Khởi tạo cấu trúc + chạy `01_fetch_atlas_intl.py`, `02_extract_ves_agg.R`, `03_extract_vietfin.py`.
2. **Bước 2:** Kiểm tra crosswalk `HS4 ↔ VSIC ↔ ICB` (báo cáo tỷ lệ khớp, xử lý `unmatched`).
3. **Bước 3:** Chạy ước lượng kinh tế lượng (`05_econometrics.R`) + xuất `atlas_bundle.json`.
4. **Bước 4:** Xây dựng website tương tác tại `web/` (học theo chuẩn `vat-thesis-site`, chạy tĩnh trên GitHub Pages).
5. **Bước 5:** Tạo repository mới trên GitHub (ví dụ `vn-competitiveness-atlas`), kiểm tra `.gitignore` không lọt dữ liệu thô VES, và `git push`.
