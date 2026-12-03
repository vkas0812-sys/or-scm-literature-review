---
name: or-scm-literature-review
description: >-
  Executes a 4-stage closed-loop Operations Research and Supply Chain Management
  (OR/SCM) literature review pipeline, expanding thin bibliographies into 35-45
  DOI-verified Q1 sources, constructing two mandatory comparison tables against
  "This Thesis" (Detailed Positioning Matrix and Algorithmic/Mathematical
  Comparison), drafting thematic synthesis and peer-review revision responses,
  and auditing all citations via CrossRef/OpenAlex. Use when writing or revising
  OR/SCM thesis Chapter 2 literature reviews, positioning a data-driven
  inventory or forecasting study against prior art, or responding to thesis
  reviewers.
metadata:
  version: "1.0.0"
  domain: operations-research-supply-chain
  license: MIT
---

# OR/SCM Closed-Loop Literature Review & Positioning Skill

An end-to-end, audit-verified workflow tailored for **Operations Research (OR), Supply Chain Management (SCM), Inventory Optimization, and Demand Forecasting** theses and papers. Combines OpenAlex + arXiv discovery, provenance-grounded extraction, **dual comparison tables anchored on "This Thesis"**, thematic synthesis, and deterministic citation verification.

## Prerequisites & Integrated Companion Skills

1. **`uv`** (`>= 0.10`) and **Python `>= 3.10`** (`scripts/build_comparison_tables.py` uses Python standard library only).
2. **Required Local Plugin Skills (`scientific-literature`):**
   - `literature-search-openalex` — primary Q1 OR/SCM search engine.
   - `literature-search-arxiv` — 2024–2026 ML/Predict-then-Optimize preprint supplement.
   - `paper-processing` — layout-preserved PDF decomposition (`paper_manifest.json` + `.txt`).
   - `dataset-curator` + `curated-dataset-viewer` — provenance verification & live table sidecar.
   - `citation-checker` + `citation-check-viewer` — CrossRef/OpenAlex DOI & claim audit.
3. **Optional Credentials:** Free `OPENALEX_API_KEY` (via Plugins Accounts tab or `~/.env`) and `USER_EMAIL` improve rate limits and Unpaywall PDF access; keyless mode still works for moderate queries.

## Non-Negotiable Rules

1. **Zero Fabrication:** Never invent DOIs, arXiv IDs, authors, journals, citation counts, or algorithmic claims. Every prior-work entry must resolve through OpenAlex, arXiv, CrossRef, or a verified local PDF.
2. **Filtered OpenAlex Queries Only:** Never rely on naive `--search` + `--sort cited_by_count:desc` alone (it surfaces off-topic mega-cited AI/medical papers). Always use `--filter title.search:` or quoted `title_and_abstract.search:"..."` combined with domain constraints. See [Stage 1 Query Cookbook](./references/stage1_openalex_arxiv_queries.md).
3. **One `uv run` Command at a Time:** Run `uv` scripts sequentially; never read raw `.pdf` files directly—always decompose first with `paper-processing`.
4. **Thematic Synthesis (No Biomedical Boilerplate):** Organize strictly by theoretical stream, methodological tension, and research gap—never study-by-study summaries. Strip biomedical rules (PRISMA, CONSORT, Cochrane, PubMed/MeSH) unless explicitly requested.
5. **Dual "This Thesis" Comparison Tables Required:** Every review MUST deliver both:
   - **Table A (`Table 2.X`) — Detailed Literature Positioning Matrix** across structural, network, pooling, forecasting, and operational dimensions.
   - **Table B (`Table 2.Y`) — Algorithmic & Mathematical Comparison** across forecasting model, uncertainty engine, optimization formulation, solver, post-optimization discretization, and complexity.
   - Both tables MUST conclude with an explicit **"This Thesis (This Study)"** benchmark row highlighting exact differentiators.
6. **Mandatory Citation Audit Gate:** Run `citation-checker` (`check_existence.py`) on the revised manuscript + expanded reference list and surface `🔎 [Citations Viewer](sidecar://scientific-literature/citations_viewer/ui.html)` before declaring completion.

---

## 4-Stage Closed-Loop Workflow

### Stage 1 — Q1 Literature Discovery & Screening (Target: 35–45 Sources)
Follow [Stage 1 OpenAlex & arXiv Query Cookbook](./references/stage1_openalex_arxiv_queries.md):
1. Decompose the review into **3–5 explicit research streams** (e.g., *Multi-Echelon/Multi-Location Inventory*, *Risk Pooling*, *Lateral Transshipment & Virtual Pooling*, *Decision-Focused Forecasting / Predict-then-Optimize & SAA*).
2. Query `literature-search-openalex` per stream using `--filter title.search:` and quoted phrases, prioritizing Q1 OR/SCM outlets (*Management Science, Operations Research, M&SOM, EJOR, IJPE, IJPR, IJF, CAIE, Omega, Transportation Science, TRE, IISE Transactions, NRL*).
3. Supplement cutting-edge ML/OR streams (2024–2026) with `literature-search-arxiv`, resolving published DOIs/journals whenever preprints have been accepted.
4. Screen out low-tier or predatory venues while preserving essential domain-specific empirical references (e.g., wine/alcohol demand econometrics) when justified.

### Stage 2 — Deep Full-Text Reading, Provenance Curation & Dual Comparison Tables
Follow [Comparison Tables Specification](./references/comparison_tables_spec.md):
1. Run `paper-processing` (`process_paper.py`) synchronously on foundational local PDFs and retrieved open-access papers to extract page-numbered `.txt` and `paper_manifest.json`.
2. Curate structured metadata and exact page-level evidence into a unified JSON file using the `dataset-curator` `provenance` schema (`paper_id`, `file_path`, `source_type`, `page_number`, `fields.*.target_text`), including all columns for **Table A** and **Table B** plus a final row marked `"is_this_thesis": true`.
3. For papers with local PDFs, verify provenance via `dataset-curator/scripts/verify_provenance.py`.
4. Render both comparison tables with the bundled zero-dependency script:
   ```bash
   python3 ./scripts/build_comparison_tables.py \
     --input-json /path/to/curated_literature.json \
     --output-dir /path/to/tables_out \
     --strict-doi
   ```
   Inspect `table_a_detailed_positioning.md`, `table_b_algorithmic_comparison.md`, and `validation_summary.json`.
5. Load the verified JSON into `scientific-literature_dataset_viewer:open_run` and surface `[Curated Dataset Viewer](sidecar://scientific-literature/dataset_viewer/ui.html)`.

### Stage 3 — Thematic Synthesis Drafting & Peer-Review Revision Protocol
Follow [Thematic Writing & Peer-Review Revision Guide](./references/thematic_writing_and_peer_review.md):
1. Draft each stream thematically using the templates in [Table A Template](./resources/table_a_positioning_template.md) and [Table B Template](./resources/table_b_algorithmic_template.md).
2. Explicitly bridge each literature stream into the **Research Gaps** and directly cite **Table A** (structural positioning) and **Table B** (algorithmic positioning) to justify every modeling choice of **This Thesis**.
3. Report negative findings, boundary assumptions (e.g., single-period vs. genuine multi-period, MOQ/case-pack/container trade-offs, working-capital impact) candidly rather than overclaiming.
4. When revising after reviewer feedback, execute the **7-Step Peer-Review Revision Protocol** and complete [Reviewer Response Template](./resources/reviewer_response_template.md).

### Stage 4 — Final Citation & Claim Audit Gate
1. Write the finalized Chapter 2 / manuscript section + full APA 7 bibliography (`35–45` references) to `<artifact_dir>/manuscript.md`.
2. Run `citation-checker` (`check_existence.py`) sequentially; resolve any `Needs web search` flags and upgrade any incomplete preprint citations where published DOIs exist.
3. If checkable in-text claims are tied to local PDFs, run claim verification per `citation-checker`.
4. Call `scientific-literature_citations_viewer_mcp:load_audit` and verify `Status: OK` (`0` fabricated DOIs/titles).

---

## Bundled Files & Resources

- **References:**
  - [Stage 1 OpenAlex & arXiv Query Cookbook](./references/stage1_openalex_arxiv_queries.md)
  - [Comparison Tables Specification (Table A & Table B)](./references/comparison_tables_spec.md)
  - [Thematic Synthesis & 7-Step Peer-Review Revision Guide](./references/thematic_writing_and_peer_review.md)
- **Templates (`resources/`):**
  - [Table A Detailed Positioning Template](./resources/table_a_positioning_template.md)
  - [Table B Algorithmic Comparison Template](./resources/table_b_algorithmic_template.md)
  - [Response to Reviewer Comments Template](./resources/reviewer_response_template.md)
- **Scripts (`scripts/`):**
  - [Comparison Table Builder & DOI Validator](./scripts/build_comparison_tables.py)

## Completion Checklist

- [ ] 35–45 real sources collected across all required OR/SCM streams; Q1 journal core established.
- [ ] Foundational local/OA PDFs decomposed via `paper-processing` (never read as raw `.pdf`).
- [ ] Dual tables (**Table A: Detailed Positioning** + **Table B: Algorithmic Comparison**) built via `scripts/build_comparison_tables.py --strict-doi` with explicit **"This Thesis"** benchmark row.
- [ ] Thematic prose drafted without study-by-study listing; every reviewer concern mapped in Response Matrix.
- [ ] `citation-checker` passed (`Status: OK`); both `Citations Viewer` and `Curated Dataset Viewer` sidecar links surfaced.
