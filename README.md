# Vietnam Competitiveness Atlas (2015–2024)

*Sectoral Export Complexity, Firm-Level Foundations, and Regional Upgrading in Vietnam*

[![Deploy static web to GitHub Pages](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml/badge.svg)](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![R 4.5+ | fixest](https://img.shields.io/badge/R-4.5%2B%20%7C%20fixest-276DC3?logo=r&logoColor=white)
![License: MIT & CC BY 4.0](https://img.shields.io/badge/License-MIT%20%26%20CC%20BY%204.0-1e40af)
![Stage: Working Paper](https://img.shields.io/badge/Stage-Working%20Paper-1f2937)

| Metadata | Details |
| :--- | :--- |
| **Author** | Trương Nhật Duy — Fulbright School of Public Policy and Management (FSPPM) & University of Economics Ho Chi Minh City (UEH) |
| **Interactive Atlas** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/ |
| **Working Paper** | https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html |
| **Scope & Period** | Vietnam HS4 export basket, enterprise census, listed firms, and regional panels (2015–2024) |

> [!IMPORTANT]
> **Identification Notice:** This repository accompanies a working paper. Econometric estimates capture **conditional associations** rather than causal treatment effects; shift-share instrumental variable extensions are planned for subsequent versions.

**Contents:**
[1. Research Question](#1-research-question) ·
[2. Main Empirical Findings](#2-main-empirical-findings) ·
[3. Data & Measurement Caveats](#3-data--measurement-caveats) ·
[4. Methodology](#4-methodology) ·
[5. Replication Guide](#5-replication-guide) ·
[6. Repository Architecture](#6-repository-architecture) ·
[7. Limitations & Roadmap](#7-limitations--roadmap) ·
[8. Related Work, Citation & License](#8-related-work-citation--license)

---

## 1. Research Question

Vietnam's merchandise exports expanded to **USD 445.17 billion** in 2024, yet a substantial share remains concentrated in assembly processing with thin domestic value added. Rather than evaluating aggregate export growth, this study investigates a narrower, testable structural question:

> **Core Question:** Which products that Vietnam does *not* yet export competitively are most likely to achieve revealed comparative advantage over a three-year horizon—and which capability, firm-ownership, and agglomeration mechanisms explain that transition?

Export upgrading is operationalised as a binary transition indicator equal to $1$ if an HS4 product currently below the competitiveness threshold crosses $\text{RCA}_{p,t+3} \ge 1$ three years later, estimated across $N = 3{,}203$ product-year observations.

### Key Constructs & Notation

| Construct | Variable | Operational Definition |
| :--- | :--- | :--- |
| **Revealed Comparative Advantage** | `rca` | Balassa export specialization index; $\text{RCA}_{p,t} \ge 1$ denotes competitive export status |
| **Relatedness Density** | `density` | Proximity of candidate product $p$ to Vietnam's existing competitive export basket in the Harvard Product Space |
| **Product Complexity Index** | `normalizedPci` | Normalized eigenvector measure of productive capabilities embedded in product $p$ |
| **Complexity Outlook Gain** | `cog` | Strategic option value of acquiring product $p$ in unlocking higher-complexity adjacent products |
| **Location Quotient** | `max_lq_region` / `ln_lq` | Regional industrial concentration computed from Vietnam Enterprise Survey (VES) employment/firm shares |

---

## 2. Main Empirical Findings

Three predictors survive every econometric robustness specification, whereas two standard firm-level channels do not. Both patterns carry substantive implications for industrial policy.

### Table 1. Product-Level Export Upgrading Regressions ($N = 3{,}203$)

| Regressor | Coefficient | Clustered SE | $p$-value | Economic Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **Panel A: Predictors robust across all 5 specifications** | | | | |
| `density` (relatedness) | $+1.2849$ | $0.2977$ | $0.0001$ | A $+0.10$ rise in relatedness density increases 3-year entry probability by $\approx 12.8\text{ pp}$ (vs. $5.11\%$ base rate) |
| `normalizedPci` (complexity) | $+0.0397$ | $0.0095$ | $0.0002$ | Positive and precisely estimated, an order of magnitude smaller than relatedness |
| `max_lq_region` (agglomeration) | $+0.0474$ | $0.0159$ | $0.0049$ | Small, stable positive effect; spatial concentration complements local capability |
| **Panel B: Predictors statistically indistinguishable from zero** | | | | |
| `fdi_share` (foreign firm share) | $-0.4478$ | $0.4146$ | $0.2867$ | No direct product-level effect; likely attenuated by 2-digit concordance noise |
| `ln_prod` (log labor productivity) | $+0.0024$ | $0.0074$ | $0.7454$ | Null association conditional on capability density and fixed effects |

*Notes:* Dependent variable is $\mathbb{1}(\text{RCA}_{p,t+3} \ge 1)$ estimated on uncompetitive product-years ($\text{RCA}_{p,t} \lt 1$). All models include HS2 sector and year fixed effects (`fixest::feols`), with standard errors clustered at the HS2 level.

### Table 2. Regional Productivity Spillover Regressions ($N = 4{,}054$)

| Regressor | Coefficient | Clustered SE | $p$-value |
| :--- | :---: | :---: | :---: |
| `fdi_firm_share` | $+2.4183$ | $0.7509$ | $0.0014$ |
| `soe_firm_share` | $+2.6369$ | $1.1553$ | $0.0229$ |
| `ln_lq` (log location quotient) | $+0.6647$ | $0.2202$ | $0.0027$ |

*Notes:* Unit of observation is $\text{region} \times \text{VSIC-2 industry} \times \text{year}$. Dependent variable is log revenue per worker; within-$R^2 = 0.0688$.

**Synthesis of Micro–Macro Channels:** Foreign direct investment correlates strongly with productivity **within regions** (Table 2) but exhibits **no detectable effect on new product entry** at the HS4 level (Table 1). Two non-exclusive mechanisms explain this divergence: (i) product-level `fdi_share` is imputed via a two-digit crosswalk with a $42.16\%$ unmatched rate, inducing severe classical attenuation bias; or (ii) FDI spillovers raise local operational efficiency without broadening the underlying capability space required to diversify into new products. Because within-$R^2$ is modest ($0.0688$) and foreign investors endogenously select into higher-productivity localities, reverse causality remains an active concern.

### Table 3. Out-of-Sample ML Upgrading Candidates ($\text{COG} \gt 0$ Policy Shortlist)

Under severe class imbalance ($5.11\%$ positive transition rate), **Gradient Boosting** achieves an **ROC-AUC of $0.8383$** and a **PR-AUC of $0.2719$**. Unfiltered probability rankings are dominated by low-complexity primary commodities with negative Complexity Outlook Gain ($\text{COG} \lt 0$), such as fruit juice ($94.9\%$) and metal ores ($90.4\%$). Filtering for positive strategic spillover value ($\text{COG} \gt 0$) identifies five priority engineering and electrical candidates:

| HS4 Code | Product Description | Predicted 3-Year Upgrading Probability | Strategic Criterion |
| :---: | :--- | :---: | :---: |
| `9029` | Revolution counters, production counters & taximeters | $96.6\%$ | $\text{COG} \gt 0$ |
| `9028` | Gas, liquid, or electricity supply & production meters | $91.3\%$ | $\text{COG} \gt 0$ |
| `8536` | Electrical apparatus for switching or protecting circuits | $82.9\%$ | $\text{COG} \gt 0$ |
| `8512` | Electrical lighting or signalling equipment for vehicles | $80.7\%$ | $\text{COG} \gt 0$ |
| `8507` | Electric accumulators (batteries), including separators | $79.2\%$ | $\text{COG} \gt 0$ |

---

## 3. Data & Measurement Caveats

### Table 4. Integrated Datasets and Repository Availability

| Dataset | Unit of Observation | Observations | Period | Public in Repo |
| :--- | :--- | :---: | :---: | :---: |
| **Harvard Growth Lab Atlas** | $\text{country} \times \text{HS4} \times \text{year}$ | $161{,}531$ | 2015–2024 | Aggregates only |
| **Vietnam Enterprise Survey (VES)** | $\text{firm} \times \text{year}$ | $5{,}481{,}198$ | 2015–2024 | Aggregates only |
| **VES Regional Panel** | $\text{VSIC-2} \times \text{region} \times \text{year}$ | $4{,}059$ | 2015–2024 | **Yes** |
| **Vietfin Corporate Panel** | $\text{listed firm} \times \text{year}$ | $1{,}970$ | 2015–2024 | Aggregates only |
| **World Bank WDI / WGI** | $\text{country} \times \text{year} \times \text{indicator}$ | $777$ | 2015–2024 | **Yes** |

**Data Availability Statement:** Proprietary firm-level microdata are excluded from version control in compliance with data-use agreements. `.gitignore` blocks `data/raw_ves/`, `data/raw_vietfin/`, and all binary microdata formats (`.dta`, `.parquet`, `.duckdb`). Anonymised sectoral/regional aggregates and final model outputs are committed in `data/processed/` so all econometric and machine-learning results remain fully auditable.

### Critical Measurement Caveats

1. **Two-Digit Trade–Industry Concordance Loss ($42.16\%$ Unmatched):** Merging HS4 trade flows with VES firm statistics via `HS2 ↔ VSIC-2` leaves **$42.16\%$** of HS4 product rows unmatched. This represents the primary measurement limitation of the study and attenuates all VES-derived regressors (`fdi_share`, `ln_prod`, `max_lq_region`). Transitioning to a UNSD four-digit weighted concordance (`HS4 ↔ ISIC Rev.4 ↔ VSIC-4`) is the highest-priority methodological upgrade.
2. **Exclusion of the 2020 VES Wave:** Exactly **$99.9996\%$** of enterprise tax identifiers in the raw 2020 VES file duplicate the 2015 survey wave—a source-file replication artifact rather than an empirical panel—requiring the 2020 cross-section to be dropped prior to aggregation.

---

## 4. Methodology

### 4.1 Econometric Identification & Robustness

The baseline linear probability model is estimated via two-way fixed effects (`fixest::feols`):

$$\Pr\left(\text{RCA}_{p,t+3} \ge 1\right) = \alpha_0 + \beta_1 \text{Density}_{p,t} + \beta_2 \text{PCI}_{p,t} + \beta_3 \text{FDIShare}_{p,t} + \beta_4 \ln(\text{Prod}_{p,t}) + \beta_5 \text{LQ}^{\max}_{r,p,t} + \mu_{\text{HS2}} + \lambda_t + \varepsilon_{p,t}$$

where $\mu_{\text{HS2}}$ absorbs two-digit sector heterogeneity, $\lambda_t$ captures common annual shocks, and standard errors are clustered by HS2 chapter. Five robustness checks (`05c_robustness_econometrics.R`) test sensitivity across:
1. Baseline TWFE specification;
2. Two-way clustering ($\text{HS2} \times \text{year}$);
3. Fixed-effects conditional logit;
4. COVID-19 period exclusion; and
5. An alternative entry threshold ($\text{RCA}_{p,t+3} \ge 0.3$).

Supplementary multilevel regressions and Wald tests (`05d_vietfin_multilevel.R`) evaluate financial-ratio mechanisms on the Vietfin-matched listed-firm subsample.

### 4.2 Supervised Prediction & Unsupervised Product Typology

* **Supervised Upgrading Models (`04b_ml_upgrading.py`):** Compares three cross-validated classifiers (led by Gradient Boosting) evaluated jointly via ROC-AUC and Precision-Recall AUC to account for the $5.11\%$ positive class base rate.
* **Unsupervised Cluster Discovery (`04c_unsupervised_cluster_discovery.py`):** Applies Factor Analysis $\to$ DBSCAN outlier filtering ($39$ of $1{,}160$ products removed, $3.4\%$) $\to$ Birch hierarchical sub-clustering ($128$ subclusters) $\to$ Gaussian Mixture Model (GMM) grid scan across $k \in \{2, \dots, 10\}$ with SHAP feature attribution. Selection criteria diverge: **BIC** reaches its minimum at $k = 3$ ($8{,}074.57$), whereas **Silhouette score** peaks at $k = 4$ ($0.3382$). Both partitions are reported; $k = 3$ is selected for the baseline taxonomy under the BIC criterion.

---

## 5. Replication Guide

### 5.1 Computational Requirements

* **Python:** `3.12+` (dependencies listed in `requirements.txt`)
* **R:** `4.5+` with the `fixest` package (`install.packages("fixest")`)
* **Shell:** Windows PowerShell (`run_all.ps1`) or cross-platform POSIX shell (executing numbered scripts sequentially on macOS/Linux)

### 5.2 Local Dashboard & Paper Inspection (No Restricted Data Required)

```bash
git clone [https://github.com/truong-nhat-duy/vn-competitiveness-atlas.git](https://github.com/truong-nhat-duy/vn-competitiveness-atlas.git)
cd vn-competitiveness-atlas
python -m http.server 8080 --directory web
```

Navigate to `http://localhost:8080` for the interactive dashboard or `http://localhost:8080/paper.html` for the full working paper.

### 5.3 Full Pipeline Execution

> [!NOTE]
> **Replicating Without Raw Microdata:** End-to-end execution (`01 → 07b`) requires licensed VES microdata in `data/raw_ves/` and Vietfin extracts in `data/raw_vietfin/`. External users without raw microdata can bypass stages `02` and `03` and execute stages `04` through `07b` directly from the committed aggregates in `data/processed/`.

```powershell
# 1. Initialize Python virtual environment
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Install required R econometric dependency
Rscript -e "install.packages('fixest')"

# 3. Execute full analytical and web-bundling pipeline
.\scripts\run_all.ps1

# 4. Serve rebuilt static web application locally
python -m http.server 8080 --directory web
```

### 5.4 Pipeline Script Manifest

Each script is numbered by execution stage and writes a deterministic `.log` file alongside its output artifacts:

| Stage | Script | Function |
| :---: | :--- | :--- |
| `01` | `01_fetch_atlas_intl.py` | Retrieve HS4 bilateral export panels for 13 comparator economies from Harvard Growth Lab |
| `01b` | `01b_fetch_wdi_macro.py` | Retrieve World Bank WDI macroeconomic and WGI governance indicators |
| `02` | `02_extract_ves_agg.R` | Aggregate restricted VES microdata to $\text{VSIC-2} \times \text{region} \times \text{year}$ panels |
| `03` | `03_extract_vietfin.py` | Compute corporate financial ratios from Vietfin listed-firm statements |
| `04` | `04_merge_and_metrics.py` | Construct unified $\text{HS4} \times \text{VES}$ panel; compute $\text{RCA}$, $\text{PCI}$, $\text{Density}$, $\text{COG}$, and $\text{LQ}$ |
| `04b` | `04b_ml_upgrading.py` | Train and cross-validate supervised 3-year upgrading classifiers |
| `04c` | `04c_unsupervised_cluster_discovery.py` | Execute Factor Analysis, DBSCAN, Birch, GMM model scan, and SHAP attribution |
| `05` | `05_econometrics.R` | Estimate baseline product-level and regional TWFE specifications |
| `05b` | `05b_export_paper_assets.py` | Generate publication-ready LaTeX tables and analytical figures |
| `05c` | `05c_robustness_econometrics.R` | Estimate the five econometric robustness specifications |
| `05d` | `05d_vietfin_multilevel.R` | Estimate Vietfin-matched subsample regressions and financial-ratio Wald tests |
| `06` | `06_build_web_data.py` | Serialize processed analytical outputs into `web/data/atlas_bundle.json` |
| `07` | `07_build_vn_geo.py` | Construct GADM 4.1 GeoJSON boundaries (63 provinces, 6 regions, 4 KEZs; pre-NQ 202/2025/QH15) |
| `07b` | `07b_extract_osm.py` | Extract OpenStreetMap transport and industrial layers from Geofabrik PBF into `web/data/geo/` |

### 5.5 Spatial Layers & Administrative Boundary Note

The interactive map renders GeoJSON layers stored in `web/data/geo/`: `vn_provinces.geojson` ($63$ GADM provinces), `vn_regions6.geojson` ($6$ socio-economic regions shaded by VES enterprise counts), `vn_kez.geojson` ($4$ Key Economic Zones), and `osm_*.geojson` (motorways, railways, industrial land use, and airports). GADM and OSM geometries provide cartographic context rather than official statistical boundaries; GADM 4.1 reflects Vietnam's **pre-Resolution 202/2025/QH15** 63-province structure rather than the 34 current administrative units.

### 5.6 Quantitative Auditability (`numbers_registry.csv`)

Every numerical estimate cited in the working paper and interactive dashboard is indexed in [`numbers_registry.csv`](numbers_registry.csv) with its exact value, measurement unit, generating script/output path, and timestamp. Any statistic can be audited by querying its `id` in the registry; figures absent from the registry should be treated as unverified.

---

## 6. Repository Architecture

```text
vn-competitiveness-atlas/
├── .github/workflows/
│   └── pages.yml                 # Automated static deployment to GitHub Pages
├── config/                       # Comparator country list & HS2↔VSIC-2 concordance tables
├── scripts/                      # Numbered replication pipeline (01 → 07b) & run_all.ps1
├── data/
│   ├── raw_public/               # Cached public API pulls (Harvard Atlas, World Bank WDI/WGI)
│   └── processed/                # Anonymised aggregates, regression outputs & execution logs
│       ├── econometrics/         # TWFE & robustness coefficient tables
│       └── ml/                   # Classifier evaluation metrics, SHAP values & cluster profiles
├── web/                          # Static dashboard & paper hosted on GitHub Pages
│   ├── index.html                # Interactive Vietnam Competitiveness Atlas dashboard
│   ├── paper.html                # Full HTML working paper
│   ├── data/                     # atlas_bundle.json & geo/*.geojson cartographic layers
│   └── assets/                   # Analytical figures and presentational illustrations
├── CITATION.cff                  # Machine-readable academic citation metadata
├── LICENSE                       # Dual license (MIT for code; CC BY 4.0 for paper & aggregates)
├── LITERATURE_REVIEW.md          # Annotated theoretical & empirical bibliography
├── PROJECT_PROPOSAL.md           # Initial research design and pre-analysis plan
├── numbers_registry.csv          # Master audit ledger mapping every reported figure → source file
└── requirements.txt              # Pinned Python package dependencies
```

---

## 7. Limitations & Roadmap

A comprehensive discussion of methodological limitations appears in [Section 7 of the working paper](https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html#limits):

* **Absence of Causal Identification:** TWFE coefficients represent conditional associations; shift-share instrumental variables are planned to isolate exogenous FDI and agglomeration shocks.
* **Two-Digit Concordance Attenuation:** Mapping `HS2 ↔ VSIC-2` discards $42.16\%$ of HS4 observations and introduces measurement error into firm-derived regressors.
* **Modest Regional Explanatory Power:** Within-$R^2 = 0.0688$ in the regional productivity specification alongside potential endogenous location selection by foreign firms.
* **Survey, Imbalance & Taxonomy Constraints:** Exclusion of the defective 2020 VES wave, severe class imbalance ($5.11\%$ positive transitions), and model-selection divergence between BIC ($k = 3$) and Silhouette ($k = 4$).
* **Visual Attribution:** Illustrative graphics in the dashboard and working paper are AI-generated (Gemini), explicitly labelled, and carry no empirical data.

### Planned Extensions

- [ ] Upgrade trade–enterprise concordance to UNSD four-digit weighted `HS4 ↔ ISIC Rev.4 ↔ VSIC-4`
- [ ] Implement shift-share IV specifications for causal identification of FDI and regional spillovers
- [ ] Add post-Resolution 202/2025/QH15 (34-unit) administrative boundary GeoJSON layers

---

## 8. Related Work, Citation & License

### Related Projects & Data Sources

* [Harvard Growth Lab Atlas](https://growthlab.app/) · [Growth Lab API Documentation](https://github.com/harvard-growth-lab/api-docs)
* [Vietfin Analytics](https://github.com/truong-nhat-duy/vietfin-analytics)
* [VAT Reduction Impact, Post-COVID Vietnam (VES)](https://truong-nhat-duy.github.io/vat-reduction-impact-post-covid19-vietnam-web/)

### How to Cite

> Trương, Nhật Duy (2026). *Vietnam Competitiveness Atlas (2015–2024): Sectoral Export Complexity, Firm-Level Foundations, and Regional Upgrading in Vietnam*. Working Paper, Fulbright School of Public Policy and Management (FSPPM) & University of Economics Ho Chi Minh City (UEH). https://github.com/truong-nhat-duy/vn-competitiveness-atlas

```bibtex
@techreport{truong2026vncompetitiveness,
  author      = {Trương, Nhật Duy},
  title       = {Vietnam Competitiveness Atlas (2015--2024): Sectoral Export Complexity, Firm-Level Foundations, and Regional Upgrading in Vietnam},
  year        = {2026},
  institution = {Fulbright School of Public Policy and Management (FSPPM) \& University of Economics Ho Chi Minh City (UEH)},
  type        = {Working Paper},
  url         = {[https://github.com/truong-nhat-duy/vn-competitiveness-atlas](https://github.com/truong-nhat-duy/vn-competitiveness-atlas)}
}
```

### License

This repository uses a dual license (see [`LICENSE`](LICENSE) for full terms):
* **Source Code (`scripts/`, web application, workflows, configuration):** [MIT License](https://opensource.org/licenses/MIT)
* **Working Paper, Documentation, Figures & Anonymised Aggregates (`paper.html`, `data/processed/`, `web/data/`):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
