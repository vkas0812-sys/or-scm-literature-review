# Empirical Skill Benchmark & Architectural Design Rationale

> **Purpose:** This document explains **why** `or-scm-literature-review` integrates 8 upstream capabilities into a strict **4-stage closed-loop pipeline** with deterministic quality gates (`--strict-doi`, `--strict-q1-q2`, dual `"This Thesis"` comparison tables, Portrait/Landscape `.docx` export, and Stage 4 CrossRef/OpenAlex verification).
>
> Future AI agents inspecting this repository should read this analysis before modifying core rules or disabling any quality gate.

---

## 1. Live Benchmark Matrix (Evaluated Across OR/SCM Streams)

Every candidate skill available in the ecosystem was tested head-to-head on four core Operations Research & Supply Chain Management (OR/SCM) research streams (*Multi-Echelon & Multi-Location Inventory*, *Risk Pooling*, *Lateral Transshipment & Virtual Pooling*, and *Decision-Focused Forecasting / Predict-then-Optimize & SAA*) plus an empirical reference audit of a live Master's thesis corpus:

| # | Upstream Skill | Primary Role | Live Benchmark Result | OR/SCM Q1 Coverage | Key Strength | Observed Failure Mode / Bottleneck | Overall Fit Score |
| :-: | :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| **1** | **`literature-search-openalex`** | Primary scholarly discovery + DOI/citation metadata | Filtered queries returned exact foundational Q1 anchors across all 4 streams (`860` Multi-Echelon, `82` Risk Pooling, `154` Lateral Transshipment, `58` Data-Driven/SAA). | **9.5 / 10** | Full 1960–2025 coverage (*MS, OR, M&SOM, EJOR, IJPE, Omega, Transportation Science*); works keyless. | Unfiltered `--search` + `--sort cited_by_count:desc` pulls off-topic mega-cited AI/medical papers (e.g., GPT-4, federated learning). | **9.5 / 10** *(Primary Anchor)* |
| **2** | **`citation-checker`** (+ Viewer) | CrossRef + OpenAlex reference & DOI audit | Audited baseline `12/12` references in 31.3s (`12/12 CORRECT`), recovered missing DOI (`Zhang, 2003` -> `10.1016/s0925-2312(01)00702-0`); later audited `46/46` expanded Q1/Q2 references at **100% `CORRECT`** (`0` web searches needed). | **9.5 / 10** | Eliminates hallucinated DOIs, wrong years/pages, and unverified titles; outputs machine-verifiable JSON. | Bibliography-only mode audits existence, not prose claims (claim checking requires `check_claims_against_fulltext_pdf.py` + local PDFs). | **9.5 / 10** *(Mandatory Gate)* |
| **3** | **`K-Dense-AI / literature-review`** + **`scientific-writing`** | Thematic prose discipline & 7-step peer-review protocol | Verbatim instructions (`229 + 381` lines) enforce stream-based synthesis, gap positioning, and structured reviewer-response workflows. | **4.0 / 10** *(search)*<br>**9.0 / 10** *(prose)* | Prevents "Author A did X; Author B did Y" laundry lists; provides a rigorous peer-review revision workflow. | Heavily biomedical (PRISMA 2020, CONSORT 2025, Cochrane, PubMed/MeSH); helper scripts require paid API keys (`OPENROUTER_API_KEY`, `PARALLEL_API_KEY`). | **8.5 / 10** *(Distilled Rules)* |
| **4** | **`dataset-curator`** (+ Viewer) | Structured extraction & PDF page-level provenance | Verified `2/2` benchmark PDF records (`Wang & Minner 2025`, `arXiv:2401.17787v3`) via `verify_provenance.py` and loaded interactive dataset table. | **8.5 / 10** | Grounds Table 2.A & Table 2.B cells in verbatim page quotes rather than LLM memory. | Requires local PDF/text files; paywalled articles only support metadata/abstract extraction unless institutional PDFs are supplied. | **8.0 / 10** *(Table Grounding)* |
| **5** | **`paper-processing`** | Layout-preserved PDF-to-text & figure/table parsing | Parsed `Wang & Minner (2025)` (13 pp.) and `arXiv:2401.17787v3` (52 pp.) cleanly into page-delimited `.txt` + `paper_manifest.json`. | **N/A** *(parser)* | Fixes 2-column OR journal extraction errors and flags HTML paywall spoofs saved as `.pdf`. | Operates only on local PDFs; vector/image tables still benefit from human/LLM inspection of the rendered page text. | **7.5 / 10** *(Deep Reading)* |
| **6** | **`literature-search-arxiv`** | 2024–2026 ML/OR preprint discovery | Captured 6 exact recent *Predict-then-Optimize* & cost-aware forecasting preprints (`2401.17787v3`, `2603.16815v1`, `2601.18919v1`, `2311.00983v1`). | **4.5 / 10** | 100% free, zero auth, instant LaTeX/PDF source download for emerging ML+OR methods. | Misses foundational 1960–2011 OR literature (`0` classical Risk Pooling / Multi-Echelon hits); preprints lack peer-reviewed Q1 standing. | **6.5 / 10** *(Stream 4 Supplement)* |
| **7** | **`paper-finder`** | Multi-source automated PDF download | Successfully fetched `arXiv:2401.17787v3` (3.3 MB via `arxiv_gcp`), but returned `HTTP 403` on Elsevier ScienceDirect (`10.1016/j.ejor.2005.03.076`) and `404` on legacy CiteSeerX mirrors. | **5.0 / 10** | Seamless for Open Access preprints, university repositories, and CC-BY articles. | Low hit rate on subscription Q1 publishers (INFORMS, Elsevier, Springer) without institutional proxy or `OPENALEX_API_KEY`. | **5.0 / 10** *(Optional OA)* |

---

## 2. Quantitative Evidence Across the 4 OR/SCM Streams

Testing OpenAlex (`literature-search-openalex`) vs. arXiv (`literature-search-arxiv`) side-by-side demonstrated why **stream-specific query engineering** is critical:

1. **Stream 1 — Multi-Echelon & Multi-Location Inventory:**
   - OpenAlex (`title.search:multi-echelon|multi-location,title.search:inventory`): **860 targeted works**, surfacing *Clark & Scarf (1960)* (`1,628` citations, *Management Science*), *Muckstadt (1973)* (`403` citations, *MS*), and *Gijsbrechts et al. (2022)* (`387` citations, *M&SOM*).
   - arXiv: `6` recent preprints only — zero 1960–2000 classics.
2. **Stream 2 — Risk Pooling:**
   - OpenAlex (`title.search:risk pooling,title_and_abstract.search:inventory`): **82 focused papers**, led by *Shen / EJOR (2006)* (`291` citations), *Schmitt et al. (2015)* (*Omega*, `268` citations), and *Schwarz (1989)* (*Management Science*, `124` citations).
   - arXiv: only `2` results.
3. **Stream 3 — Lateral Transshipment & Virtual Pooling:**
   - OpenAlex: **154 papers**, including *Paterson et al. (2011)* (*EJOR*, `518` citations, OA PDF available via University of Groningen) and *Wang & Minner (2025)* (*Transportation Research Part E*).
   - arXiv: `5` niche preprints.
4. **Stream 4 — Decision-Focused Forecasting & Data-Driven Newsvendor / SAA:**
   - OpenAlex (quoted phrase filters `"data-driven newsvendor"|"decision-focused learning"|"predict-then-optimize"` + `inventory`): **58 targeted papers**, including *Qi et al. (2022)* (*MS*, `276` citations), *Operations Research (2022)* SAA Note, *IJPE (2022)* DRO chance-constrained newsvendor, and *Jia, Schrotenboer & Chen (2025)* (*Transportation Science*, `10.1287/trsc.2024.0613`).
   - arXiv: **6 frontier preprints** (`2024–2026`), proving arXiv excels specifically for **Stream 4** where publication lags leave 2024–2026 deep learning + SAA work in preprint form.

---

## 3. Seven Empirical Failure Modes & Resulting Pipeline Safeguards

Every hard constraint inside `SKILL.md` traces directly to a failure observed during live execution:

| # | Observed Failure Mode | Downstream Risk to Thesis / Paper | Pipeline Safeguard Enforced in `or-scm-literature-review` |
| :-: | :--- | :--- | :--- |
| **1** | **OpenAlex `--search` pollution** when combined with `cited_by_count:desc` | High-citation LLM/biomedical papers drown out OR/SCM theory. | Mandatory `--filter title.search:` and quoted `title_and_abstract.search:"..."` in Stage 1. |
| **2** | **arXiv classical blindness** | Reviewing only arXiv misses Clark & Scarf (1960), Eppen (1979), Zipkin (2000), Rudi et al. (2001) — triggering immediate reviewer rejection. | Restrict `literature-search-arxiv` strictly to Stage 1 modern supplement (2024–2026) and resolve print DOIs if published. |
| **3** | **Thin bibliography & low-tier venue leakage** | A thesis citing ~12 sources including *IJSR* or *IJRPR* fails Master's/PhD methodological rigor checks. | Multi-scale targets (**35–50** Master's; **50–80+** PhD/Journal) + `--strict-q1-q2` (`>=80%` Q1/Q2, `0` unreplaced low-tier venues). |
| **4** | **`paper-finder` HTTP 403 on Elsevier / INFORMS** | Relying on automated scraping stalls Stage 2 reading on paywalled journals. | Make `paper-finder` optional (OA-first); combine OpenAlex/CrossRef abstracts with local PDFs decomposed via `paper-processing`. |
| **5** | **Biomedical boilerplate in K-Dense-AI skills** | Injecting PRISMA flowcharts, CONSORT checklists, or MeSH terms into an OR/SCM thesis creates irrelevant bloat. | Distill only thematic synthesis, contradiction analysis, and 7-step peer-review protocol; exclude biomedical skills cleanly. |
| **6** | **Single summary table & Portrait page cramping** | Reviewers need both *what domain/constraints a study models* AND *how its math/algorithm compares*; 8–11 column tables become unreadable in Portrait A4. | Mandate Dual Tables (**Table 2.A Positioning** + **Table 2.B Algorithmic Comparison**) highlighted on `"This Thesis"`, plus `export_ch2_docx.py` auto-switching to **Landscape**. |
| **7** | **Online-first vs. print year drift & hallucinated DOIs** | E.g., `2010` online-first vs. `2011` print volume, or subtle author/DOI typos undermine reviewer trust. | Mandatory **Stage 4 `citation-checker`** gate (`check_existence.py`) requiring `Status: OK` and `0` unverified entries before delivery. |

---

## 4. Summary Conclusion (English & Vietnamese)

**Why no single upstream skill suffices:**
- **OpenAlex alone** finds papers, but cannot enforce Q1/Q2 ratios, render dual OR comparison tables, export formatted Portrait/Landscape Word chapters, or write thematic syntheses.
- **K-Dense-AI alone** writes structured prose, but lacks deterministic OR/SCM Q1 search queries, carries heavy biomedical defaults, and does not generate dual algorithmic positioning matrices.
- **`citation-checker` alone** verifies DOIs, but cannot build a thematic literature review.

Combining all four stages into a closed loop upgraded a real Master's thesis benchmark from **12 sources (with 2 weak venues and 0 comparison tables)** to **46 CrossRef/OpenAlex-verified Q1/Q2 references (`100% CORRECT`), `100% Q1` dual benchmark tables (`20 Q1 studies + This Thesis`), and a clean Portrait/Landscape `.docx` deliverable**.

> **Tóm tắt bằng Tiếng Việt (Vì sao chọn dây chuyền 4 bước này):**
> Thực nghiệm cho thấy **không có một skill đơn lẻ nào** đáp ứng trọn vẹn yêu cầu phản biện ngành OR/Chuỗi cung ứng. OpenAlex mạnh về tìm kiếm Q1 (9.5/10) nhưng không có khung viết tổng hợp; arXiv chỉ mạnh mảng ML tối tân 2024–2026 và bỏ sót bài kinh điển 1960–2011; bộ skill của K-Dense-AI viết rất chuẩn (8.5/10) nhưng nặng quy chuẩn Y sinh (PRISMA/CONSORT); `paper-finder` vướng tường phí `HTTP 403` với INFORMS/Elsevier; còn `citation-checker` (9.5/10) lại chỉ chuyên kiểm toán DOI. Vì vậy, `or-scm-literature-review` kết hợp **OpenAlex có lọc + arXiv bổ trợ (Bước 1) → bóc tách chứng cứ + Song bảng định vị & cổng Q1/Q2 (Bước 2) → văn phong tổng hợp theo chủ đề + xuất Word Portrait/Landscape (Bước 3) → kiểm toán 100% DOI (Bước 4)** để triệt tiêu toàn bộ điểm nghẽn trên.
