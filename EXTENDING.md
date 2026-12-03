# Agent Extensibility Protocol (`EXTENDING.md`)

`or-scm-literature-review` (`v1.2.0`) is deliberately designed as a **modular, agent-extensible pipeline**. Future AI agents inspecting `upstream_skills/` and `analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md` are **encouraged to extend or adapt** this skill whenever a research task outgrows the default OR/SCM inventory-and-forecasting setup.

---

## 1. Decision Guide: When to Use As-Is vs. When to Extend

| Scenario Encountered by Agent | Use Core Skill As-Is | Extend Skill Using Hooks Below |
| :--- | :---: | :---: |
| Standard OR / SCM / Inventory / Forecasting Master's (`35–50`) or PhD (`50–80+`) literature review | Yes | — |
| Target domain requires additional Q1/Q2 journals not yet in `build_comparison_tables.py` (e.g., *Journal of Operations Management*, *Energy Economics*, *Health Care Management Science*, FT50/ABS 4*/ABDC A* venues) | — | **Hook 2 (`--custom-venues-json`)** |
| Topic intersects **Healthcare / Hospital Operations / Pharma Supply Chains** (requiring PubMed/Medline/clinical evidence alongside OR) | — | **Hook 1 + Hook 2** |
| Literature includes many **working papers, SSRN, IEEE, or Semantic Scholar CS/ML venues** beyond OpenAlex/arXiv | — | **Hook 1** |
| Research design needs extra columns in Table A or Table B (e.g., *Carbon Pricing / Emissions*, *Game-Theoretic Equilibrium*, *Cold-Chain Shelf-Life*) | — | **Hook 3** |
| Target manuscript must be compiled in **LaTeX / Overleaf / IEEEtran / INFORMS** instead of Microsoft Word `.docx` | — | **Hook 4** |
| Strict journal audit requires **line-by-line claim verification against full-text PDFs** (beyond bibliography DOI existence) | — | **Hook 5** |

---

## 2. Five Modular Extension Hooks

### Hook 1 — Adding Stage 1 Search Adapters (SSRN, Semantic Scholar, CrossRef, PubMed)
- **Where:** `references/stage1_openalex_arxiv_queries.md` and helper scripts under `scripts/`.
- **How:**
  - Retain `literature-search-openalex` + `literature-search-arxiv` as Stage 1 defaults.
  - For **Healthcare/Clinical Supply Chains**, integrate the sibling Antigravity skills (`pubmed_database`, `clinical_trials_database`) cleanly behind an optional `--domain healthcare-or` profile without polluting general industrial OR queries.
  - For **Computer Science / Engineering Optimization**, add Semantic Scholar or CrossRef REST adapters while preserving `"doi_or_url"` canonical resolution.

### Hook 2 — Dynamic Journal Tier Registry (`--custom-venues-json`) — *Built In to `v1.2.0`*
- **Where:** `scripts/build_comparison_tables.py` + `resources/custom_venues_example.json`.
- **How:** Do **not** fork `build_comparison_tables.py` just to recognize extra discipline-specific Q1/Q2/low-tier journals. Pass a JSON file matching this schema:
  ```json
  {
    "Q1": [
      "journal of operations management",
      "health care management science",
      "energy economics"
    ],
    "Q2": [
      "international journal of integrated supply management"
    ],
    "Low-Tier": [
      "predatory journal example"
    ]
  }
  ```
  Run:
  ```bash
  python3 scripts/build_comparison_tables.py \
    --input-json curated_literature_corpus.json \
    --output-dir tables \
    --strict-doi \
    --strict-q1-q2 \
    --custom-venues-json resources/custom_venues_example.json
  ```
  All regex patterns are matched case-insensitively and recorded in `validation_summary.json` under `"custom_venues_loaded"`.

### Hook 3 — Extending Table A / Table B Comparison Schemas
- **Where:** `scripts/build_comparison_tables.py` (`TABLE_A_COLUMNS`, `TABLE_B_COLUMNS`), `references/comparison_tables_spec.md`, and `resources/table_*_template.md`.
- **How:**
  - Keep existing field keys backward-compatible so existing `curated_literature_corpus.json` files still validate.
  - Append domain-specific fields (e.g., `("sustainability_scope", "Carbon / ESG Scope")` for Green SCM, or `("perishability_shelf_life", "Perishability / Cold-Chain")` for Agri-Food/Pharma).
  - Ensure any added column is populated across **all** prior-work rows AND the `"is_this_thesis": true` row.

### Hook 4 — Adding Stage 3 Output Formats (LaTeX `booktabs` + `.bib` Exporter)
- **Where:** Add `scripts/export_ch2_latex.py` alongside `scripts/export_ch2_docx.py`.
- **How:** Consume the exact same `table_a_detailed_positioning.csv`, `table_b_algorithmic_comparison.csv`, and APA/BibTeX metadata to emit `\begin{landscape} ... \begin{longtable}` + `booktabs` `.tex` files and validated `.bib` files for Overleaf / INFORMS / Elsevier submissions.

### Hook 5 — Enabling Stage 4 Full-Text Claim Fact-Checking
- **Where:** `upstream_skills/antigravity-scientific-literature/citation_checker/scripts/check_claims_against_fulltext_pdf.py`.
- **How:** When local full-text PDFs exist for all cited flagship papers, supplement `check_existence.py` with `check_claims_against_fulltext_pdf.py` so every quantitative claim in Chapter 2 prose is checked against exact sentences in the cited PDFs.

---

## 3. Non-Negotiable Extension Guardrails

Any agent extending this skill **MUST** respect five invariants:
1. **Never weaken default quality gates:** `--strict-doi`, `--strict-q1-q2`, and `--min-q1-q2-ratio 0.80` must remain intact and strictly enforced by default.
2. **Zero fabrication:** Never invent DOIs, citations, journal rankings, or table values; all priors must resolve via API or verified local provenance.
3. **Preserve thesis/manuscript neutrality in core files:** Never hardcode single-project filenames, private paths, or author-specific thesis prose into `SKILL.md` or `scripts/`. Keep project artifacts in project workspaces, not inside the skill repo.
4. **Prevent skill-loader collisions:** Any newly vendored upstream skill under `upstream_skills/` **must** rename `SKILL.md` to `UPSTREAM_SKILL.md` and preserve upstream `LICENSE` notices.
5. **Verify before committing:** Run `scripts/build_comparison_tables.py` on both a regression corpus and any new custom-venue test case, plus `scripts/export_ch2_docx.py --help`, and strip any `__pycache__` / `.pyc` artifacts before committing.
