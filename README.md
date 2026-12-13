# Vietnam Competitiveness Atlas (2015–2024)

**Sectoral Export Complexity, Firm-Level Foundations, and Regional Upgrading in Vietnam**

[![Deploy static web to GitHub Pages](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml/badge.svg)](https://github.com/truong-nhat-duy/vn-competitiveness-atlas/actions/workflows/pages.yml)

Interactive Dashboard: **[https://truong-nhat-duy.github.io/vn-competitiveness-atlas/](https://truong-nhat-duy.github.io/vn-competitiveness-atlas/)**  
Full Academic Paper: **[https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html](https://truong-nhat-duy.github.io/vn-competitiveness-atlas/paper.html)**  

<sub>Tài liệu công bố trên GitHub Pages: `paper.html` là trang Toàn văn bài báo; trực tiếp dashboard tại `/web/index.html` (trang gốc `/`) để nội dung đọc được trên GitHub.</sub>
Detailed Research Design & Econometric Specification: **[PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md)**  
Literature Review & Theoretical Synthesis: **[LITERATURE_REVIEW.md](LITERATURE_REVIEW.md)**

---

## 1. Abstract & Research Motivation

Vietnam's rapid export expansion over the past decade has been heavily anchored in assembly-intensive electronics and foreign-invested (FDI) enclaves, raising a central structural policy question: *how can Vietnam transition from factor-driven assembly toward higher domestic value added, deeper Global Value Chain (GVC) integration, and smart regional specialization?*

Single-source datasets cannot answer this question alone. Macro trade statistics capture revealed export performance but obscure domestic vs. FDI ownership and firm-level financial constraints; conversely, domestic firm censuses and corporate filings lack international product-space benchmarks. This project integrates three complementary datasets under an unified **Regional Development & Economic Complexity** framework (Fulbright MPP 545):

1. **International Trade & Product Space (2015–2024):** Harvard Growth Lab Atlas of Economic Complexity (HS92, 4-digit) across 13 comparator economies (**161,531** country–product–year observations) plus World Bank WITS MFN tariff schedules (2023).
2. **National Firm Census (2018–2024):** Vietnam Enterprise Survey (**VES**, General Statistics Office), covering **5,471,929** firm-years and **1,551,475** unique firms (2020 excluded due to a 99.9996% tax-ID duplication with the 2015 survey file), mapped to 6 socio-economic regions, 4 Key Economic Zones (KEZ), and the 34 post-2025 provincial units (Resolution 202/2025/QH15).
3. **Listed Corporate Financial Intelligence:** **Vietfin** (`vietfin.duckdb` & Parquet financial statements) covering listed domestic enterprises across **HOSE, HNX, and UPCOM**.

> **Data Confidentiality Notice:** Raw firm-level microdata from VES (`.dta`, `.rds`) and local financial databases (`.duckdb`, `.parquet`) are strictly excluded via `.gitignore`. Only public trade benchmarks, anonymized industry × region × year aggregates, and summary econometric outputs are stored in this repository.

---

## 2. Institutional, Legal, and Geopolitical Context

### 2.1 Vietnam's Institutional & Legal Framework
- **Subnational Administrative Restructuring:** **Resolution 202/2025/QH15** (effective June 12, 2025) consolidates Vietnam's 63 provinces/municipalities into **34 provincial-level units**, reshaping regional planning, fiscal transfers, and Key Economic Zone (KEZ) governance.
- **Industrial & Enterprise Policy:** **Resolution 29-NQ/TW** on industrialization and modernization to 2030; **Decision 1018/QĐ-TTg** (Semiconductor Industry Development Strategy to 2030, Vision 2050); **Law on Support for SMEs (04/2017/QH14)**; and temporary **VAT reductions (10% → 8% under Decrees 15/2022, 44/2023, and 94/2023)** examined in the companion UEH thesis.
- **Energy & Green Transition:** **Power Development Plan VIII (PDP8, Decision 500/QĐ-TTg)** and the **Just Energy Transition Partnership (JETP)** govern grid decarbonization and industrial power reliability.
- **Trade Integration:** Membership in **CPTPP, EVFTA, UKVFTA, and RCEP** lowers partner tariffs but imposes strict **Rules of Origin (ROO)**—turning domestic supply-chain depth into a binding condition for tariff preferences.

### 2.2 Global Geopolitics, Tariffs, and Energy Dynamics
- **Geopolitical Realignment (*China+1* & Friend-Shoring):** US–China trade tensions have accelerated assembly relocation into Vietnam (reflected in Group B's surge from **45.52% to 58.67%** of exports), while simultaneously exposing Vietnam to **US anti-circumvention/anti-dumping scrutiny** and reciprocal tariff risks on transshipped goods.
- **Carbon Border & Green Trade Rules:** The **EU Carbon Border Adjustment Mechanism (CBAM)** directly affects energy-intensive exports such as flat-rolled steel (`HS 7208, 7210`) and aluminum (`HS 7616`), while global electrification drives **+15.81% annual world export growth** in electric storage batteries (`HS 8507`).
- **Energy Security Constraints:** Global industrial competitiveness increasingly hinges on clean, reliable baseload electricity and renewable PPA access (*DPPA*) for multinational electronics and semiconductor investors.

---

## 3. Theoretical Framework

The empirical design synthesizes five pillars from the regional development and international trade literature:

- **Microeconomics of Competitiveness & Industrial Clusters** (*Porter, 1990, 1998, 2008*; *Vũ Thành Tự Anh, FSPPM*): Competitiveness is defined as productivity—value added per unit of labor and capital—shaped across three layers: factor endowments, subnational business environment, and firm/cluster sophistication.
- **Economic Complexity & The Product Space** (*Hausmann & Hidalgo, 2011, 2014*): Quantifies latent productive capabilities via Revealed Comparative Advantage (`RCA`), Product Complexity Index (`PCI`), capability distance (`Distance`), and Complexity Outlook Gain (`COG`).
- **Global Value Chain (GVC) Governance & Upgrading** (*Gereffi, Humphrey, & Sturgeon, 2005*; *World Bank WDR 2020*): Separates FDI-led export volume from domestic firm participation and financial capacity.
- **Spatial Economics, Agglomeration & Smart Specialization** (*World Bank WDR 2009*; *Boschma & Frenken, 2011*): Measures spatial concentration via Location Quotients (`LQ`) and evaluates place-based industrial policies.
- **Growth Diagnostics** (*Hausmann, Rodrik, & Velasco, 2005*): Identifies binding constraints in logistics, skilled labor, capital structure, and tariff barriers.

---

## 3. Summary of Verified Findings

### 3.1 Structural Shift in Vietnam's Export Capabilities (2015–2024)
Using Factor Analysis, DBSCAN outlier filtering (`39` outliers, `3.4%`), Birch (`128` subclusters), Gaussian Mixture Modeling (`k = 3` minimum BIC `8,074.57`, `k = 4` max Silhouette `0.3382`), and SHAP (`cog` top driver at `0.1633`) on `log_export`, `exportRca`, `log_gms`, `distance`, `cog`, and `normalizedPci` from the Harvard Atlas (`02. Trade_project`), Vietnam's HS4 export basket divides into four capability clusters:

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
- **Regional VES Aggregation & Econometric Models (`02_extract_ves_agg.R`, `05_econometrics.R`, `05c_robustness_econometrics.R`):** On `N = 2,041` non-RCA HS4 observations (HS2 + Year FE), `density` (`+0.9167`, `p = 0.0065`) and `normalizedPci` (`+0.0367`, `p = 0.0073`) show robust positive conditional associations with reaching `RCA >= 1` in 3 years across all 5 specifications (including 2-way cluster, FE Logit, excluding 2020–2021, and `RCA >= 0.3`). `fdi_share` (`-1.2533`, `p = 0.0586`) and `max_lq_region` (`+0.0658`, `p = 0.0229`) are suggestive in the full sample but lose significance when excluding COVID-19 years (`2020–2021`). In the VES regional model (`N = 3,040`), `ln_lq` (`+0.4144`, `SE = 0.2654`, `p = 0.1191`) is statistically insignificant (`MDE ≈ 0.74` log points at 80% power). Gradient Boosting (`ROC-AUC = 0.8394`) highlights Group C upgrading candidates when filtered by `COG > 0` (`HS 9029, 9028, 8536, 8202, 8512, 8507`). All frozen figures are indexed in `numbers_registry.csv`.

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

## 5. Conclusions, Policy Implications, and Limitations

### 5.1 Conclusions & Policy Recommendations
1. **From Assembly Volume to Domestic Value Added (GVC Upgrading):** Vietnam's export structure shifted from traditional Group A staples (**43.65% → 29.69%**) toward Group B electronics/machinery (**45.52% → 58.67%**). To avoid an *assembly trap*, industrial incentives should shift from pure FDI attraction toward **domestic supplier linkage mandates** and targeted R&D co-financing for Group C upgrading candidates (`HS 9031`, `8507`, `8414`, `7318`).
2. **Place-Based Industrial Specialization (34 Provincial Units & 4 KEZs):** Under Resolution 202/2025/QH15, **Northern KEZ** (Hanoi–Hai Phong–Bac Ninh–Thai Nguyen) should anchor electronics, precision mechanics, and semiconductor packaging; **Southern KEZ** (HCMC–Dong Nai–Binh Duong–BR-VT) should upgrade from footwear/plastics toward industrial equipment and port-linked logistics; **Central** and **Mekong KEZs** should specialize in deep agro-aquaculture processing and clean-energy coastal clusters.
3. **Financial & Energy Readiness for Domestic Firms:** Vietfin and VES evidence indicates that domestic private firms face tighter leverage and liquidity constraints than FDI peers. Policy priorities include **credit guarantees for Tier-1/Tier-2 suppliers**, accelerating **DPPA/PDP8 clean power**, and supporting **CBAM carbon accounting** for steel, aluminum, and plastics exporters.

### 5.2 Methodological Caveats & Limitations
1. **Industry Concordance:** The current pipeline links trade and firm data at the 2-digit level (`HS2 ↔ VSIC-2`) to maximize coverage; future iterations will incorporate a weighted 4-digit UNSD (`HS4 ↔ ISIC Rev.4 ↔ VSIC-4`) concordance.
2. **Causal Identification:** Two-way fixed-effects regressions in `05_econometrics.R` identify conditional associations rather than pure causal effects; extending to shift-share instrumental variables (world demand shocks) is outlined in [PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md).
3. **VES Microdata Coverage:** Year 2020 is excluded due to a 99.9996% tax-ID duplication in the source file; furthermore, VES lacks customs-level domestic value-added (DVA) decomposition per HS4 product.
4. **GIS Spatial Layer:** Interactive GIS maps in `web/` visualize comparator economies and major industrial cluster hubs; full district-level polygon choropleths will be added once subnational VES aggregates are finalized.

## References & Related Repositories
- Boschma, R., & Frenken, K. (2011). Technological relatedness and regional branching. *Beyond Territory*, 64–81.
- Gereffi, G., Humphrey, J., & Sturgeon, T. (2005). The governance of global value chains. *Review of International Political Economy*, 12(1), 78–104. DOI: [10.1080/09692290500049805](https://doi.org/10.1080/09692290500049805)
- Hausmann, R., Rodrik, D., & Velasco, A. (2005). *Growth Diagnostics*. Harvard Kennedy School.
- Porter, M. E. (1990, 2008). *The Competitive Advantage of Nations*; *On Competition*. Harvard Business School Press.
- World Bank (2009, 2020, 2024). *WDR 2009: Reshaping Economic Geography*; *WDR 2020: Trading for Development in the Age of Global Value Chains*; *Viet Nam 2045: Trading Up in a Changing World*.

### Data Sources & Companion GitHub Projects
- **Harvard Growth Lab — Atlas of Economic Complexity:** [https://growthlab.app/](https://growthlab.app/) | API Docs: [https://github.com/harvard-growth-lab/api-docs](https://github.com/harvard-growth-lab/api-docs)
- **Vietfin Corporate Financial Analytics:** [https://github.com/truong-nhat-duy/vietfin-analytics](https://github.com/truong-nhat-duy/vietfin-analytics)
- **VAT Reduction Impact on Vietnamese Enterprises (VES 2018–2024):** [https://github.com/truong-nhat-duy/vat-reduction-impact-post-covid19-vietnam](https://github.com/truong-nhat-duy/vat-reduction-impact-post-covid19-vietnam)
