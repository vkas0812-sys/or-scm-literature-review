# OR/SCM Closed-Loop Literature Review & Positioning Skill

An Agent Skill (`SKILL.md` standard) for **Operations Research (OR), Supply Chain Management (SCM), Inventory Optimization, and Demand Forecasting** theses and academic manuscripts.

It orchestrates a **4-stage closed-loop workflow** that combines Q1 bibliographic search, PDF provenance extraction, **two mandatory benchmark tables against "This Thesis"**, thematic synthesis / peer-review revision rules, and CrossRef/OpenAlex citation auditing.

---

## 4-Stage Pipeline Architecture

```text
[Stage 1: Q1 Discovery]           --> OpenAlex (filtered title/abstract) + arXiv (2024-2026 preprints)
         |                              Target: 35-45 verified sources across core OR/SCM streams
         v
[Stage 2: Provenance & Dual Tables]--> paper-processing + dataset-curator + build_comparison_tables.py
         |                              Outputs Table 2.X (Positioning) + Table 2.Y (Algorithmic) vs. This Thesis
         v
[Stage 3: Thematic Writing & Fix] --> Stream-by-stream synthesis + 7-Step Peer-Review Revision Protocol
         |                              (Adapted from K-Dense literature-review & scientific-writing, no bio bloat)
         v
[Stage 4: Citation Audit Gate]    --> citation-checker (CrossRef + OpenAlex) + Citations Viewer sidecar
                                        Verifies 100% DOIs/titles before submission
```

## Key Features & Differentiators

1. **Precision OR/SCM Querying:** Prevents off-topic OpenAlex citation-sort pollution by enforcing `title.search:` and quoted `title_and_abstract.search:"..."` filters across Multi-Echelon, Risk Pooling, Lateral Transshipment/Virtual Pooling, and Decision-Focused/SAA streams.
2. **Dual "This Thesis" Comparison Tables:**
   - **Table A (`Table 2.X`) — Detailed Literature Positioning Matrix:** Network topology, pooling/transshipment policy, ABC-XYZ/demand segmentation, forecast-inventory coupling, lead time & domain context, working-capital/MOQ/case-pack constraints, and empirical validation.
   - **Table B (`Table 2.Y`) — Algorithmic & Mathematical Comparison:** Forecasting engine, uncertainty/scenario generation, optimization formulation, solver, post-LP discretization/allocation, scalability, and exact technical trade-offs vs. **This Thesis**.
3. **Zero-Dependency Builder (`scripts/build_comparison_tables.py`):** Validates required fields, checks DOI/arXiv presence (`--strict-doi`), keeps `"This Thesis"` anchored as the final row, and exports clean Markdown + CSV + `validation_summary.json`.
4. **Peer-Review Ready:** Built-in **7-Step Peer-Review Revision Protocol** and `Response to Reviewer Comments` matrix template.

## Directory Structure

```text
or-scm-literature-review/
├── SKILL.md
├── README.md
├── LICENSE
├── .gitignore
├── references/
│   ├── stage1_openalex_arxiv_queries.md
│   ├── comparison_tables_spec.md
│   └── thematic_writing_and_peer_review.md
├── resources/
│   ├── table_a_positioning_template.md
│   ├── table_b_algorithmic_template.md
│   └── reviewer_response_template.md
└── scripts/
    └── build_comparison_tables.py
```

## Quick Test (`build_comparison_tables.py`)

```bash
python3 scripts/build_comparison_tables.py \
  --input-json path/to/curated_literature.json \
  --output-dir path/to/tables_out \
  --strict-doi
```

## Hướng dẫn nhanh (Tiếng Việt)

Skill này được cài tại `~/.gemini/config/skills/or-scm-literature-review/` và đồng bộ trên repo private GitHub. Khi yêu cầu mở rộng Chương 2 luận văn, lập bảng so sánh chi tiết + so sánh thuật toán với đề tài của bạn, hoặc giải trình góp ý phản biện, chỉ cần gọi tên skill `or-scm-literature-review`.
