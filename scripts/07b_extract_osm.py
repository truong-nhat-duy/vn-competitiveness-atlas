"""07b_extract_osm.py: trich ha tang tu OSM Geofabrik (Viet Nam) thanh lop GeoJSON nhe cho dashboard.

Lop xuat (web/data/geo/):
  - osm_industrial.geojson  Khu cong nghiep: top N da giac landuse=industrial theo dien tich
  - osm_ports.geojson       Cang: diem (centroid) co ten
  - osm_airports.geojson    San bay: aeroway=aerodrome co ten
  - osm_rail.geojson        Duong sat (railway=rail, khong gom nhanh phu/service)
  - osm_motorway.geojson    Cao toc (highway=motorway)
  - osm_summary.json        So luong va dien tich theo vung KT-XH (de doi chieu)

Gioi han da biet (ghi ro de khong dien giai qua):
  - Khu cong nghiep chi lay DA GIAC DONG (closed way). Cac khu la multipolygon relation
    khong duoc xu ly o day, nen dien tich tong la can duoi.
  - OSM la du lieu cong dong: do day du khac nhau theo dia phuong, khong phai danh muc
    chinh thuc cua Bo KH&DT. Dung de minh hoa phan bo khong gian, khong de thong ke.
  - Gan vung bang diem dai dien (representative_point) nam trong ranh gioi GADM tinh.
"""
import json
import logging
import math
import os
import sys

import osmium
from shapely.geometry import LineString, Point, Polygon, mapping, shape
from shapely.strtree import STRtree

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PBF = r"D:\metro_data_pipeline\data\Geofabrik Vietnam Latest Shapefile\vietnam-261022.osm.pbf"
GEO = os.path.join(BASE, "web", "data", "geo")
os.makedirs(GEO, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(BASE, "data", "processed", "07b_extract_osm.log"), encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)

TOP_INDUSTRIAL = 700          # so khu cong nghiep lon nhat giu lai
SIMPLIFY_POLY = 0.0004        # ~45 m
SIMPLIFY_LINE = 0.0015        # ~170 m
# 1 do vuong o vi do ~15 do bac ~ 11.9e3 km2 (111.2 km x 107.4 km)
KM2_PER_DEG2 = 111.2 * 107.4


def approx_km2(poly: Polygon) -> float:
    lat = poly.centroid.y
    return poly.area * 111.2 * (111.2 * math.cos(math.radians(lat)))


def coords_of(w):
    try:
        return [(n.lon, n.lat) for n in w.nodes]
    except osmium.InvalidLocationError:
        return None


class Collector:
    def __init__(self):
        self.industrial, self.ports, self.airports, self.rail, self.motorway = [], [], [], [], []

    def add_point(self, bucket, geom_pt, tags, kind):
        name = tags.get("name") or tags.get("name:vi")
        if not name:
            return
        bucket.append({"name": name, "kind": kind, "x": geom_pt.x, "y": geom_pt.y,
                       "iata": tags.get("iata"), "operator": tags.get("operator")})

    def handle_node(self, n):
        t = n.tags
        if t.get("aeroway") == "aerodrome":
            self.add_point(self.airports, Point(n.lon, n.lat), t, "aerodrome")
        if t.get("harbour") == "yes" or t.get("industrial") == "port" or t.get("port") == "yes":
            self.add_point(self.ports, Point(n.lon, n.lat), t, "port")

    def handle_way(self, w):
        t = w.tags
        hw, rw, lu, aw = t.get("highway"), t.get("railway"), t.get("landuse"), t.get("aeroway")
        is_port = t.get("harbour") == "yes" or t.get("industrial") == "port" or lu == "port"
        if not (hw == "motorway" or rw == "rail" or lu == "industrial" or aw == "aerodrome" or is_port):
            return
        c = coords_of(w)
        if not c or len(c) < 2:
            return
        if hw == "motorway":
            self.motorway.append(LineString(c))
        elif rw == "rail" and t.get("service") not in ("yard", "siding", "spur", "crossover"):
            self.rail.append(LineString(c))
        elif len(c) >= 4 and c[0] == c[-1]:
            poly = Polygon(c)
            if not poly.is_valid:
                poly = poly.buffer(0)
            if poly.is_empty:
                return
            if lu == "industrial":
                self.industrial.append((poly, t.get("name") or t.get("name:vi")))
            elif aw == "aerodrome":
                self.add_point(self.airports, poly.representative_point(), t, "aerodrome")
            elif is_port:
                self.add_point(self.ports, poly.representative_point(), t, "port")


def run_pass() -> Collector:
    col = Collector()
    fp = osmium.FileProcessor(PBF).with_locations().with_filter(
        osmium.filter.KeyFilter("highway", "railway", "landuse", "aeroway", "harbour", "industrial", "port")
    )
    n = 0
    for obj in fp:
        if obj.is_node():
            col.handle_node(obj)
        elif obj.is_way():
            col.handle_way(obj)
        n += 1
        if n % 500000 == 0:
            logging.info("  da duyet %d doi tuong", n)
    logging.info("Doc xong: industrial=%d ports=%d airports=%d rail=%d motorway=%d",
                 len(col.industrial), len(col.ports), len(col.airports), len(col.rail), len(col.motorway))
    return col


def load_provinces():
    gj = json.load(open(os.path.join(GEO, "vn_provinces.geojson"), encoding="utf-8"))
    geoms = [shape(f["geometry"]) for f in gj["features"]]
    props = [f["properties"] for f in gj["features"]]
    return STRtree(geoms), geoms, props


def locate(pt, tree, geoms, props):
    for i in tree.query(pt):
        if geoms[i].contains(pt):
            return props[i]
    return None


def fc(feats):
    return {"type": "FeatureCollection", "features": feats}


def dump(name, feats):
    fp = os.path.join(GEO, name)
    with open(fp, "w", encoding="utf-8") as f:
        json.dump(fc(feats), f, ensure_ascii=False, separators=(",", ":"))
    logging.info("Da ghi %s | %d feature | %.0f KB", name, len(feats), os.path.getsize(fp) / 1024)


def main() -> None:
    col = run_pass()
    tree, geoms, props = load_provinces()
    summary = {"note": "OSM la du lieu cong dong; so lieu dung de minh hoa, khong phai thong ke chinh thuc.",
               "industrial_by_region6": {}, "counts": {}}

    # --- Khu cong nghiep: giu N lon nhat, gan vung ---
    ind = sorted(((approx_km2(p), p, nm) for p, nm in col.industrial), key=lambda x: -x[0])
    total_all = sum(a for a, _, _ in ind)
    feats = []
    for area, poly, nm in ind[:TOP_INDUSTRIAL]:
        pr = locate(poly.representative_point(), tree, geoms, props)
        s = poly.simplify(SIMPLIFY_POLY, preserve_topology=True)
        feats.append({"type": "Feature", "geometry": mapping(s), "properties": {
            "name": nm, "km2": round(area, 2),
            "province": pr["name"] if pr else None, "region6": pr["region6"] if pr else None}})
    dump("osm_industrial.geojson", feats)
    for area, poly, _ in ind:  # tong dien tich theo vung tinh tren TOAN BO da giac, khong chi top N
        pr = locate(poly.representative_point(), tree, geoms, props)
        k = pr["region6"] if pr else "ngoai ranh gioi"
        d = summary["industrial_by_region6"].setdefault(k, {"n": 0, "km2": 0.0})
        d["n"] += 1
        d["km2"] = round(d["km2"] + area, 2)
    summary["counts"]["industrial_polygons_all"] = len(ind)
    summary["counts"]["industrial_polygons_kept"] = len(feats)
    summary["counts"]["industrial_km2_all"] = round(total_all, 1)

    # --- Cang / san bay: loai trung lap theo (ten, lam tron toa do) ---
    for bucket, fname, label in ((col.ports, "osm_ports.geojson", "ports"), (col.airports, "osm_airports.geojson", "airports")):
        seen, out = set(), []
        for r in bucket:
            key = (r["name"], round(r["x"], 2), round(r["y"], 2))
            if key in seen:
                continue
            seen.add(key)
            pr = locate(Point(r["x"], r["y"]), tree, geoms, props)
            out.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [round(r["x"], 5), round(r["y"], 5)]},
                        "properties": {"name": r["name"], "iata": r["iata"], "operator": r["operator"],
                                       "province": pr["name"] if pr else None, "region6": pr["region6"] if pr else None}})
        dump(fname, out)
        summary["counts"][label] = len(out)

    # --- Duong sat / cao toc ---
    for lines, fname, label in ((col.rail, "osm_rail.geojson", "rail_ways"), (col.motorway, "osm_motorway.geojson", "motorway_ways")):
        feats = [{"type": "Feature", "properties": {}, "geometry": mapping(g.simplify(SIMPLIFY_LINE, preserve_topology=False))}
                 for g in lines]
        feats = [f for f in feats if f["geometry"]["coordinates"] and len(f["geometry"]["coordinates"]) >= 2]
        dump(fname, feats)
        summary["counts"][label] = len(feats)

    with open(os.path.join(GEO, "osm_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    logging.info("Xong. Tom tat: %s", json.dumps(summary["counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
