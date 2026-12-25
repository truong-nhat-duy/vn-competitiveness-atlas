# Bản đồ Năng lực Cạnh tranh Việt Nam (2015–2024)

**Độ phức tạp xuất khẩu theo ngành, nền tảng doanh nghiệp và nâng cấp cụm vùng kinh tế tại Việt Nam**

[![Deploy static web to GitHub Pages](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml/badge.svg)](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml)

**Ngôn ngữ:** [English](README.md) | **Tiếng Việt**

| Cổng thông tin & Tài liệu | Liên kết |
|---|---|
| **Dashboard** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/ |
| **Full Paper (Bài báo)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html |
| **Full Thesis (HTML, VI/EN)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/thesis.html |
| **Full Thesis (PDF Luận văn)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/thesis.pdf |
| **Policy Brief (VI/EN)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/policy_brief.html |
| **Tác giả** | Trương Nhật Duy — Trường Chính sách công và Quản lý Fulbright (FSPPM) & Đại học Kinh tế TP. Hồ Chí Minh (UEH) |
| **Giảng viên hướng dẫn** | TS. Huỳnh Nhật Nam |
| **Trạng thái** | Luận văn Thạc sĩ & Cổng nghiên cứu hoàn thiện (2015–2024). Các trang web đều tích hợp nút chuyển đổi **VI / EN**. Các ước lượng phản ánh *liên hệ có điều kiện*, không phải tác động nhân quả. |

---

## 1. Câu hỏi nghiên cứu

Kim ngạch xuất khẩu hàng hóa của Việt Nam tăng 2,46 lần từ **180,64 tỷ USD** (2015) lên **445,17 tỷ USD** (2024), nhưng số mặt hàng đạt Lợi thế so sánh bộc lộ (`RCA ≥ 1`) giảm nhẹ từ 258 xuống 239 trên tổng số 1.161 dòng sản phẩm HS4 xuất khẩu. Phần lớn quy mô xuất khẩu vẫn tập trung ở khâu gia công lắp ráp của khu vực FDI với liên kết nội địa mỏng. Dự án tích hợp dữ liệu thương mại quốc tế, điều tra doanh nghiệp vi mô, báo cáo tài chính doanh nghiệp niêm yết và dữ liệu không gian để trả lời:

1. Năng lực cạnh tranh xuất khẩu và độ phức tạp kinh tế của Việt Nam giai đoạn 2015–2024 biến đổi như thế nào so với 13 nền kinh tế đối chiếu thuộc ASEAN, Châu Á và toàn cầu?
2. Mật độ năng lực liên quan (`density`), độ phức tạp sản phẩm (`PCI`), tỷ trọng FDI và mức độ kết tụ vùng (`LQ`) có liên hệ như thế nào với xác suất một sản phẩm chưa có lợi thế đạt `RCA ≥ 1` sau 3 năm, và với năng suất lao động vùng?
3. Năng lực tài chính của doanh nghiệp niêm yết trong nước có đóng vai trò là kênh nâng cấp trực tiếp cho sản phẩm xuất khẩu mới hay không?
4. Những ngành/sản phẩm ưu tiên (`COG > 0`) và chính sách vùng phân hóa nào phù hợp với 34 đơn vị hành chính cấp tỉnh sau sáp nhập theo Nghị quyết `202/2025/QH15`?

---

## 2. Kết quả thực nghiệm nổi bật

### Đa dạng hóa cấp sản phẩm (Mô hình 1, `N = 3.203`, 40 cụm HS2)
Hồi quy hiệu ứng cố định hai chiều (`HS2` + `năm`) cho thấy ba biến dự báo dương bền vững qua cả 5 đặc tả kiểm định độ bền (OLS chuẩn, cluster hai chiều, FE Logit, loại giai đoạn COVID, và ngưỡng `RCA ≥ 0,3`):

| Biến giải thích | Hệ số | SE | *p*-value | Diễn giải kinh tế |
|---|---:|---:|---:|---|
| `density` (Mật độ liên quan) | +1,2849 | 0,2977 | 0,0001 | Tăng 0,10 đơn vị `density` gắn với mức tăng +12,85 điểm phần trăm xác suất chuyển đổi sau 3 năm (so với tỷ lệ nền 5,11%). Giảm xuống **0,43–0,68** khi kiểm soát phi tuyến `RCA` và `RCA²`. |
| `normalizedPci` (Độ phức tạp) | +0,0397 | 0,0095 | 0,0002 | Dương và có ý nghĩa ở mức 1% qua mọi đặc tả (+0,0238 đến +0,0296 khi kiểm soát `RCA`). |
| `max_lq_region` (Kết tụ vùng) | +0,0474 | 0,0159 | 0,0049 | Bổ trợ tích cực cho tích lũy năng lực; mất ý nghĩa trên mẫu hẹp khớp Vietfin. |
| `fdi_share` (Tỷ trọng DN FDI) | −0,4478 | 0,4146 | 0,2867 | Không có ý nghĩa thống kê ở cấp mã hàng HS4. |
| `ln_prod` (Năng suất lao động) | +0,0024 | 0,0074 | 0,7454 | Không có ý nghĩa thống kê ở cấp mã hàng HS4. |

### Lan tỏa năng suất cấp vùng (Mô hình 2, `N = 4.054`, 502 cụm Vùng × Ngành)
Trên bảng dữ liệu VES đồng bộ 9 năm (`VSIC-2 × 6 vùng × năm`, 2015–2024 loại 2020), cả ba biến cấu trúc đều có liên hệ dương mạnh với log doanh thu trên lao động (`Adj. R² = 0,5955`, `Within R² = 0,0688`):

| Biến giải thích | Hệ số | SE | *p*-value | Ghi chú |
|---|---:|---:|---:|---|
| `fdi_firm_share` | +2,4183 | 0,7509 | 0,0014 | Tăng 1 điểm phần trăm tỷ trọng FDI gắn với năng suất lao động vùng cao hơn ~2,42%. |
| `ln_lq` (Kết tụ vùng) | +0,6647 | 0,2202 | 0,0027 | Cao hơn mức co giãn chuẩn trong meta-analysis (0,02–0,06), phản ánh phần nào hiệu ứng vốn và cơ cấu ngành. |
| `soe_firm_share` | +2,6369 | 1,1553 | 0,0229 | Phản ánh sự hiện diện của DNNN thâm dụng vốn ở hạ tầng, năng lượng và khai khoáng. |

### Năng lực tài chính doanh nghiệp niêm yết (Mô hình 3, `N = 1.488`, 32 cụm HS2)
Ghép nối 1.970 doanh nghiệp niêm yết qua mã số thuế (tỷ lệ khớp `97,83%` trong nhóm MST 10 số hợp lệ) và tổng hợp ẩn danh (`k ≥ 3` doanh nghiệp/ô) cho thấy **chưa có bằng chứng thống kê** về kênh tài chính trực tiếp thúc đẩy nâng cấp sản phẩm: ROA trung vị (`+0,4388`, `p = 0,526`), biên lợi nhuận gộp (`−0,0537`, `p = 0,937`) và nợ trên vốn chủ sở hữu (`+0,0069`, `p = 0,747`) không đạt ý nghĩa ở kiểm định Wald đồng thời (`F(3, 1446) = 0,180`, `p = 0,910`). Do sức mạnh thống kê thấp (MDE của ROA = `1,92`), kết quả này phản ánh thiếu bằng chứng phát hiện được ở nhóm niêm yết lớn chứ không bác bỏ ràng buộc tín dụng ở SMEs.

### Phân cụm không giám sát & Dự báo Machine Learning
- **Phân cụm không giám sát (`N = 1.160` sản phẩm HS4, 2024):** Factor Analysis → DBSCAN (loại 39 điểm ngoại lai, 3,4%) → BIRCH (128 tiểu cụm) → GMM (`k = 3` tối ưu theo BIC = `8.074,57`, Silhouette = `0,3021`; Nhóm A: 319 thế mạnh cốt lõi; Nhóm C: 464 mục tiêu phức tạp cao với `PCI = +0,67`, `COG = +0,27`; Nhóm B: 377 sản phẩm ngoại vi). SHAP xác định `COG` (`0,1633`) là biến phân tách cụm quan trọng nhất.
- **Dự báo & Kiểm định ngoài mẫu:** Gradient Boosting đạt `0,8383` ROC-AUC (`0,2719` PR-AUC) với Stratified 5-fold CV, giảm xuống `0,8175` với `GroupKFold` theo HS4 và `0,8155` với Temporal expanding CV. Hồi quy Logistic đơn biến chỉ dùng `exportRca` đạt `0,8145` (GroupKFold) và `0,8329` (Temporal), cho thấy lực dự báo chủ yếu đến từ quán tính cận ngưỡng (tỷ lệ chuyển đổi `28,29%` ở nhóm `RCA ∈ [0,7; 1,0)` so với `3,43%` ở nhóm `RCA < 0,7`). Khi lọc danh sách ML theo `COG > 0`, các ứng viên công nghiệp hàng đầu gồm: đồng hồ đếm vòng quay (`HS 9029`, `96,57%`), công tơ đo (`HS 9028`, `91,27%`), thiết bị đóng cắt điện (`HS 8536`, `82,94%`, xuất khẩu 1,92 tỷ USD) và đèn tín hiệu xe cơ giới (`HS 8512`, `80,74%`).

---

## 3. Kiến trúc dữ liệu & Bảo mật

| Nguồn dữ liệu | Đơn vị quan sát | Quy mô | Giai đoạn | Công khai trong Repo |
|---|---|---:|---|---|
| **Harvard Growth Lab Atlas** | Quốc gia × HS4 × Năm | 161.531 dòng (13 nền kinh tế) | 2015–2024 | Có (tổng hợp) |
| **Điều tra Doanh nghiệp Việt Nam (VES)** | Doanh nghiệp × Năm (vi mô) | 5.481.198 quan sát (1.076.926 DN) | 2015–2024 (loại 2020) | Không (loại trừ dữ liệu thô) |
| **Tổng hợp VES theo Vùng × Ngành** | VSIC-2 × 6 Vùng × Năm | 4.059 dòng | 2015–2024 (loại 2020) | Có (ẩn danh `k ≥ 3`) |
| **Doanh nghiệp niêm yết Vietfin** | DN niêm yết → VSIC-2 × Năm | 1.970 DN → 396 ô (`k ≥ 3`) | 2015–2024 | Có (ẩn danh) |
| **World Bank WDI / WGI** | Quốc gia × Năm × Chỉ số | 777 dòng | 2015–2024 | Có |

---

## 4. Tái lập Pipeline & Cấu trúc thư mục

Yêu cầu **Python 3.12+**, **R 4.5+** (`fixest`, `dplyr`, `haven`) và **XeLaTeX + Biber** (tùy chọn để biên dịch LaTeX).

```powershell
# 1. Thiết lập môi trường Python
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Chạy pipeline chính (lấy dữ liệu -> làm sạch -> ghép nối -> mô hình -> web bundle)
.\scripts\run_all.ps1

# 3. Chạy kiểm định mở rộng ngoài mẫu & độ bền
.\scripts\run_extension.ps1

# 4. Chạy cổng web cục bộ
python -m http.server 8080 --directory web
```

---

## 5. Tác giả & Giấy phép

- **Tác giả:** Trương Nhật Duy (Trường Chính sách công và Quản lý Fulbright & Đại học Kinh tế TP. Hồ Chí Minh).
- **Giấy phép:** Mã nguồn và các bảng tổng hợp ẩn danh được chia sẻ phục vụ nghiên cứu khoa học và phân tích chính sách; dữ liệu vi mô gốc tuân thủ quy định bảo mật của Tổng cục Thống kê (GSO) và Vietfin.
