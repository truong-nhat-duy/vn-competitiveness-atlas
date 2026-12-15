# Vietnam Competitiveness Atlas (2015–2024)

**Sectoral export complexity, firm-level foundations, and regional upgrading in Vietnam**

[![Deploy static web to GitHub Pages](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml/badge.svg)](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml)

| | |
|---|---|
| **Interactive dashboard** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/ |
| **Full academic paper** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html |
| **Author** | Trương Nhật Duy — FSPPM & UEH |
| **Status** | Working paper. Estimates are conditional associations, not causal effects. |

---

## What this project asks

Vietnam's exports grew to **USD 445.17 billion** in 2024, but much of that volume sits in
assembly processing with thin domestic value added. This project asks a narrower, testable
question:

> Which products that Vietnam does *not* yet export competitively are most likely to become
> competitive — and what explains that transition?

The answer is operationalised as the probability that a product currently below the revealed
comparative advantage threshold crosses `RCA ≥ 1` three years later, estimated on 3,203
product-year observations.

## Headline findings

Three predictors survive every robustness check; two do not. Both facts matter.

**Robust across all five specifications** (product level, `N = 3,203`):

| Predictor | Coefficient | SE | p | Reading |
|---|---:|---:|---:|---|
| `density` (relatedness) | +1.2849 | 0.2977 | 0.0001 | A 0.1-unit rise in relatedness density raises the 3-year transition probability by ≈12.8 pp, against a 5.11% base rate |
| `normalizedPci` (complexity) | +0.0397 | 0.0095 | 0.0002 | Same direction, an order of magnitude smaller |
| `max_lq_region` (agglomeration) | +0.0474 | 0.0159 | 0.0049 | Small but stable; complements rather than substitutes for capability |

**Not significant at product level:**

| Predictor | Coefficient | SE | p |
|---|---:|---:|---:|
| `fdi_share` | −0.4478 | 0.4146 | 0.2867 |
| `ln_prod` | +0.0024 | 0.0074 | 0.7454 |

**Regional spillovers are present** (region × industry, `N = 4,054`, log revenue per worker):

| Predictor | Coefficient | SE | p |
|---|---:|---:|---:|
| `fdi_firm_share` | +2.4183 | 0.7509 | 0.0014 |
| `soe_firm_share` | +2.6369 | 1.1553 | 0.0229 |
| `ln_lq` | +0.6647 | 0.2202 | 0.0027 |

FDI therefore matters **regionally but not at product level**. Two non-exclusive explanations:
the product-level `fdi_share` is imputed through a concordance with a 42.16% unmatched rate and
is heavily attenuated; or spillovers raise local productivity without changing the capability
structure needed to enter new products. This study cannot separate the two. Within-`R²` in the
regional model is only 0.0688, and reverse causality is a live concern — FDI selects into
already-productive localities.

**Prediction works, but read the right metric.** Gradient Boosting reaches 0.8383 ROC-AUC,
yet PR-AUC is only 0.2719 against a 5.11% positive rate. The raw probability ranking surfaces
negative-`COG` commodities (fruit juice 94.9%, metal ores 90.4%); the policy list is the
`COG > 0` filtered subset: revolution counters (9029, 96.6%), supply meters (9028, 91.3%),
switching apparatus (8536, 82.9%), vehicle lighting (8512, 80.7%), electric batteries
(8507, 79.2%).

## Data

| Source | Unit of observation | Size | Period | In repo |
|---|---|---:|---|---|
| Harvard Growth Lab Atlas | country × HS4 × year | 161,531 | 2015–2024 | aggregates only |
| Vietnam Enterprise Survey (VES) | firm-year | 5,481,198 | 2015–2024 | aggregates only |
| VES regional aggregates | VSIC-2 × region × year | 4,059 | 2015–2024 | yes |
| Vietfin | listed firm | 1,970 | 2015–2024 | aggregates only |
| World Bank WDI/WGI | country × year × indicator | 777 | 2015–2024 | yes |

Raw firm-level microdata are **not** published here. `.gitignore` excludes `data/raw_ves/`,
`data/raw_vietfin/` and all `.dta`/`.parquet`/`.duckdb` files. Only anonymised aggregates and
model outputs are committed, so results can be inspected without redistributing restricted data.

### Two caveats that shape every interpretation

1. **The HS4 ↔ VES merge runs at two digits.** `HS2 ↔ VSIC-2` leaves **42.16%** of HS4 rows
   unmatched. This is the largest measurement limitation in the project and it degrades every
   VES-derived regressor — `fdi_share`, `ln_prod`, `max_lq_region`. Upgrading to UNSD weighted
   four-digit `HS4 ↔ ISIC Rev.4 ↔ VSIC-4` is the single highest-value next step.
2. **VES 2020 is dropped.** 99.9996% of its tax IDs duplicate the 2015 wave — a source-file
   replication error, not a real panel.

## Method

The main specification is OLS with two-way fixed effects (`fixest::feols`):

```
Pr(RCA[p,t+3] ≥ 1) = α₀ + β₁·Density[p,t] + β₂·PCI[p,t] + β₃·FDIShare[p,t]
                     + β₄·ln(Prod[p,t]) + β₅·LQmax[r,p,t] + μ[HS2] + λ[t] + ε[p,t]
```

Standard errors cluster on HS2. Robustness runs five specifications: baseline, two-way
clustering, FE logit, COVID-excluded, and an `RCA ≥ 0.3` threshold variant.

Unsupervised classification uses factor analysis → DBSCAN outlier removal (39 of 1,160
products, 3.4%) → Birch hierarchy (128 subclusters) → GMM scan over `k = 2..10`. The scan
disagrees with itself: BIC bottoms at `k = 3` (8,074.57), Silhouette peaks at `k = 4` (0.3382).
Both are reported; `k = 3` is used for the final classification on the BIC criterion.

## Reproducing

Requires Python 3.12+, R 4.5 with `fixest`, and a Windows PowerShell shell.

```powershell
# 1. Create the environment
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Run the whole pipeline (fetch → clean → merge → model → export)
.\scripts\run_all.ps1

# 3. Serve the dashboard locally
python -m http.server 8080 --directory web
```

Scripts are numbered by pipeline stage and each writes its own `.log` next to its outputs:

| Script | Does |
|---|---|
| `01_fetch_atlas_intl.py` | Pull HS4 trade data for 13 comparator economies |
| `01b_fetch_wdi_macro.py` | Pull World Bank WDI/WGI indicators |
| `02_extract_ves_agg.R` | Aggregate VES microdata to VSIC-2 × region × year |
| `03_extract_vietfin.py` | Extract listed-firm financial ratios |
| `04_merge_and_metrics.py` | Build the HS4 × VES panel; compute RCA, PCI, density, COG, LQ |
| `04b_ml_upgrading.py` | Train and cross-validate the three classifiers |
| `04c_unsupervised_cluster_discovery.py` | Factor analysis, DBSCAN, Birch, GMM scan, SHAP |
| `05_econometrics.R` | Estimate both TWFE models |
| `05b_export_paper_assets.py` | Export LaTeX tables and figures |
| `05c_robustness_econometrics.R` | Run the five robustness specifications |
| `05d_vietfin_multilevel.R` | Vietfin-matched subsample models + financial-ratio Wald tests |
| `06_build_web_data.py` | Bundle results into `web/data/atlas_bundle.json` |
| `07_build_vn_geo.py` | Build GADM 4.1 geo layers for the dashboard (63 provinces, 6 regions, 4 KEZ; pre-NQ2022 boundaries) |
| `07b_extract_osm.py` | Extract OSM infrastructure (motorway, rail, industrial landuse, airports) from the Geofabrik PBF into `web/data/geo/` |

### Map layers and data caveats

The dashboard's Vietnam map loads GeoJSON from `web/data/geo/`: `vn_provinces.geojson`
(63 GADM provinces), `vn_regions6.geojson` (6 KT-XH regions, choropleth by VES firm
count), `vn_kez.geojson` (4 KEZ polygons) and `osm_*.geojson` (motorway, rail,
industrial zones, airports). The GADM/OSM files are illustrative geography, not
official statistics. GADM 4.1 reflects the **pre-Nghị quyết 202/2025/QH15** 63-province
system, so the map differs from the 34 current administrative units.

### Number traceability

Every quantitative claim in the paper and dashboard is registered in
[`numbers_registry.csv`](numbers_registry.csv) with its value, unit, source file and run date.
To verify any figure, look up its `id` there and open the named output file. If a number
appears in the write-up but not in the registry, treat it as unverified.

## Repository layout

```
├── config/                 # Country list, HS2↔VSIC2 crosswalk
├── scripts/                # Numbered pipeline, 01 → 06
├── data/
│   ├── raw_public/         # Public API pulls (cached)
│   └── processed/          # Aggregates, model outputs, logs
│       ├── econometrics/   # TWFE coefficient tables
│       └── ml/             # Metrics, SHAP, cluster profiles
├── web/                    # Static dashboard + paper (deployed to Pages)
│   ├── index.html          # Interactive dashboard
│   ├── paper.html          # Full academic paper
│   └── assets/             # Figures and illustrations
├── numbers_registry.csv    # Every reported number → source file
├── LITERATURE_REVIEW.md    # Annotated bibliography
└── PROJECT_PROPOSAL.md     # Research design
```

## Known limitations

Listed in full in [Section 7 of the paper](https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html#limits).
In short: no causal identification (TWFE measures conditional associations; shift-share IVs
are the planned fix), the two-digit concordance problem above, low explanatory power in the
regional model (within-`R²` = 0.0688), VES coverage gaps, class imbalance in the prediction
task, and an unresolved cluster count.

Illustrative images in the dashboard and paper are AI-generated (Gemini) and labelled as such.
They are presentational only and carry no data content.

## Related work

- [Harvard Growth Lab Atlas](https://growthlab.app/) · [Growth Lab API docs](https://github.com/harvard-growth-lab/api-docs)
- [Vietfin Analytics](https://github.com/truong-nhat-duy/vietfin-analytics)
- [VAT Reduction Impact, Post-COVID Vietnam (VES)](https://truong-nhat-duy.github.io/vat-reduction-impact-post-covid19-vietnam-web/)
