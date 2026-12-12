# Vietnam Competitiveness Atlas (2015–2024)

**Sectoral Export Complexity, Firm-Level Foundations, and Regional Upgrading in Vietnam**

[![Deploy static web to GitHub Pages](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml/badge.svg)](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml)

Interactive Dashboard: **[https://truong-nhat-duy.github.io/vn-competitiveness-atlas/](https://truong-nhat-duy.github.io/vn-competitiveness-atlas/)**  
Detailed Research Design & Econometric Specification: **[PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md)**

---

## 1. Abstract & Research Motivation

Vietnam's rapid export expansion over the past decade has been heavily anchored in assembly-intensive electronics and foreign-invested (FDI) enclaves, raising a central structural policy question: *how can Vietnam transition from factor-driven assembly toward higher domestic value added, deeper Global Value Chain (GVC) integration, and smart regional specialization?*

Single-source datasets cannot answer this question alone. Macro trade statistics capture revealed export performance but obscure domestic vs. FDI ownership and firm-level financial constraints; conversely, domestic firm censuses and corporate filings lack international product-space benchmarks. This project integrates three complementary datasets under an unified **Regional Development & Economic Complexity** framework (Fulbright MPP 545):

1. **International Trade & Product Space (2015–2024):** Harvard Growth Lab Atlas of Economic Complexity (HS92, 4-digit) across 13 comparator economies (**161,531** country–product–year observations) plus World Bank WITS MFN tariff schedules (2023).
2. **National Firm Census (2018–2024):** Vietnam Enterprise Survey (**VES**, General Statistics Office), covering **5,471,929** firm-years and **1,551,475** unique firms (2020 excluded due to a 99.9996% tax-ID duplication with the 2015 survey file), mapped to 6 socio-economic regions, 4 Key Economic Zones (KEZ), and the 34 post-2025 provincial units (Resolution 202/2025/QH15).
3. **Listed Corporate Financial Intelligence:** **Vietfin** (`vietfin.duckdb` & Parquet financial statements) covering listed domestic enterprises across **HOSE, HNX, and UPCOM**.

> **Data Confidentiality Notice:** Raw firm-level microdata from VES (`.dta`, `.rds`) and local financial databases (`.duckdb`, `.parquet`) are strictly excluded via `.gitignore`. Only public trade benchmarks, anonymized industry × region × year aggregates, and summary econometric outputs are stored in this repository.

---

## 2. Theoretical Framework

The empirical design synthesizes five pillars from the regional development and international trade literature:

- **Microeconomics of Competitiveness & Industrial Clusters** (*Porter, 1990, 1998, 2008*; *Vũ Thành Tự Anh, FSPPM*): Competitiveness is defined as productivity—value added per unit of labor and capital—shaped across three layers: factor endowments, subnational business environment, and firm/cluster sophistication.
- **Economic Complexity & The Product Space** (*Hausmann & Hidalgo, 2011, 2014*): Quantifies latent productive capabilities via Revealed Comparative Advantage (`RCA`), Product Complexity Index (`PCI`), capability distance (`Distance`), and Complexity Outlook Gain (`COG`).
- **Global Value Chain (GVC) Governance & Upgrading** (*Gereffi, Humphrey, & Sturgeon, 2005*; *World Bank WDR 2020*): Separates FDI-led export volume from domestic firm participation and financial capacity.
- **Spatial Economics, Agglomeration & Smart Specialization** (*World Bank WDR 2009*; *Boschma & Frenken, 2011*): Measures spatial concentration via Location Quotients (`LQ`) and evaluates place-based industrial policies.
- **Growth Diagnostics** (*Hausmann, Rodrik, & Velasco, 2005*): Identifies binding constraints in logistics, skilled labor, capital structure, and tariff barriers.

---

## 3. Summary of Verified Findings

### 3.1 Structural Shift in Vietnam's Export Capabilities (2015–2024)
Using Principal Component Analysis (PCA) and Gaussian Mixture Modeling (GMM) on `log_export`, `exportRca`, `log_gms`, `distance`, `cog`, and `normalizedPci` from the Harvard Atlas (`02. Trade_project`), Vietnam's HS4 export basket divides into four capability clusters:

| Capability Cluster | Products (2015 → 2024) | Export Share (2015 → 2024) | Representative HS4 Industries |
|---|---:|---:|---|
| **A — Strong Advantage** (`RCA >> 1`) | 74 → 43 | **43.65% → 29.69%** | Radio/TV transmission apparatus (8525), computer parts (8473), telecoms (8517), footwear (6404, 6403), rice (1006) |
| **B — Moderate / Expanding** | 289 → 359 | **45.52% → 58.67%** | Automatic data processing machines (8471), integrated circuits (8542), furniture (9403), insulated wire/cable (8544) |
| **C — Complex, Non-Advantaged** (`RCA < 1`) | 446 → 418 | **8.17% → 11.40%** | Measuring instruments (9031), electric batteries (8507), pumps/compressors (8414), valves (8481), steel fasteners (7318) |
| **D — Minimal / Non-Exported** | 368 → 340 | **2.65% → 0.24%** | Specialized capital goods and restricted raw minerals |

### 3.2 Top Priority Upgrading Candidates (Cluster C)
Ranking Cluster C products with `RCA` in `[0.5, 1.0)` and latest exports `≥ USD 50M` by an equal-weighted composite percentile of **Complexity Outlook Gain (`COG`)** and **Global Demand Growth (`world_cagr`, 2015–2024)** highlights immediate industrial upgrading targets:

| HS4 | Product Description | VN Exports ($M) | RCA | COG | World CAGR | Composite Score |
|---|---|---:|---:|---:|---:|---:|
| **9031** | Measuring & checking instruments | 693.2 | 0.543 | 0.366 | 6.78% | **0.930** |
| **8507** | Electric storage batteries | 2,405.5 | 0.843 | 0.311 | 15.81% | **0.919** |
| **9025** | Hydrometers & precision gauges | 134.7 | 0.759 | 0.308 | 7.14% | **0.895** |
| **9021** | Orthopedic & medical appliances | 977.5 | 0.617 | 0.325 | 5.33% | **0.872** |
| **7318** | Iron/steel screws, bolts & fasteners | 478.8 | 0.540 | **0.503** | 4.07% | **0.843** |

### 3.3 International Benchmarking, Regional Agglomeration & Econometrics
- **International Benchmarks (`intl_country_year_benchmarks.csv`):** Computed across **13 economies** (Vietnam, Thailand, Malaysia, Indonesia, Philippines, Singapore, China, South Korea, Japan, India, USA, Germany, Mexico) for 2015–2024 (`130` country-year rows).
- **Regional VES Aggregation & Econometric Models (`02_extract_ves_agg.R`, `05_econometrics.R`):** `[Pending re-execution of updated 02_extract_ves_agg.R on VES_est_2018_2024.rds and 05_econometrics.R to populate regional LQ, FDI spillover, and product-space diversification estimates]`.

---

## 4. Repository Structure & Reproducibility

```text
vn_competitiveness_atlas/
├── .github/workflows/pages.yml         # Automated GitHub Pages deployment from /web
├── config/
│   ├── countries.yaml                  # 13 comparator economies (Target, ASEAN-5, Asia-4, Global-3)
│   └── crosswalk_hs2_vsic2.csv         # HS 2-digit <-> VSIC-2 <-> ICB sector concordance
├── scripts/
│   ├── 01_fetch_atlas_intl.py          # Fetch Harvard Atlas HS4 (2015–2024) via GraphQL
│   ├── 02_extract_ves_agg.R            # Anonymized VES aggregation by VSIC-2 x Region x Year
│   ├── 03_extract_vietfin.py           # Extract listed firm universe & ratios from Vietfin DuckDB
│   ├── 04_merge_and_metrics.py         # Compute international benchmarks, LQ, and merged panel
│   ├── 05_econometrics.R               # Estimate TWFE diversification & spillover models (fixest)
│   ├── 06_build_web_data.py            # Export lightweight JSON bundle for the web dashboard
│   └── run_all.ps1                     # End-to-end Windows PowerShell orchestrator
├── data/
│   ├── raw_public/                     # Public API logs & HS4 nomenclature (Parquet excluded)
│   └── processed/                      # Clean aggregated CSVs & econometric tables
├── web/                                # Static interactive dashboard (HTML/CSS/JS + ECharts)
├── PROJECT_PROPOSAL.md                 # Full research proposal & identification strategy
└── README.md
```

### Replication Instructions (Windows PowerShell)
Requires **Python 3.11+** (`duckdb`, `pandas`, `pyarrow`, `pyyaml`, `requests`) and **R 4.5.2** (`data.table`, `fixest`).

```powershell
.\scripts\run_all.ps1
```

To preview the interactive dashboard locally:
```powershell
python -m http.server 8080 --directory web
```

---

## 5. Methodological Caveats & Limitations
1. **Industry Concordance:** The current pipeline links trade and firm data at the 2-digit level (`HS2 ↔ VSIC-2`) to maximize coverage; future iterations will incorporate a weighted 4-digit UNSD (`HS4 ↔ ISIC Rev.4 ↔ VSIC-4`) concordance.
2. **Causal Identification:** Two-way fixed-effects regressions in `05_econometrics.R` identify conditional associations rather than pure causal effects; extending to shift-share instrumental variables (world demand shocks) is outlined in [PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md).

## References
- Boschma, R., & Frenken, K. (2011). Technological relatedness and regional branching. *Beyond Territory*, 64–81.
- Gereffi, G., Humphrey, J., & Sturgeon, T. (2005). The governance of global value chains. *Review of International Political Economy*, 12(1), 78–104.
- Hausmann, R., Rodrik, D., & Velasco, A. (2005). *Growth Diagnostics*. Harvard Kennedy School.
- Porter, M. E. (1990, 2008). *The Competitive Advantage of Nations*; *On Competition*. Harvard Business School Press.
- World Bank (2009, 2020, 2024). *World Development Report 2009 (Reshaping Economic Geography)*; *WDR 2020 (Global Value Chains)*; *Viet Nam 2045: Trading Up in a Changing World*.
