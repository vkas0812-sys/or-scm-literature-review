# Stage 1: OpenAlex & arXiv Query Cookbook + Q1/Q2 OR/SCM Journal Registry

## 1. Critical Empirical Lesson: Avoid Naive OpenAlex `--search`

In live benchmarking across 4 OR/SCM streams, running `openalex_cli.py filter works --search "<keywords>" --sort cited_by_count:desc` without field qualifiers caused severe off-topic pollution (e.g., returning *GPT-4 Technical Report*, *Federated Learning*, or *The Lancet*) because OpenAlex matches broad tokens anywhere in full text and ranks by global citations.

**Always follow this query discipline:**
1. Use `--filter title.search:...` for classic foundational concepts (*multi-echelon*, *risk pooling*, *lateral transshipment*).
2. Wrap exact multi-word modern concepts in quotes inside `title_and_abstract.search:"..."` (e.g., `"predict-then-optimize"`, `"decision-focused learning"`, `"data-driven newsvendor"`).
3. Restrict fields with `--select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access` so exact APA 7 metadata is returned in one pass.
4. Run **one `uv run` command at a time** and redirect output to JSON files (`> stream.json`).

---

## 2. Standard OpenAlex CLI Templates by OR/SCM Stream

Assume `<OA_CLI>` is `/Users/vkas/.gemini/config/plugins/scientific-literature/skills/literature_search_openalex/scripts/openalex_cli.py`.

### Stream 1 — Multi-Echelon & Multi-Location Inventory Placement
```bash
uv run <OA_CLI> filter works \
  --filter "title.search:multi-echelon|multi-location,title.search:inventory" \
  --per-page 20 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access \
  > openalex_s1_multiechelon.json
```
*Strategic safety-stock & location-inventory query:*
```bash
uv run <OA_CLI> filter works \
  --filter 'title.search:"safety stock"|"inventory placement"|"location-inventory"|"location inventory",title_and_abstract.search:supply chain|stochastic' \
  --per-page 15 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access \
  > openalex_s1_placement.json
```

### Stream 2 — Risk Pooling & Centralization vs. Decentralization
```bash
uv run <OA_CLI> filter works \
  --filter 'title.search:"risk pooling"|"risk-pooling"|"inventory pooling"|"centralization",title_and_abstract.search:inventory|newsvendor|warehouse' \
  --per-page 20 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access \
  > openalex_s2_riskpooling.json
```

### Stream 3 — Lateral Transshipment & Virtual Pooling
```bash
uv run <OA_CLI> filter works \
  --filter 'title.search:"lateral transshipment"|"lateral transshipments"|"virtual pooling"|"fulfillment flexibility"|"fulfillment decisions",title_and_abstract.search:inventory|retail' \
  --per-page 20 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access \
  > openalex_s3_transshipment.json
```

### Stream 4 — Decision-Focused Forecasting, Predict-then-Optimize, Data-Driven SAA & ABC-XYZ
```bash
uv run <OA_CLI> filter works \
  --filter 'title.search:"big data newsvendor"|"data-driven newsvendor"|"predict, then optimize"|"predictive to prescriptive"|"sample average approximation"|"end-to-end inventory"|"predict-then-optimize"|"safety stock planning under causal"|"data analytics in operations",title_and_abstract.search:inventory|newsvendor|optimization|operations' \
  --per-page 25 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access \
  > openalex_s4_dff_saa.json
```
*Q1 ABC-XYZ & intermittent demand categorization anchors (to replace non-indexed summaries):*
```bash
uv run <OA_CLI> filter works \
  --filter 'title.search:"ABC classification"|"categorization of demand patterns"|"fill rate specification",title_and_abstract.search:inventory|demand' \
  --per-page 12 --sort cited_by_count:desc \
  --select id,doi,title,publication_year,cited_by_count,authorships,biblio,primary_location,open_access \
  > openalex_s4_abc_xyz.json
```

---

## 3. arXiv Supplement & Preprint Resolution (2024–2026)

Use `literature-search-arxiv` ONLY as a supplement for Stream 4 (never as the sole source for classic OR theory). Respect the 3-second rate limit (`--max_results 8`).

```bash
uv run /Users/vkas/.gemini/config/plugins/scientific-literature/skills/literature_search_arxiv/scripts/search_arxiv.py \
  --query '(all:"decision-focused" OR all:"predict-then-optimize") AND all:"inventory"' \
  --max_results 8 --sort_by submittedDate --sort_order descending \
  > arxiv_s4_recent.json
```

**Preprint Resolution & Online-First Rule:**
1. Before citing an arXiv paper, check OpenAlex by title to see if a peer-reviewed journal version exists (e.g., `arXiv:2401.17787` was published in *Transportation Science*, 2025, DOI `10.1287/trsc.2024.0613`).
2. OpenAlex `publication_year` sometimes reflects online-first publication (e.g., `2018` vs. print `2019`). Always run `citation-checker` in Stage 4 to confirm CrossRef/OpenAlex consistency across all entries.

---

## 4. Multi-Scale Portfolio Targets

| Target Document Type | Total Verified References | Stream Distribution (4 Streams + Context) | Flagship Rows in Table A & Table B |
| :--- | :---: | :--- | :---: |
| **Master's Thesis (Standard)** | **35 – 50** sources | 7–10 per core OR/SCM stream + 4–6 domain anchors | **18 – 22** prior works + `"This Thesis"` |
| **PhD Dissertation / Q1 Journal** | **50 – 80+** sources | 12–18 per core OR/SCM stream + recent 2024–2026 extensions | **25 – 35** prior works + `"This Thesis"` |

*For >50 sources, run OpenAlex with `--page 1` and `--page 2` (`--per-page 25`) or issue stream sub-queries (e.g., separating DRO Newsvendor, Stochastic Location-Inventory, and Working-Capital/MOQ constraints).*

---

## 5. Q1 & Q2 OR/SCM Journal Registry & Low-Tier Replacement Standard

Enforce **$\ge 80\%$ Q1/Q2 share** and **0 unreplaced low-tier venues** via `scripts/build_comparison_tables.py --strict-q1-q2`.

### Q1 Flagship (UTD24 / FT50 / Premier OR)
- *Management Science* (`MS`)
- *Operations Research* (`OR`)
- *Manufacturing & Service Operations Management* (`M&SOM`)
- *Production and Operations Management* (`POM`)
- *Mathematics of Operations Research* (`Math. Oper. Res.`)
- *Transportation Science* (`Transp. Sci.`)

### Q1 Core OR / SCM / Forecasting / IE
- *European Journal of Operational Research* (`EJOR`)
- *International Journal of Production Economics* (`IJPE`)
- *International Journal of Production Research* (`IJPR`)
- *International Journal of Forecasting* (`IJF`)
- *Computers & Industrial Engineering* (`CAIE`)
- *Omega*
- *Transportation Research Part E: Logistics and Transportation Review* (`TRE`) & *Part B*
- *Computers & Operations Research* (`COR`)
- *Decision Support Systems* (`DSS`)
- *IISE Transactions* (formerly *IIE Transactions*)
- *Neurocomputing* · *Cornell Hospitality Quarterly* · *SIAM Journal on Optimization*

### Q2 Recognized Specialist & Domain Journals
- *Naval Research Logistics* (`NRL`)
- *Journal of the Operational Research Society* (`JORS`)
- *Annals of Operations Research* (`AOR`)
- *OR Spectrum* · *Flexible Services and Manufacturing Journal* (`FSMJ`)
- *International Journal of Logistics Management* · *Supply Chain Management: An International Journal* · *Journal of Business Logistics*
- *Journal of Wine Economics* · *Applied System Innovation* (`MDPI`)

### Low-Tier / Non-Indexed Venues to Flag & Replace
- *International Journal of Science and Research* (`IJSR`)
- *International Journal of Research Publication and Reviews* (`IJRPR`)
- *IOSR Journals* · *International Journal of Advanced Research* (`IJAR`) · *Materials Today: Proceedings* (for OR theory claims)
- **Action:** Replace weak methodological citations (e.g., ABC-XYZ or ERP integration) with Q1/Q2 OR/SCM equivalents such as Teunter et al. (2010, *POM*) and Syntetos et al. (2005, *JORS*).
