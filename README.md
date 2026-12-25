# Vietnam Competitiveness Atlas (2015–2024)

**Sectoral export complexity, firm-level foundations, and regional upgrading in Vietnam**

[![Deploy static web to GitHub Pages](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml/badge.svg)](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml)

**Language:** **English** | [Tiếng Việt](README.vi.md)

| Portal & Documents | Link |
|---|---|
| **Dashboard** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/ |
| **Full Paper** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html |
| **Full Thesis (HTML, VI/EN)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/thesis.html |
| **Full Thesis (PDF)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/thesis.pdf |
| **Policy Brief (VI/EN)** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/policy_brief.html |
| **Author** | Trương Nhật Duy — Fulbright School of Public Policy and Management (FSPPM) & University of Economics Ho Chi Minh City (UEH) |
| **Advisor** | Dr. Huỳnh Nhật Nam |
| **Status** | Completed Master's Thesis & Research Portal (2015–2024). All web pages include a **VI / EN** language toggle. Estimates represent conditional associations rather than causal effects. |

---

## 1. Research Questions

Vietnam's merchandise exports expanded 2.46-fold from **USD 180.64 billion** in 2015 to **USD 445.17 billion** in 2024, yet the number of products with Revealed Comparative Advantage (`RCA ≥ 1`) declined slightly from 258 to 239 out of 1,161 exported HS4 lines. Much of the export volume remains concentrated in foreign-invested (FDI) assembly activities with thin domestic linkages. This project integrates international trade complexity, firm-level census microdata, listed-firm financial ratios, and spatial cluster geometry to answer:

1. How did Vietnam's export competitiveness and economic complexity evolve over 2015–2024 relative to 13 ASEAN, Asian, and global comparator economies?
2. How are relatedness density, product complexity (`PCI`), FDI share, and regional cluster concentration (`LQ`) associated with the probability that a non-advantaged product crosses `RCA ≥ 1` within three years, and with regional labour productivity?
3. Does the financial capacity of listed domestic enterprises act as a direct upgrading channel for new export products?
4. What industrial upgrading candidates (`COG > 0`) and differentiated regional policies align with Vietnam's 34 consolidated provincial administrative units under National Assembly Resolution `202/2025/QH15`?

---

## 2. Headline Empirical Findings

### Product-Level Diversification (Model 1, `N = 3,203`, 40 HS2 Clusters)
Two-way fixed effects (`HS2` + `year`) estimates show three positive conditional predictors across all five baseline robustness specifications (standard OLS, two-way clustering, FE Logit, COVID-excluded, and `RCA ≥ 0.3` threshold):

| Predictor | Coefficient | SE | *p*-value | Economic Interpretation |
|---|---:|---:|---:|---|
| `density` (Relatedness) | +1.2849 | 0.2977 | 0.0001 | +0.10 rise in density is associated with +12.85 pp higher 3-year transition probability (vs. 5.11% base rate). Drops to **0.43–0.68** when controlling nonlinearly for initial `RCA` and `RCA²`. |
| `normalizedPci` (Complexity) | +0.0397 | 0.0095 | 0.0002 | Positive and significant at 1% across all specifications (+0.0238 to +0.0296 with `RCA` controls). |
| `max_lq_region` (Regional Cluster) | +0.0474 | 0.0159 | 0.0049 | Positive complement to capability accumulation; loses significance in the narrower Vietfin-matched sample. |
| `fdi_share` (FDI Firm Share) | −0.4478 | 0.4146 | 0.2867 | Statistically insignificant at the HS4 product level. |
| `ln_prod` (Labour Productivity) | +0.0024 | 0.0074 | 0.7454 | Statistically insignificant at the HS4 product level. |

### Regional Productivity Spillovers (Model 2, `N = 4,054`, 502 Region × Industry Clusters)
On the 9-year synchronized VES panel (`VSIC-2 × 6 regions × year`, 2015–2024 excluding 2020), all three structural variables exhibit strong conditional associations with log revenue per worker (`Adj. R² = 0.5955`, `Within R² = 0.0688`):

| Predictor | Coefficient | SE | *p*-value | Notes |
|---|---:|---:|---:|---|
| `fdi_firm_share` | +2.4183 | 0.7509 | 0.0014 | +1 pp FDI share associates with ~2.42% higher regional labour productivity. |
| `ln_lq` (Agglomeration) | +0.6647 | 0.2202 | 0.0027 | Exceeds standard meta-analysis elasticity (0.02–0.06), indicating absorbed capital/composition effects. |
| `soe_firm_share` | +2.6369 | 1.1553 | 0.0229 | Reflects capital-intensive SOE presence in infrastructure, energy, and mining. |

### Listed-Firm Financial Capacity (Model 3, `N = 1,488`, 32 HS2 Clusters)
Linking 1,970 listed companies via tax ID (`97.83%` match rate among valid 10-digit tax IDs) and aggregating anonymously (`k ≥ 3` firms per cell) yields **no statistically significant evidence** of a direct financial channel for product upgrading: median ROA (`+0.4388`, `p = 0.526`), gross margin (`−0.0537`, `p = 0.937`), and debt-to-equity (`+0.0069`, `p = 0.747`) fail the joint Wald test (`F(3, 1446) = 0.180`, `p = 0.910`). Because statistical power is low (MDE for ROA = `1.92`, ~122× sample SD), this reflects an absence of detectable evidence in the listed sample rather than proof that finance does not bind for SMEs.

### Machine Learning Discovery & Leakage-Free Validation
- **Unsupervised Clustering (`N = 1,160` HS4 products, 2024):** Factor Analysis → DBSCAN (39 density outliers, 3.4%) → BIRCH (128 subclusters) → GMM (`k = 3` optimal by BIC = `8,074.57`, Silhouette = `0.3021`; Cluster A: 319 core strengths; Cluster C: 464 high-complexity targets with `PCI = +0.67`, `COG = +0.27`; Cluster B: 377 peripheral products). SHAP identifies `COG` (`0.1633`) as the primary cluster separator.
- **Supervised Prediction & Out-of-Sample Check:** Gradient Boosting achieves `0.8383` ROC-AUC (`0.2719` PR-AUC) under stratified 5-fold CV, dropping to `0.8175` under HS4-grouped CV (`GroupKFold`) and `0.8155` under temporal expanding window validation. Crucially, a univariate Logistic Regression on current `exportRca` alone achieves `0.8145` (GroupKFold) and `0.8329` (Temporal), showing that predictive power is dominated by near-threshold inertia (`28.29%` transition rate for `RCA ∈ [0.7, 1.0)` vs. `3.43%` for `RCA < 0.7`). Filtering the raw ML ranking by `COG > 0` surfaces priority industrial targets: revolution/production counters (`HS 9029`, `96.57%`), supply meters (`HS 9028`, `91.27%`), electrical switching apparatus (`HS 8536`, `82.94%`, USD 1.92B exports), and electrical lighting/signaling equipment (`HS 8512`, `80.74%`).

---

## 3. Data Architecture & Privacy

| Source | Unit of Observation | Scale | Period | Public in Repo |
|---|---|---:|---|---|
| **Harvard Growth Lab Atlas** | Economy × HS4 × Year | 161,531 rows (13 economies) | 2015–2024 | Yes (aggregates) |
| **Vietnam Enterprise Survey (VES)** | Firm-year (microdata) | 5,481,198 obs (1,076,926 firms) | 2015–2024 (excl. 2020) | No (raw excluded) |
| **VES Regional-Industry Aggregates** | VSIC-2 × 6 Regions × Year | 4,059 rows | 2015–2024 (excl. 2020) | Yes (anonymised) |
| **Vietfin Listed Firms** | Listed firm → VSIC-2 × Year | 1,970 firms → 396 cells (`k ≥ 3`) | 2015–2024 | Yes (anonymised) |
| **World Bank WDI / WGI** | Economy × Year × Indicator | 777 rows | 2015–2024 | Yes |

> **Data Governance & Audit Notes:**
> - Raw microdata (`data/raw_ves/`, `data/raw_vietfin/`, `*.rds`, `*.dta`, `*.duckdb`, `*.parquet`) are excluded via `.gitignore`. All committed tables satisfy `k ≥ 3` anonymity.
> - **VES 2020 Exclusion:** The 2020 raw file contained a `99.9996%` tax-ID duplication with the 2015 wave and was excluded to prevent duplicate-panel bias, leaving a clean 9-year series (`2015–2019`, `2021–2024`).
> - **Concordance Caveat:** The `HS2 ↔ VSIC-2` crosswalk leaves `42.16%` of HS4 rows unmatched (mainly raw minerals and niche commodities), inducing attenuation bias in product-level firm regressors.

---

## 4. Pipeline & Reproducibility

Requires **Python 3.12+**, **R 4.5+** (`fixest`, `dplyr`, `haven`), and **XeLaTeX + Biber** (optional, for thesis PDF compilation).

```powershell
# 1. Set up Python environment
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Execute full pipeline (data fetch -> clean -> merge -> models -> web bundle)
.\scripts\run_all.ps1

# 3. Run extended out-of-sample & robustness checks
.\scripts\run_extension.ps1

# 4. Serve the interactive dashboard & paper locally
python -m http.server 8080 --directory web
```

### Script Directory

| Stage | Script | Purpose |
|---|---|---|
| **01. Public Data** | `01_fetch_atlas_intl.py`, `01b_fetch_wdi_macro.py` | Fetch Harvard Atlas HS4 trade data (13 economies) and World Bank WDI/WGI indicators |
| **02. VES Census** | `02_extract_ves_agg.R` | Clean VES 2015–2024 (drop 2020 duplicate), deflate to 2018 prices, aggregate to `VSIC-2 × region × year` |
| **03. Vietfin Linkage** | `03a_export_dim_company.py`, `03b_vietfin_vsic_crosswalk.R`, `03_extract_vietfin.py` | Match listed firms to VES via 10-digit tax ID and compute `k ≥ 3` median financial ratios |
| **04. Merge & ML** | `04_merge_and_metrics.py`, `04b_ml_upgrading.py`, `04c_unsupervised_cluster_discovery.py` | Construct HS4 × VES panel, compute `RCA/PCI/Density/COG/LQ`, run GMM/DBSCAN/BIRCH/SHAP & classifiers |
| **05. Econometrics** | `05_econometrics.R`, `05c_robustness_econometrics.R`, `05d_vietfin_multilevel.R`, `mde_vietfin.R` | Estimate TWFE Models 1–3, 5 robustness specs, joint Wald tests, and Minimum Detectable Effects |
| **06. Assets & Web** | `05b_export_paper_assets.py`, `05f_make_coeffig.py`, `06_build_web_data.py` | Export LaTeX tables, publication figures, and `web/data/atlas_bundle.json` |
| **07. GIS Layers** | `07_build_vn_geo.py`, `07b_extract_osm.py` | Build GADM 4.1 provincial/regional/KEZ polygons and OSM infrastructure GeoJSONs |
| **08. Extensions** | `08_ml_validation_extension.py`, `08b_econometrics_extension.R`, `09_interpretation_figures.py` | Run `GroupKFold`/Temporal CV, jackknife over HS2, `RCA/RCA²` controls, and Logit AME comparisons |

---

## 5. Repository Structure

```text
vn_competitiveness_atlas/
├── config/                     # Country list & HS2-to-VSIC2 concordance table
├── data/
│   ├── raw_public/             # Cached public Harvard Atlas & World Bank WDI/WGI pulls
│   └── processed/              # Anonymised regional aggregates, econometrics, ML & extension CSVs
├── scripts/                    # Numbered reproducible R/Python/PowerShell pipeline (01 -> 09)
├── web/                        # Static GitHub Pages portal (dashboard, paper, policy brief & thesis PDF)
│   ├── index.html              # Interactive bilingual (VI/EN) dashboard with ECharts & Leaflet GIS
│   ├── paper.html              # Full bilingual (VI/EN) working paper
│   ├── policy_brief.html       # Bilingual (VI/EN) policy brief
│   ├── thesis.pdf              # Full compiled Master's thesis (PDF)
│   ├── data/                   # Bundled JSON & GeoJSON layers
│   └── assets/figures/         # Exported charts and thesis figures
├── numbers_registry.csv        # Traceability ledger linking reported metrics to CSV outputs
├── LITERATURE_REVIEW.md        # Structured literature synthesis
├── PROJECT_PROPOSAL.md         # Original research design
└── requirements.txt            # Python dependencies
```

---

## 6. Author & License

- **Author:** Trương Nhật Duy (Fulbright School of Public Policy and Management & University of Economics Ho Chi Minh City).
- **License:** Code and anonymised aggregate outputs are shared for academic research and policy analysis. Underlying microdata remain restricted under Vietnam General Statistics Office (GSO) and Vietfin data-use terms.
