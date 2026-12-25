"""07a_probe_osm.py: khao sat nhanh file OSM Geofabrik de quyet dinh lop nao dua len ban do.

Chi dem, khong xuat gi. Chay mot lan de biet so luong dac trung theo nhom.
"""
import collections
import sys

import osmium

PBF = r"D:\metro_data_pipeline\data\Geofabrik Vietnam Latest Shapefile\vietnam-261022.osm.pbf"


class Probe(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.c = collections.Counter()

    def node(self, n):
        t = n.tags
        if "place" in t and t["place"] in ("city", "town"):
            self.c["place_" + t["place"]] += 1
        if t.get("aeroway") == "aerodrome":
            self.c["airport_node"] += 1
        if t.get("harbour") == "yes" or t.get("industrial") == "port" or t.get("port") == "yes":
            self.c["port_node"] += 1
        if t.get("railway") == "station":
            self.c["rail_station_node"] += 1
        if t.get("power") == "plant":
            self.c["power_plant_node"] += 1

    def way(self, w):
        t = w.tags
        hw = t.get("highway")
        if hw in ("motorway", "trunk"):
            self.c["way_" + hw] += 1
        if t.get("railway") == "rail":
            self.c["way_rail"] += 1
        if t.get("landuse") == "industrial":
            self.c["way_landuse_industrial"] += 1
        if t.get("aeroway") == "aerodrome":
            self.c["airport_way"] += 1
        if t.get("power") == "plant":
            self.c["power_plant_way"] += 1
        if t.get("harbour") == "yes" or t.get("industrial") == "port" or t.get("landuse") == "port":
            self.c["port_way"] += 1


if __name__ == "__main__":
    h = Probe()
    h.apply_file(PBF, locations=False)
    for k, v in sorted(h.c.items()):
        print(f"{k:28s} {v:>9,d}")
    sys.stdout.flush()
