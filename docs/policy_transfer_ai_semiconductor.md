[AI DRAFT]

# Policy transfer note: from the export-competitiveness evidence to semiconductors and AI

Source analysed: Đào Hải Long, *Việt Nam nên ưu tiên đầu tư vào đâu để phát triển AI?* (9 pp., personal opinion essay, not peer-reviewed), https://hailongdao.github.io/so-bai-viet/Chien_luoc_AI_Viet_Nam.pdf, read in full 2026-12-13.
Own evidence: `web/paper.html` §6 and `data/processed/merged_hs4_ves_panel.csv` (Atlas HS92 + VES, Vietnam, 2015–2024).

## 1. Facts from our panel (verified from `merged_hs4_ves_panel.csv`)

| HS4 | Product | RCA 2015 | RCA 2024 | Export 2024 (USD bn) | PCI (norm.) 2024 | Density 2024 | COG 2024 |
|---|---|---|---|---|---|---|---|
| 8542 | Integrated circuits | 1.14 | 2.17 | 27.5 | 1.56 | 0.298 | 0 |
| 8541 | Diodes, transistors, PV cells | 0.66 | 2.70 | 6.4 | 0.58 | 0.337 | 0 |
| 8471 | Computers (AI servers enter here) | 1.47 | 3.94 | 38.1 | 1.03 | 0.263 | 0 |
| 9031 | Measuring/checking instruments | 0.19 | 0.54 | 0.69 | 1.09 | 0.164 | 0.37 |
| 8486 | Semiconductor manufacturing equipment | — not in panel — | | | | | |

COG = 0 when RCA ≥ 1 in this dataset, so 8541/8542/8471 are already "won" products. None of them appears in `ml/ml_top_predicted_candidates.csv` for the same reason.

## 2. What transfers, what does not

| Our robust finding | Transfer to chips/AI? | Why |
|---|---|---|
| Relatedness density predicts new RCA | **Partly.** Valid for adjacent *hardware* (test/measurement 9031, PCB, power electronics, packaging materials). Not valid for chip *design* or AI models | Design and AI are services/IP; HS trade data cannot observe them. RCA in 8542 measures assembly–test–packaging (ATP) throughput, not design capability |
| Product complexity (PCI) predicts gains | Yes, as a selection rule among hardware lines | 8542 PCI is high but already RCA>1; upgrading must now be *within-product* (value added per unit), which PCI does not measure |
| Regional agglomeration is robust | **Strongest transfer.** Supports the essay's "~10 centres, not hundreds of labs" and place-based clusters (Bắc Ninh–Bắc Giang–Thái Nguyên; HCMC SHTP) | Same mechanism: shared labour pools, suppliers, knowledge spillovers |
| Product-level FDI firm share insignificant | Caution against "more FDI = upgrading" by default | Our FDI share is measured at VSIC2 (26), identical for phones, chips, PCBs — too coarse to say anything specific about chip FDI |
| Regional FDI spillover positive (productivity) | Supports linkage policy (supplier programmes, engineer mobility) rather than FDI headcount targets | Association, not causal |

## 3. Essay recommendations that are compatible with our evidence

1. **Selective, not frontier, compute**: consistent with our "related diversification" logic — move to neighbouring capabilities, not leapfrog to leading-edge fabs. The essay itself says a fab needs a separate economic case.
2. **Semiconductor niches** (design, verification/test, advanced packaging, embedded AI, accelerators, power/cooling): packaging and test sit next to Vietnam's existing 8541/8542 RCA; design and verification are new capabilities the trade data cannot score.
3. **Outcome metrics over input counts** (§8 of the essay): maps directly to our point that raw ML probability lists must be filtered by COG > 0; both reject headline counts as success measures. Suggested chip KPI: domestic value added per USD of 8542 exports (TiVA / IO tables), not export value.
4. **Institutions as the binding constraint** (§9): our data cannot test this. Flag as hypothesis.

## 4. What our design cannot support

- Any claim about AI-sector competitiveness (no services, no IP, no software data).
- Causal effects of FDI or of the National AI Strategy (no policy variation in our panel).
- The essay's budget shares (45/35/20, 30/50/20) are author judgment, not estimated; we should not cite them as evidence.

## 5. Extension worth doing (thesis/paper level)

- Add 8486, 8534 (PCB), 3818 (doped wafers) and 9030/9031 to a "semiconductor supply-chain" block; compute density/COG for the not-yet-RCA links.
- Replace VSIC2 crosswalk with VSIC4 (2610 vs 2630) in VES to separate chip firms from phone assemblers; then re-test the FDI-share result.
- Use OECD TiVA domestic-VA content of exports for HS 85 as the upgrading outcome.
- For AI: services-export data (EBOPS 9 computer services) or firm-level software revenue — different dataset, different paper.

Confidence: medium on hardware transfer (direct data), low on AI transfer (no data).
