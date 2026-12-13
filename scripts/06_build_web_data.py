"""06_build_web_data.py: Đóng gói dữ liệu sạch đã tổng hợp thành JSON nhẹ cho website tĩnh (web/data/atlas_bundle.json)."""
import json
import math
import os
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
RAW_PUB = os.path.join(BASE, "data", "raw_public")
OUT_JSON = os.path.join(BASE, "web", "data", "atlas_bundle.json")
os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)


# Bảng tên ngành VSIC-2 chuẩn (QĐ 27/2018/QĐ-TTg) để hiển thị trên dashboard
VSIC2_NAMES = {
    "01": ("01 - Nông nghiệp & DV liên quan", "01 - Crop & animal production"),
    "02": ("02 - Lâm nghiệp & khai thác gỗ", "02 - Forestry & logging"),
    "03": ("03 - Khai thác & nuôi trồng thủy sản", "03 - Fishing & aquaculture"),
    "05": ("05 - Khai thác than cứng & than non", "05 - Mining of coal & lignite"),
    "06": ("06 - Khai thác dầu thô & khí tự nhiên", "06 - Extraction of crude petroleum & gas"),
    "07": ("07 - Khai thác quặng kim loại", "07 - Mining of metal ores"),
    "08": ("08 - Khai thác khoáng sản khác", "08 - Other mining & quarrying"),
    "09": ("09 - Hoạt động dịch vụ hỗ trợ khai khoáng", "09 - Mining support services"),
    "10": ("10 - Chế biến thực phẩm", "10 - Manufacture of food products"),
    "11": ("11 - Sản xuất đồ uống", "11 - Manufacture of beverages"),
    "12": ("12 - Sản xuất sản phẩm thuốc lá", "12 - Manufacture of tobacco products"),
    "13": ("13 - Dệt", "13 - Manufacture of textiles"),
    "14": ("14 - Sản xuất trang phục", "14 - Manufacture of wearing apparel"),
    "15": ("15 - Sản xuất da & sản phẩm liên quan", "15 - Leather & related products"),
    "16": ("16 - Chế biến gỗ & sản phẩm từ gỗ", "16 - Wood & cork products"),
    "17": ("17 - Sản xuất giấy & sản phẩm từ giấy", "17 - Paper & paper products"),
    "18": ("18 - In, sao chép bản ghi", "18 - Printing & reproduction"),
    "19": ("19 - Than cốc & dầu mỏ tinh chế", "19 - Coke & refined petroleum"),
    "20": ("20 - Sản xuất hóa chất & sản phẩm hóa chất", "20 - Chemicals & chemical products"),
    "21": ("21 - Sản xuất thuốc, hóa dược & dược liệu", "21 - Pharmaceuticals"),
    "22": ("22 - Sản xuất sản phẩm từ cao su & plastic", "22 - Rubber & plastics products"),
    "23": ("23 - Sản xuất sản phẩm từ khoáng phi kim loại", "23 - Non-metallic mineral products"),
    "24": ("24 - Sản xuất kim loại", "24 - Manufacture of basic metals"),
    "25": ("25 - Sản xuất sản phẩm từ kim loại đúc sẵn", "25 - Fabricated metal products"),
    "26": ("26 - Sản phẩm điện tử, máy vi tính & quang học", "26 - Computer, electronic & optical"),
    "27": ("27 - Sản xuất thiết bị điện", "27 - Manufacture of electrical equipment"),
    "28": ("28 - Sản xuất máy móc, thiết bị chưa phân vào đâu", "28 - Machinery & equipment n.e.c."),
    "29": ("29 - Sản xuất xe có động cơ, rơ moóc", "29 - Motor vehicles & trailers"),
    "30": ("30 - Sản xuất phương tiện vận tải khác", "30 - Other transport equipment"),
    "31": ("31 - Sản xuất giường, tủ, bàn, ghế", "31 - Manufacture of furniture"),
    "32": ("32 - Công nghiệp chế biến, chế tạo khác", "32 - Other manufacturing"),
    "33": ("33 - Sửa chữa, bảo dưỡng & lắp đặt máy móc", "33 - Repair & installation of machinery"),
    "35": ("35 - Sản xuất & phân phối điện, khí đốt", "35 - Electricity, gas, steam supply"),
    "36": ("36 - Khai thác, xử lý & cung cấp nước", "36 - Water collection & supply"),
    "37": ("37 - Thoát nước & xử lý nước thải", "37 - Sewerage"),
    "38": ("38 - Thu gom, xử lý & tái chế phế liệu", "38 - Waste collection & recovery"),
    "41": ("41 - Xây dựng nhà các loại", "41 - Construction of buildings"),
    "42": ("42 - Xây dựng công trình kỹ thuật dân dụng", "42 - Civil engineering"),
    "43": ("43 - Hoạt động xây dựng chuyên dụng", "43 - Specialised construction"),
    "45": ("45 - Bán, sửa chữa ô tô, mô tô", "45 - Wholesale & retail of motor vehicles"),
    "46": ("46 - Bán buôn (trừ ô tô, mô tô)", "46 - Wholesale trade"),
    "47": ("47 - Bán lẻ (trừ ô tô, mô tô)", "47 - Retail trade"),
    "49": ("49 - Vận tải đường sắt, đường bộ & ống", "49 - Land & pipeline transport"),
    "50": ("50 - Vận tải đường thủy", "50 - Water transport"),
    "51": ("51 - Vận tải hàng không", "51 - Air transport"),
    "52": ("52 - Kho bãi & các hoạt động hỗ trợ vận tải", "52 - Warehousing & support activities"),
    "53": ("53 - Bưu chính & chuyển phát", "53 - Postal & courier activities"),
    "55": ("55 - Dịch vụ lưu trú", "55 - Accommodation"),
    "56": ("56 - Dịch vụ ăn uống", "56 - Food & beverage service"),
    "58": ("58 - Hoạt động xuất bản", "58 - Publishing activities"),
    "59": ("59 - Điện ảnh, truyền hình & âm nhạc", "59 - Motion picture & broadcasting"),
    "60": ("60 - Phát thanh, truyền hình", "60 - Programming & broadcasting"),
    "61": ("61 - Viễn thông", "61 - Telecommunications"),
    "62": ("62 - Lập trình máy vi tính & tư vấn CNTT", "62 - Computer programming & consultancy"),
    "63": ("63 - Hoạt động dịch vụ thông tin", "63 - Information service activities"),
    "64": ("64 - Hoạt động dịch vụ tài chính", "64 - Financial service activities"),
    "65": ("65 - Bảo hiểm, tái bảo hiểm & bảo hiểm XH", "65 - Insurance & pension funding"),
    "66": ("66 - Hoạt động tài chính khác", "66 - Auxiliary financial activities"),
    "68": ("68 - Hoạt động kinh doanh bất động sản", "68 - Real estate activities"),
    "69": ("69 - Hoạt động pháp luật, kế toán & kiểm toán", "69 - Legal & accounting activities"),
    "70": ("70 - Trụ sở văn phòng & tư vấn quản lý", "70 - Head offices & management consultancy"),
    "71": ("71 - Kiến trúc, kiểm tra & phân tích kỹ thuật", "71 - Architecture, engineering & testing"),
    "72": ("72 - Nghiên cứu khoa học & phát triển", "72 - Scientific R&D"),
    "73": ("73 - Quảng cáo & nghiên cứu thị trường", "73 - Advertising & market research"),
    "74": ("74 - Hoạt động chuyên môn, KH&CN khác", "74 - Other professional activities"),
    "77": ("77 - Cho thuê máy móc, thiết bị & đồ dùng", "77 - Rental & leasing activities"),
    "78": ("78 - Hoạt động dịch vụ lao động & việc làm", "78 - Employment activities"),
    "79": ("79 - Đại lý du lịch & tua du lịch", "79 - Travel agency & tour operator"),
    "80": ("80 - Điều tra bảo đảm an toàn", "80 - Security & investigation"),
    "81": ("81 - Dịch vụ vệ sinh nhà cửa & cảnh quan", "81 - Services to buildings & landscape"),
    "82": ("82 - Hành chính, hỗ trợ văn phòng", "82 - Office administrative & support"),
    "85": ("85 - Giáo dục & đào tạo", "85 - Education"),
    "86": ("86 - Hoạt động y tế", "86 - Human health activities"),
    "90": ("90 - Sáng tác, nghệ thuật & giải trí", "90 - Creative, arts & entertainment"),
    "93": ("93 - Hoạt động thể thao, vui chơi giải trí", "93 - Sports & amusement"),
    "96": ("96 - Hoạt động dịch vụ phục vụ cá nhân khác", "96 - Other personal service activities"),
}


def _json_safe(obj):
    """Replace NaN/Infinity with None so the output is valid JSON for browsers."""
    if isinstance(obj, dict):
        return {k: _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_safe(v) for v in obj]
    if isinstance(obj, float) and not math.isfinite(obj):
        return None
    return obj


def main() -> None:
    bundle = {"status": "partial", "sources": {}}

    atlas_fp = os.path.join(RAW_PUB, "atlas_intl_hs4_2015_2024.parquet")
    if os.path.exists(atlas_fp):
        df = pd.read_parquet(atlas_fp)
        # Tổng hợp tổng xuất khẩu và số sản phẩm RCA>=1 theo nước x năm
        summary = (
            df.groupby(["iso3", "countryName", "regionGroup", "year"])
            .agg(
                total_export_usd=("exportValue", "sum"),
                n_rca_ge_1=("exportRca", lambda s: int((s >= 1.0).sum())),
                mean_pci_rca=("normalizedPci", lambda s: float(s[df.loc[s.index, "exportRca"] >= 1.0].mean()) if (df.loc[s.index, "exportRca"] >= 1.0).any() else None),
            )
            .reset_index()
        )
        bundle["sources"]["atlas_intl"] = summary.to_dict(orient="records")

    ves_fp = os.path.join(PROC, "ves_industry_region_year.csv")
    if os.path.exists(ves_fp):
        ves = pd.read_csv(ves_fp)
        reg = (
            ves.groupby(["region", "year"])
            .agg(
                n_firms=("n_firms", "sum"),
                n_fdi=("n_fdi", "sum"),
                total_labor=("total_labor", "sum"),
                total_revenue_bVND=("total_revenue_bVND", "sum"),
            )
            .reset_index()
        )
        bundle["sources"]["ves_regions"] = reg.to_dict(orient="records")

    vf_fp = os.path.join(PROC, "vietfin_industry_master.csv")
    if os.path.exists(vf_fp):
        vf = pd.read_csv(vf_fp, dtype={"vsic2": str})
        # Thêm tên ngành song ngữ từ mã ngành VSIC-2 được tra cứu từ MST qua VES
        vf["vsic2_clean"] = vf["vsic2"].astype(str).str.split(".").str[0].str.zfill(2)
        vf["sector_vi"] = vf["vsic2_clean"].map(lambda x: VSIC2_NAMES.get(x, (f"Ngành {x}", ""))[0] if pd.notna(x) and x != "nan" else "Chưa phân loại ngành")
        vf["sector_en"] = vf["vsic2_clean"].map(lambda x: VSIC2_NAMES.get(x, ("", f"Sector {x}"))[1] if pd.notna(x) and x != "nan" else "Unclassified")
        # Gán tên cột `sector` chuẩn hoá để tương thích với app.js
        vf["sector"] = vf["sector_vi"]
        bundle["sources"]["vietfin_sectors"] = vf.to_dict(orient="records")

    intl_fp = os.path.join(PROC, "intl_country_year_benchmarks.csv")
    if os.path.exists(intl_fp):
        bundle["sources"]["intl_benchmarks"] = pd.read_csv(intl_fp).to_dict(orient="records")

    wdi_fp = os.path.join(RAW_PUB, "wb_wdi_macro_2015_2024.csv")
    if os.path.exists(wdi_fp):
        wdi = pd.read_csv(wdi_fp)
        wdi_piv = wdi.pivot_table(index=["iso3", "year"], columns="indicator", values="value", aggfunc="first").reset_index()
        bundle["sources"]["wb_macro"] = wdi_piv.to_dict(orient="records")

    econ_dir = os.path.join(PROC, "econometrics")
    econ = {}
    for name in ("model_diversification_hs4.csv", "model_regional_spillover_ves.csv"):
        fp = os.path.join(econ_dir, name)
        if os.path.exists(fp):
            econ[name.replace(".csv", "")] = pd.read_csv(fp).to_dict(orient="records")
    if econ:
        bundle["sources"]["econometrics"] = econ

    ml_dir = os.path.join(PROC, "ml")
    ml = {}
    for name in (
        "ml_model_metrics.csv", "ml_feature_importance.csv", "ml_top_predicted_candidates.csv",
        "eda_summary.csv", "ml_clustering_comparison.csv", "natural_cluster_profiles.csv",
        "shap_cluster_summary.csv", "shap_feature_importance.csv",
    ):
        fp = os.path.join(ml_dir, name)
        if os.path.exists(fp):
            ml[name.replace(".csv", "")] = pd.read_csv(fp).to_dict(orient="records")
    if ml:
        bundle["sources"]["ml"] = ml

    if all(k in bundle["sources"] for k in ("atlas_intl", "ves_regions", "vietfin_sectors")):
        bundle["status"] = "complete"

    # NaN/Infinity are valid Python but NOT valid JSON: json.parse() in the browser
    # throws on them and kills the whole .then() chain, leaving dashboard panels
    # stuck on their loading placeholders. Convert to null before writing.
    bundle = _json_safe(bundle)

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, indent=2, allow_nan=False)

    # Fail loudly here rather than silently shipping a broken dashboard.
    with open(OUT_JSON, encoding="utf-8") as f:
        json.load(f)
    print("Wrote", OUT_JSON)


if __name__ == "__main__":
    main()
