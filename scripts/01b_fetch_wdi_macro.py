"""01b_fetch_wdi_macro.py: Tải chỉ tiêu vĩ mô, năng lượng, logistics & thể chế (World Bank WDI/WGI API)
cho 13 nền kinh tế đối chiếu (2015-2024). Tham khảo chuẩn stdlib từ luan van Nga/00_download_wdi.py.
"""
import csv
import json
import logging
import os
import time
import urllib.request
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, "data", "raw_public")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_CSV = os.path.join(OUT_DIR, "wb_wdi_macro_2015_2024.csv")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(os.path.join(OUT_DIR, "01b_fetch_wdi_macro.log"), encoding="utf-8"),
              logging.StreamHandler()],
)

Y0, Y1 = 2015, 2024
INDICATORS = [
    ("NY.GDP.PCAP.KD", "gdp_pc_2015usd", 2),      # GDP bình quân đầu người (USD 2015)
    ("NE.TRD.GNFS.ZS", "trade_pct_gdp", 2),       # Độ mở thương mại (% GDP)
    ("BX.KLT.DINV.WD.GD.ZS", "fdi_pct_gdp", 2),   # FDI ròng vào (% GDP)
    ("NV.IND.MANF.ZS", "manuf_pct_gdp", 2),       # Giá trị gia tăng công nghiệp chế biến (% GDP)
    ("EG.FEC.RNEW.ZS", "renew_energy_pct", 2),    # Tỷ trọng năng lượng tái tạo (% tổng tiêu thụ)
    ("LP.LPI.OVRL.XQ", "lpi_score", 2),           # Chỉ số hiệu quả Logistics (LPI)
    ("GOV_WGI_GE.EST", "gov_effectiveness", 3),   # Hiệu quả chính phủ (WGI)
]


def fetch_json(url: str, tries: int = 4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception as e:
            logging.warning("Retry %d (%s): %s", k + 1, e, url)
            time.sleep(3 * (k + 1))
    return None


def main() -> None:
    with open(os.path.join(BASE, "config", "countries.yaml"), encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    countries = cfg["target"] + cfg["asean"] + cfg["asia"] + cfg["global_benchmark"]
    isos = ";".join(c["iso3"] for c in countries)

    rows = []
    for code, var, src in INDICATORS:
        url = (
            f"https://api.worldbank.org/v2/country/{isos}/indicator/{code}"
            f"?source={src}&date={Y0}:{Y1}&format=json&per_page=5000"
        )
        js = fetch_json(url)
        if not js or len(js) < 2 or not js[1]:
            logging.warning("No data returned for %s", code)
            continue
        for rec in js[1]:
            if rec.get("value") is None:
                continue
            rows.append({
                "iso3": rec.get("countryiso3code"),
                "country": (rec.get("country") or {}).get("value"),
                "year": int(rec["date"]),
                "indicator": var,
                "wb_code": code,
                "value": float(rec["value"]),
            })
        logging.info("Fetched %s (%s): %d non-null rows", var, code, sum(1 for r in rows if r["indicator"] == var))

    with open(OUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["iso3", "country", "year", "indicator", "wb_code", "value"])
        w.writeheader()
        w.writerows(rows)
    logging.info("Saved %d total rows to %s", len(rows), OUT_CSV)


if __name__ == "__main__":
    main()
