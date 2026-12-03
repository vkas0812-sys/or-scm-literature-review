# Stage 1: OpenAlex & arXiv Query Cookbook for OR/SCM Literature Reviews

## 1. Critical Empirical Lesson: Avoid Naive OpenAlex `--search`

In live benchmarking across 4 OR/SCM streams, running `openalex_cli.py filter works --search "<keywords>" --sort cited_by_count:desc` without field qualifiers caused severe off-topic pollution (e.g., returning *GPT-4 Technical Report*, *Federated Learning*, or *The Lancet*) because OpenAlex matches broad tokens anywhere in full text and ranks by global citations.

**Always follow this query discipline:**
1. Use `--filter title.search:...` for classic foundational concepts (*multi-echelon*, *risk pooling*, *lateral transshipment*).
2. Wrap exact multi-word modern concepts in quotes inside `title_and_abstract.search:"..."` (e.g., `"predict-then-optimize"`, `"decision-focused learning"`, `"data-driven newsvendor"`).
3. Restrict fields with `--select id,doi,title,publication_year,cited_by_count,primary_location,open_access` to keep context compact.
4. Run **one `uv run` command at a time** and redirect output to JSON files (`> stream.json`).

---

## 2. Standard OpenAlex CLI Templates by OR/SCM Stream

Assume `<OA_CLI>` is `/Users/vkas/.gemini/config/plugins/scientific-literature/skills/literature_search_openalex/scripts/openalex_cli.py`.

### Stream 1 — Multi-Echelon & Multi-Location Inventory Placement
```bash
uv run <OA_CLI> filter works \
  --filter "title.search:multi-echelon|multi-location,title.search:inventory" \
  --per-page 15 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,primary_location,open_access \
  > openalex_s1_multiechelon.json
```
*Expected canonical anchors:* Clark & Scarf (1960, *Management Science*), Sherbrooke (1968, *Operations Research*), Muckstadt (1973, *Management Science*), Graves & Willems (2000, *M&SOM*), Axsäter (2015), Gijsbrechts et al. (2022, *M&SOM*).

### Stream 2 — Risk Pooling & Centralization vs. Decentralization
```bash
uv run <OA_CLI> filter works \
  --filter "title.search:risk pooling,title_and_abstract.search:inventory|warehouse|location" \
  --per-page 15 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,primary_location,open_access \
  > openalex_s2_riskpooling.json
```
*Also run a targeted lookup for Eppen (1979) / Schwarz (1989) / Benjaafar et al. (2005) / Corbett & Rajaram (2006) / Berman et al. (2011):*
```bash
uv run <OA_CLI> filter works \
  --filter 'title_and_abstract.search:"risk pooling"|"inventory centralization",title_and_abstract.search:multi-location|decentralized' \
  --per-page 15 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,primary_location,open_access \
  > openalex_s2_centralization.json
```

### Stream 3 — Lateral Transshipment & Virtual Pooling
```bash
uv run <OA_CLI> filter works \
  --filter 'title_and_abstract.search:"lateral transshipment"|"virtual pooling"|"fixed pooling",title_and_abstract.search:inventory' \
  --per-page 15 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,primary_location,open_access \
  > openalex_s3_transshipment.json
```
*Expected canonical anchors:* Tagaras (1989), Rudi et al. (2001, *Management Science*), Paterson et al. (2011, *EJOR*), Acimovic & Graves (2015, *M&SOM*), Wang & Minner (2025, *CAIE*).

### Stream 4 — Decision-Focused Forecasting, Predict-then-Optimize & Data-Driven SAA
```bash
uv run <OA_CLI> filter works \
  --filter 'title_and_abstract.search:"data-driven newsvendor"|"decision-focused"|"predict-then-optimize"|"smart predict, then optimize",title_and_abstract.search:inventory|stochastic' \
  --per-page 15 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,primary_location,open_access \
  > openalex_s4_dff_saa.json
```
*Also query foundational SAA & data-driven bounds directly:*
```bash
uv run <OA_CLI> filter works \
  --filter 'title_and_abstract.search:"sample average approximation",title_and_abstract.search:inventory|newsvendor' \
  --per-page 10 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,primary_location,open_access \
  > openalex_s4_saa.json
```

---

## 3. arXiv Supplement for Recent (2024–2026) ML-Inventory Preprints

Use `literature-search-arxiv` ONLY as a supplement for Stream 4 (never as the sole source for classic OR theory). Respect the 3-second rate limit (`--max_results 8`).

```bash
uv run /Users/vkas/.gemini/config/plugins/scientific-literature/skills/literature_search_arxiv/scripts/search_arxiv.py \
  --query '(all:"decision-focused" OR all:"predict-then-optimize") AND all:"inventory"' \
  --max_results 8 --sort_by submittedDate --sort_order descending \
  > arxiv_s4_recent.json
```

**Preprint Resolution Rule:** Before citing an arXiv paper, check OpenAlex by title (`--filter title.search:...`) to see if a peer-reviewed journal version has since been published (e.g., `arXiv:2401.17787` was published in *Transportation Science*, 2025, DOI `10.1287/trsc.2024.0613`). Always cite the canonical published journal record when available.

---

## 4. Target Q1 Journal Tier & Quality Screening Rubric

Prioritize upgrading weak bibliographies (e.g., IJSR, IJRPR, non-indexed proceedings) to recognized OR/SCM/Forecasting outlets:
- **Tier 1 (UTD24 / FT50 / Flagship OR):** *Management Science*, *Operations Research*, *Manufacturing & Service Operations Management (M&SOM)*, *Production and Operations Management (POM)*, *Mathematics of Operations Research*, *Transportation Science*.
- **Tier 2 (Core Q1 OR / Forecasting / IE):** *European Journal of Operational Research (EJOR)*, *International Journal of Production Economics (IJPE)*, *International Journal of Production Research (IJPR)*, *International Journal of Forecasting (IJF)*, *Computers & Industrial Engineering (CAIE)*, *Omega*, *Transportation Research Part E (TRE)*, *IISE Transactions*, *Naval Research Logistics (NRL)*, *Computers & Operations Research (COR)*.
- **Domain Context Anchors (Only where directly needed):** Specialized empirical outlets (e.g., *Journal of Wine Economics*, *Cornell Hospitality Quarterly*, *British Food Journal*) for alcohol/wine demand elasticities and retail trade rules.
