# Vietnam Competitiveness Atlas (2015–2024)

Dự án tích hợp dữ liệu thương mại quốc tế (**Harvard Atlas**), dữ liệu doanh nghiệp toàn quốc (**VES 2018–2024**), dữ liệu tài chính doanh nghiệp niêm yết (**Vietfin**) và khung lý thuyết **Phát triển vùng** (Porter, Hausmann–Hidalgo, GVC, Smart Specialization).

## Cấu trúc
- `PROJECT_PROPOSAL.md`: Đề án nghiên cứu đầy đủ (câu hỏi, estimand, chiến lược nhận diện, crosswalk, rủi ro).
- `config/`: Danh sách quốc gia so sánh và bảng đối chiếu mã ngành `HS4 ↔ VSIC ↔ ICB`.
- `scripts/`: Pipeline Python & R đánh số theo bước (`01_` → `06_`).
- `web/`: Website tương tác tĩnh (tương thích GitHub Pages).

## Chạy nhanh
```powershell
python scripts/01_fetch_atlas_intl.py
```
Chi tiết xem `PROJECT_PROPOSAL.md`.
