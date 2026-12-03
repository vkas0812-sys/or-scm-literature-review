---
name: or-scm-literature-review
description: >-
  Executes a 4-stage closed-loop Operations Research and Supply Chain Management
  (OR/SCM) literature review pipeline, scaling bibliographies to 35-50 (Master's)
  or 50-80+ (PhD/Journal) DOI-verified Q1/Q2 sources, enforcing automated Q1/Q2
  venue quality gates, constructing dual comparison tables against "This Thesis"
  (Detailed Positioning Matrix and Algorithmic/Mathematical Comparison), exporting
  Portrait/Landscape Word (.docx) chapters, and auditing all citations via
  CrossRef/OpenAlex. Use when writing or revising OR/SCM literature reviews or
  responding to thesis/journal reviewers.
metadata:
  version: "1.2.0"
  domain: operations-research-supply-chain
  license: MIT
---

# OR/SCM Closed-Loop Literature Review & Positioning Skill (v1.2.0)

An end-to-end, audit-verified workflow tailored for **Operations Research (OR), Supply Chain Management (SCM), Inventory Optimization, and Demand Forecasting** theses and journal manuscripts. Combines OpenAlex + arXiv discovery, automated **Q1/Q2 journal-tier screening**, provenance-grounded extraction, **dual comparison tables anchored on "This Thesis"**, Portrait/Landscape `.docx` rendering, thematic synthesis, and deterministic citation verification.

## Prerequisites & Integrated Companion Skills

1. **`uv`** (`>= 0.10`) and **Python `>= 3.10`** (`scripts/build_comparison_tables.py` uses Python stdlib only; `scripts/export_ch2_docx.py` uses `python-docx`).
2. **Required Local Plugin Skills (`scientific-literature`):**
   - `literature-search-openalex` — primary Q1/Q2 OR/SCM search engine.
   - `literature-search-arxiv` — 2024–2026 ML/Predict-then-Optimize preprint supplement.
   - `paper-processing` — layout-preserved PDF decomposition (`paper_manifest.json` + `.txt`).
   - `dataset-curator` + `curated-dataset-viewer` — provenance verification & live table sidecar.
   - `citation-checker` + `citation-check-viewer` — CrossRef/OpenAlex DOI & claim audit.
3. **Optional Credentials:** Free `OPENALEX_API_KEY` (via Plugins Accounts tab or `~/.env`) and `USER_EMAIL` improve rate limits and Unpaywall PDF access; keyless mode still works for multi-stream queries.

## Non-Negotiable Rules

1. **Zero Fabrication:** Never invent DOIs, arXiv IDs, authors, journals, citation counts, or algorithmic claims. Every prior-work entry must resolve through OpenAlex, arXiv, CrossRef, or a verified local PDF.
2. **Filtered OpenAlex Queries Only:** Never rely on naive `--search` + `--sort cited_by_count:desc` alone (it surfaces off-topic mega-cited AI/medical papers). Always use `--filter title.search:` or quoted `title_and_abstract.search:"..."`. See [Stage 1 Query Cookbook](./references/stage1_openalex_arxiv_queries.md).
3. **Multi-Scale Q1/Q2 Quality Gate:**
   - **Master's Thesis target:** **35–50** verified sources (`18–22` flagship entries in Table A & Table B).
   - **PhD / Q1 Journal target:** **50–80+** verified sources (`25–35` flagship entries in Table A & Table B).
   - **Journal Tier Standard:** Enforce **$\ge 80\%$ Q1/Q2 share** and **0 unreplaced low-tier/non-indexed venues** (flag and replace outlets such as *IJSR, IJRPR, IOSR* with Q1/Q2 OR/SCM equivalents). Reconcile online-first vs. print volume years with CrossRef/OpenAlex.
4. **One `uv run` Command at a Time:** Run `uv` scripts sequentially; never read raw `.pdf` files directly—always decompose first with `paper-processing`.
5. **Thematic Synthesis (No Biomedical Boilerplate):** Organize strictly by theoretical stream, methodological tension, and research gap—never study-by-study summaries. Strip biomedical rules (PRISMA, CONSORT, Cochrane, PubMed/MeSH) unless explicitly requested.
6. **Dual "This Thesis" Comparison Tables Required:** Every review MUST deliver both **Table A (`Table 2.A`)** (Detailed Positioning Matrix) and **Table B (`Table 2.B`)** (Algorithmic & Mathematical Comparison), BOTH validated via `--strict-doi --strict-q1-q2` and concluding with an explicit **"This Thesis (This Study)"** row.
7. **Mandatory Citation Audit Gate:** Run `citation-checker` (`check_existence.py`) on the full expanded reference list (`Status: OK`) and surface `🔎 [Citations Viewer](sidecar://scientific-literature/citations_viewer/ui.html)` before finalizing.

---

## 4-Stage Closed-Loop Workflow

### Stage 1 — Q1/Q2 Discovery, Multi-Scale Sizing & Screening
Follow [Stage 1 OpenAlex & arXiv Query Cookbook](./references/stage1_openalex_arxiv_queries.md):
1. Select scale target (**Master's: 35–50** vs. **PhD/Journal: 50–80+**) and decompose into **3–5 explicit research streams** (e.g., *Multi-Echelon/Multi-Location Inventory*, *Risk Pooling*, *Lateral Transshipment & Virtual Pooling*, *Decision-Focused Forecasting / Predict-then-Optimize & SAA*).
2. Query `literature-search-openalex` with `--per-page 20..25`, `title.search:` and quoted phrases, prioritizing Q1/Q2 OR/SCM venues listed in the Stage 1 registry.
3. Supplement cutting-edge ML/OR streams (2024–2026) with `literature-search-arxiv`, resolving canonical published journal DOIs whenever preprints have since appeared in print.
4. Flag and replace any existing low-tier venues (*IJSR, IJRPR, IOSR*) with Q1/Q2 anchors (e.g., *Teunter et al. 2010* [POM]; *Syntetos et al. 2005* [JORS]).

### Stage 2 — Deep Reading, Q1/Q2 Quality Gate & Dual "This Thesis" Tables
Follow [Comparison Tables Specification](./references/comparison_tables_spec.md):
1. Run `paper-processing` (`process_paper.py`) synchronously on foundational local PDFs and retrieved open-access papers to extract page-numbered `.txt` and `paper_manifest.json`.
2. Curate structured metadata and exact page-level evidence into a unified JSON file using the `dataset-curator` `provenance` schema covering all columns for **Table A** and **Table B**, plus a final row marked `"is_this_thesis": true`.
3. Verify local PDF provenance via `dataset-curator/scripts/verify_provenance.py`.
4. Render both comparison tables AND run the Q1/Q2 venue quality gate with:
   ```bash
   python3 ./scripts/build_comparison_tables.py \
     --input-json /path/to/curated_literature_corpus.json \
     --output-dir /path/to/tables \
     --strict-doi \
     --strict-q1-q2 \
     --min-q1-q2-ratio 0.80
   # Optional domain journal extension: add --custom-venues-json ./resources/custom_venues_example.json
   ```
   Inspect `table_a_detailed_positioning.md/.csv`, `table_b_algorithmic_comparison.md/.csv`, and `validation_summary.json` (`journal_tier_breakdown`, `q1_q2_share_pct`, `flagged_low_tier_records`).
5. Load the verified JSON into `scientific-literature_dataset_viewer:open_run` and surface `[Curated Dataset Viewer](sidecar://scientific-literature/dataset_viewer/ui.html)`.

### Stage 3 — Thematic Synthesis Drafting, Peer-Review Revision & Word Export
Follow [Thematic Writing & Peer-Review Revision Guide](./references/thematic_writing_and_peer_review.md):
1. Draft each stream thematically using [Table A Template](./resources/table_a_positioning_template.md) and [Table B Template](./resources/table_b_algorithmic_template.md), bridging directly into Research Gaps.
2. Report negative findings and model boundary conditions candidly (e.g., where ML scenarios degrade intermittent `CZ` SKU cost; single-period static SAA vs. multi-period MOQ/container constraints; working-capital impact).
3. When responding to reviewer comments, execute the **7-Step Peer-Review Revision Protocol** and complete [Reviewer Response Template](./resources/reviewer_response_template.md).
4. Export the finalized chapter draft to formatted Portrait/Landscape Word `.docx` (Landscape section dedicated to wide Table 2.A & Table 2.B):
   ```bash
   python3 ./scripts/export_ch2_docx.py \
     --markdown /path/to/Ch2_Expanded_Literature_Review_Draft.md \
     --table-a-csv /path/to/tables/table_a_detailed_positioning.csv \
     --table-b-csv /path/to/tables/table_b_algorithmic_comparison.csv \
     --output-docx /path/to/Ch2_Expanded_Literature_Review_Draft.docx
   ```

### Stage 4 — Final Citation & Claim Audit Gate
1. Extract the complete APA 7 bibliography (`35–50` or `50–80+` references) into `<artifact_dir>/manuscript.md`.
2. Run `citation-checker` (`check_existence.py`) sequentially; resolve any `Needs web search` flags or online-first/print year discrepancies, and re-run if edited.
3. Call `scientific-literature_citations_viewer_mcp:load_audit` (`Status: OK`, `0` fabricated sources) and surface `🔎 [Citations Viewer](sidecar://scientific-literature/citations_viewer/ui.html)`.

---

## Upstream Lineage, Empirical Rationale & Agent Extensibility

1. **Why This Pipeline Exists:** Read [Empirical Skill Benchmark & Design Rationale](./analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md) to review live test results across 8 upstream skills, failure modes (naive OpenAlex off-topic pollution, arXiv classical gaps, Elsevier HTTP 403 paywalls, biomedical PRISMA bloat), and the quantitative justification for every quality gate.
2. **Vendored Original Skills (`upstream_skills/`):** Complete source copies of the 6 `antigravity-scientific-literature` skills (Apache-2.0) and 2 `K-Dense-AI` skills (MIT) live inside [./upstream_skills/](./upstream_skills/README.md) with `SKILL.md` renamed to `UPSTREAM_SKILL.md` to avoid skill-loader collisions. If a host environment lacks the `scientific-literature` plugin suite, invoke the vendored `upstream_skills/antigravity-scientific-literature/*/scripts/` directly via `uv run` or `python3`.
3. **Extending This Skill:** Downstream agents encountering adjacent domains (Healthcare OR, Sustainable Energy, LaTeX `.tex`/`.bib` workflows, or full-text claim verification) should read [Agent Extensibility Protocol](./EXTENDING.md). Extend non-invasively first using `--custom-venues-json` (see [Custom Venues Example](./resources/custom_venues_example.json)) while keeping `--strict-doi` and `--strict-q1-q2` intact.

---

## Bundled Files & Resources

- **Analysis & Extensibility:**
  - [Empirical Skill Benchmark & Design Rationale](./analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md)
  - [Agent Extensibility Protocol](./EXTENDING.md)
  - [Vendored Upstream Skills & Provenance Manifest](./upstream_skills/README.md)
- **References:**
  - [Stage 1 OpenAlex & arXiv Query Cookbook & Q1/Q2 Registry](./references/stage1_openalex_arxiv_queries.md)
  - [Comparison Tables & Q1/Q2 Quality Gate Specification](./references/comparison_tables_spec.md)
  - [Thematic Synthesis & 7-Step Peer-Review Revision Guide](./references/thematic_writing_and_peer_review.md)
- **Templates & Configs (`resources/`):**
  - [Table A Detailed Positioning Template](./resources/table_a_positioning_template.md)
  - [Table B Algorithmic Comparison Template](./resources/table_b_algorithmic_template.md)
  - [Response to Reviewer Comments Template](./resources/reviewer_response_template.md)
  - [Custom Venues JSON Example](./resources/custom_venues_example.json)
- **Scripts (`scripts/`):**
  - [Comparison Table Builder, DOI & Q1/Q2 Validator](./scripts/build_comparison_tables.py)
  - [Portrait/Landscape Chapter 2 Word (.docx) Exporter](./scripts/export_ch2_docx.py)
