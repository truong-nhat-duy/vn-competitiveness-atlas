"""01_fetch_atlas_intl.py: Tải dữ liệu Harvard Atlas HS92 HS4 (2015-2024) cho VN, ASEAN, Châu Á, Toàn cầu."""
import logging
import os
import sys
import requests
import pandas as pd
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, "data", "raw_public")
os.makedirs(OUT_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(os.path.join(OUT_DIR, "01_fetch_atlas_intl.log"), encoding="utf-8"),
              logging.StreamHandler(sys.stdout)],
)
API = "https://atlas.hks.harvard.edu/api/graphql"
Y0, Y1 = 2015, 2024


def gql(query: str) -> dict:
    r = requests.post(API, json={"query": query}, timeout=300)
    r.raise_for_status()
    p = r.json()
    if "errors" in p:
        raise RuntimeError(p["errors"])
    return p["data"]


def main() -> None:
    with open(os.path.join(BASE, "config", "countries.yaml"), encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    countries = cfg["target"] + cfg["asean"] + cfg["asia"] + cfg["global_benchmark"]

    names = pd.DataFrame(gql("{ productHs92(productLevel: 4) { productId code nameEn } }")["productHs92"])
    names.to_csv(os.path.join(OUT_DIR, "hs92_hs4_names.csv"), index=False, encoding="utf-8-sig")

    frames = []
    for c in countries:
        cid = c["id"]
        q = f"""{{ countryProductYear(countryId: {cid}, productClass: HS92, productLevel: 4,
            yearMin: {Y0}, yearMax: {Y1}) {{
            productId year exportValue exportRca globalMarketShare distance cog normalizedPci }} }}"""
        df = pd.DataFrame(gql(q)["countryProductYear"])
        df["countryId"] = cid
        df["iso3"] = c["iso3"]
        df["countryName"] = c["name"]
        df["regionGroup"] = c["group"]
        frames.append(df)
        logging.info("Fetched %s (%s): %d rows", c["iso3"], c["group"], len(df))

    out = pd.concat(frames, ignore_index=True).merge(names, on="productId", how="left")
    out = out[out["code"].astype(str) != "9999"].reset_index(drop=True)
    assert out.duplicated(subset=["countryId", "productId", "year"]).sum() == 0, "Duplicate country-product-year keys!"
    out_path = os.path.join(OUT_DIR, "atlas_intl_hs4_2015_2024.parquet")
    out.to_parquet(out_path, index=False)
    logging.info("Saved %d rows to %s", len(out), out_path)


if __name__ == "__main__":
    main()
