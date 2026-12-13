"""07_build_vn_geo.py: dung lop GIS ranh gioi cho dashboard tu du lieu cuc bo.

Nguon:
  - GADM 4.1 cap tinh (63 tinh/thanh) -> ranh gioi, don gian hoa dung shapely
  - Phan vung 6 vung KT-XH va 4 vung KTTD: sao y nguyen tu 00_regions.R de khop
    voi phan vung ma pipeline VES dang dung (khong tu che ra phan vung moi)

Output (web/data/geo/):
  - vn_provinces.geojson   63 tinh, thuoc tinh: name, hasc, gso, region6, kez
  - vn_regions6.geojson    6 vung KT-XH (hop nhat tu tinh)
  - vn_kez.geojson         4 vung KTTD (hop nhat tu tinh)

Luu y: GADM 4.1 la ranh gioi TRUOC sap xep 34 don vi (NQ 202/2025/QH15). Ranh
gioi 34 tinh khong co trong nguon nay nen khong duoc tu dung lai o day.
"""
import json
import logging
import os
import sys

from shapely.geometry import mapping, shape
from shapely.ops import unary_union

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GADM1 = r"D:\metro_data_pipeline\data\GAMD\gadm41_VNM_1.json\gadm41_VNM_1.json"
OUT_DIR = os.path.join(BASE, "web", "data", "geo")
os.makedirs(OUT_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(BASE, "data", "processed", "07_build_vn_geo.log"), encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)

# Dung sai don gian hoa ~0.003 do (~330 m): du de nhin ro o muc tinh/vung, giu file nho.
SIMPLIFY_TOL = 0.003

# --- Ma tinh GSO (2 chu so) theo HASC_1 cua GADM 4.1 ---------------------------------
# Bang doi chieu HASC -> ma GSO tinh toi (31/12/2024); GADM 4.1 CC_1 = NA nen khong dung duoc.
HASC_TO_GSO = {
    "VN.HI": "01", "VN.HG": "02", "VN.CB": "04", "VN.BK": "06", "VN.TQ": "08", "VN.LO": "10",
    "VN.DB": "11", "VN.LI": "12", "VN.SL": "14", "VN.YB": "15", "VN.HO": "17", "VN.TY": "19",
    "VN.LS": "20", "VN.QN": "22", "VN.BG": "24", "VN.PT": "25", "VN.VC": "26", "VN.BN": "27",
    "VN.HD": "30", "VN.HP": "31", "VN.HY": "33", "VN.TB": "34", "VN.HM": "35", "VN.ND": "36",
    "VN.NB": "37", "VN.TH": "38", "VN.NA": "40", "VN.HT": "42", "VN.QB": "44", "VN.QT": "45",
    "VN.TT": "46", "VN.DA": "48", "VN.QM": "49", "VN.QG": "51", "VN.BD": "52", "VN.PY": "54",
    "VN.KH": "56", "VN.NT": "58", "VN.BU": "60", "VN.KT": "62", "VN.GL": "64", "VN.DC": "66",
    "VN.DO": "67", "VN.LD": "68", "VN.BP": "70", "VN.TN": "72", "VN.BI": "74", "VN.DN": "75",
    "VN.BV": "77", "VN.HC": "79", "VN.LA": "80", "VN.TG": "82", "VN.BR": "83", "VN.TV": "84",
    "VN.VL": "86", "VN.DT": "87", "VN.AG": "89", "VN.KG": "91", "VN.CN": "92", "VN.HU": "93",
    "VN.ST": "94", "VN.BL": "95", "VN.CM": "96",
}

# --- Phan vung: SAO Y tu 00_regions.R ------------------------------------------------
REGION6 = {
    "Red River Delta": ["01", "22", "26", "27", "30", "31", "33", "34", "35", "36", "37"],
    "Northern Midlands & Mountains": ["02", "04", "06", "08", "10", "11", "12", "14", "15", "17", "19", "20", "24", "25"],
    "North Central & Central Coast": ["38", "40", "42", "44", "45", "46", "48", "49", "51", "52", "54", "56", "58", "60"],
    "Central Highlands": ["62", "64", "66", "67", "68"],
    "Southeast": ["70", "72", "74", "75", "77", "79"],
    "Mekong River Delta": ["80", "82", "83", "84", "86", "87", "89", "91", "92", "93", "94", "95", "96"],
}
KEZ = {
    "Northern KEZ": ["01", "31", "22", "30", "33", "26", "27"],
    "Central KEZ": ["46", "48", "49", "51", "52"],
    "Southern KEZ": ["79", "75", "74", "77", "70", "72", "80", "82"],
    "Mekong KEZ": ["92", "89", "91", "96"],
}
REGION_VI = {
    "Red River Delta": "Đồng bằng sông Hồng",
    "Northern Midlands & Mountains": "Trung du & Miền núi phía Bắc",
    "North Central & Central Coast": "Bắc Trung Bộ & Duyên hải miền Trung",
    "Central Highlands": "Tây Nguyên",
    "Southeast": "Đông Nam Bộ",
    "Mekong River Delta": "Đồng bằng sông Cửu Long",
}
KEZ_VI = {
    "Northern KEZ": "Vùng KTTĐ Bắc Bộ",
    "Central KEZ": "Vùng KTTĐ miền Trung",
    "Southern KEZ": "Vùng KTTĐ phía Nam",
    "Mekong KEZ": "Vùng KTTĐ ĐBSCL",
}


def invert(groups: dict) -> dict:
    out = {}
    for name, codes in groups.items():
        for c in codes:
            assert c not in out, f"ma {c} xuat hien o 2 nhom"
            out[c] = name
    return out


def to_feature(geom, props: dict) -> dict:
    return {"type": "Feature", "properties": props, "geometry": mapping(geom)}


def write_fc(name: str, feats: list) -> None:
    fp = os.path.join(OUT_DIR, name)
    with open(fp, "w", encoding="utf-8") as f:
        json.dump({"type": "FeatureCollection", "features": feats}, f, ensure_ascii=False, separators=(",", ":"))
    logging.info("Da ghi %s | %d feature | %.0f KB", fp, len(feats), os.path.getsize(fp) / 1024)


def main() -> None:
    # Kiem tra phan vung truoc: 63 ma, khong trung giua cac vung
    r6, kz = invert(REGION6), invert(KEZ)
    assert len(r6) == 63, f"REGION6 phai co 63 tinh, co {len(r6)}"
    assert set(HASC_TO_GSO.values()) == set(r6), "ma GSO trong HASC_TO_GSO lech voi REGION6"
    assert len(HASC_TO_GSO) == 63

    with open(GADM1, encoding="utf-8") as f:
        gadm = json.load(f)
    assert len(gadm["features"]) == 63, f"GADM co {len(gadm['features'])} tinh, ky vong 63"

    provinces, geoms6, geomsk = [], {}, {}
    unknown = []
    for ft in gadm["features"]:
        p = ft["properties"]
        hasc = p["HASC_1"]
        gso = HASC_TO_GSO.get(hasc)
        if gso is None:
            unknown.append(hasc)
            continue
        g = shape(ft["geometry"]).buffer(0)  # buffer(0) sua polygon tu cat
        gs = g.simplify(SIMPLIFY_TOL, preserve_topology=True)
        props = {
            "name": p["NAME_1"], "name_en": p["VARNAME_1"], "hasc": hasc, "gso": gso,
            "region6": r6[gso], "region6_vi": REGION_VI[r6[gso]],
            "kez": kz.get(gso), "kez_vi": KEZ_VI.get(kz.get(gso)),
        }
        provinces.append(to_feature(gs, props))
        geoms6.setdefault(r6[gso], []).append(g)
        if gso in kz:
            geomsk.setdefault(kz[gso], []).append(g)

    assert not unknown, f"HASC chua anh xa duoc: {unknown}"
    assert len(provinces) == 63
    write_fc("vn_provinces.geojson", provinces)

    # Hop nhat TU GEOMETRY GOC (khong phai ban da don gian hoa) roi moi don gian hoa,
    # de cac canh chung giua tinh khong bi ho khi hop nhat.
    reg_feats = []
    for name, gl in geoms6.items():
        u = unary_union(gl).simplify(SIMPLIFY_TOL, preserve_topology=True)
        reg_feats.append(to_feature(u, {"region": name, "region_vi": REGION_VI[name], "n_provinces": len(gl)}))
    assert len(reg_feats) == 6
    write_fc("vn_regions6.geojson", reg_feats)

    kez_feats = []
    for name, gl in geomsk.items():
        u = unary_union(gl).simplify(SIMPLIFY_TOL, preserve_topology=True)
        kez_feats.append(to_feature(u, {"kez": name, "kez_vi": KEZ_VI[name], "n_provinces": len(gl)}))
    assert len(kez_feats) == 4
    write_fc("vn_kez.geojson", kez_feats)

    logging.info("Xong: 63 tinh, 6 vung KT-XH, 4 vung KTTD")


if __name__ == "__main__":
    main()
