# OR/SCM Closed-Loop Literature Review & Positioning Skill (`v1.2.0`)

[![Visibility: Public](https://img.shields.io/badge/GitHub-Public-blue)](https://github.com/vkas0812-sys/or-scm-literature-review)
[![Version: v1.2.0](https://img.shields.io/badge/Version-v1.2.0-green)](#)
[![Domain: OR / Supply Chain](https://img.shields.io/badge/Domain-OR%20%2F%20SCM-navy)](#)

An Agent Skill (`SKILL.md` standard) for **Operations Research (OR), Supply Chain Management (SCM), Inventory Optimization, and Demand Forecasting** theses and journal manuscripts.

It orchestrates a **4-stage closed-loop workflow** combining Q1/Q2 bibliographic search, PDF provenance extraction, **automated Q1/Q2 journal quality gates**, **two mandatory benchmark tables against "This Thesis"**, Portrait/Landscape `.docx` export, thematic synthesis & peer-review revision rules, and CrossRef/OpenAlex citation auditing—now bundled with **full vendored upstream source skills**, **empirical benchmark analysis**, and an **agent extensibility protocol**.

---

## 4-Stage Pipeline Architecture

```text
[Stage 1: Multi-Scale Q1/Q2 Search] --> OpenAlex (filtered title/abstract) + arXiv (2024-2026)
         |                               Master's: 35-50 sources | PhD/Journal: 50-80+ sources (>=80% Q1/Q2)
         v
[Stage 2: Provenance, Gate & Tables]--> paper-processing + dataset-curator + build_comparison_tables.py
         |                               Enforces --strict-doi & --strict-q1-q2 (+ --custom-venues-json);
         |                               renders Table 2.A (11 cols) & Table 2.B (8 cols)
         v
[Stage 3: Thematic Prose & .docx]   --> Stream-by-stream synthesis + 7-Step Peer-Review Protocol + export_ch2_docx.py
         |                               Exports Portrait A4 prose + Landscape A4 wide tables + APA 7 bibliography
         v
[Stage 4: Citation Audit Gate]      --> citation-checker (CrossRef + OpenAlex) + Citations Viewer sidecar
                                         Verifies 100% DOIs/titles before submission
```

---

## What's New in `v1.2.0`

1. **Vendored Original Upstream Skills (`upstream_skills/`):** Complete source copies of all 6 evaluated Antigravity `scientific-literature` skills (`Apache-2.0`) and 2 `K-Dense-AI` skills (`MIT`), with nested `SKILL.md` renamed to `UPSTREAM_SKILL.md` to prevent agent loader collisions while enabling standalone script fallback execution.
2. **Empirical Benchmark & Design Rationale (`analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md`):** Documents live benchmark scores across 8 upstream skills, stream-by-stream OpenAlex vs. arXiv retrieval counts, `citation-checker` audit metrics, and the 7 empirical failure modes that motivated each safeguard.
3. **Agent Extensibility Protocol (`EXTENDING.md`) & `--custom-venues-json` Hook:** Gives downstream AI agents clear extension triggers, 5 modular hooks (search adapters, domain Q1/Q2 registries, table schema extensions, LaTeX/BibTeX exporters, full-text claim auditing), and non-negotiable quality guardrails. `scripts/build_comparison_tables.py` now supports `--custom-venues-json` (see `resources/custom_venues_example.json`).

---

## Directory Structure

```text
or-scm-literature-review/
├── SKILL.md                                  # Core v1.2.0 skill instructions
├── README.md
├── EXTENDING.md                              # Modular extension protocol for downstream agents
├── LICENSE                                   # MIT License (skill wrapper & original scripts)
├── .gitignore
├── analysis/
│   └── SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md  # Empirical benchmark & architecture justification
├── upstream_skills/
│   ├── README.md                             # Provenance, ADOPTED/ADAPTED/EXCLUDED matrix & fallbacks
│   ├── antigravity-scientific-literature/    # 6 vendored Apache-2.0 skills (UPSTREAM_SKILL.md)
│   └── k-dense-ai/                           # 2 vendored MIT skills (UPSTREAM_SKILL.md)
├── references/
│   ├── stage1_openalex_arxiv_queries.md      # Query cookbook + Multi-scale & Q1/Q2 registry
│   ├── comparison_tables_spec.md             # Table 2.A/2.B specs + Q1/Q2 gate JSON contract
│   └── thematic_writing_and_peer_review.md   # Thematic synthesis + 7-step peer-review protocol
├── resources/
│   ├── table_a_positioning_template.md
│   ├── table_b_algorithmic_template.md
│   ├── reviewer_response_template.md
│   └── custom_venues_example.json            # Example domain Q1/Q2 extension for --custom-venues-json
└── scripts/
    ├── build_comparison_tables.py            # Zero-dependency table builder + DOI/Q1/Q2 validator
    └── export_ch2_docx.py                    # Portrait/Landscape Word (.docx) exporter
```

---

## Quick Install & CLI Usage

```bash
# Install into global Antigravity skills
git clone https://github.com/vkas0812-sys/or-scm-literature-review.git ~/.gemini/config/skills/or-scm-literature-review

# Stage 2: Build dual tables + enforce DOI & >=80% Q1/Q2 quality gate (with optional custom venues)
python3 scripts/build_comparison_tables.py \
  --input-json path/to/curated_literature_corpus.json \
  --output-dir path/to/tables \
  --strict-doi \
  --strict-q1-q2 \
  --min-q1-q2-ratio 0.80 \
  --custom-venues-json resources/custom_venues_example.json

# Stage 3: Export Portrait/Landscape Word (.docx) package
python3 scripts/export_ch2_docx.py \
  --markdown path/to/Ch2_Expanded_Literature_Review_Draft.md \
  --table-a-csv path/to/tables/table_a_detailed_positioning.csv \
  --table-b-csv path/to/tables/table_b_algorithmic_comparison.csv \
  --output-docx path/to/Ch2_Expanded_Literature_Review_Draft.docx
```

---

## License & Upstream Attribution

- **This wrapper & original scripts (`SKILL.md`, `EXTENDING.md`, `analysis/`, `references/`, `resources/`, `scripts/`):** `MIT License` ([LICENSE](./LICENSE)).
- **Vendored `antigravity-scientific-literature` components:** `Apache License 2.0` ([LICENSE-APACHE-2.0](./upstream_skills/antigravity-scientific-literature/LICENSE-APACHE-2.0) and [SKILL_LICENSES.md](./upstream_skills/antigravity-scientific-literature/SKILL_LICENSES.md)).
- **Vendored `K-Dense-AI` components:** `MIT License` ([LICENSE-MIT-KDENSE](./upstream_skills/k-dense-ai/LICENSE-MIT-KDENSE)).

---

## Hướng dẫn nhanh (Tiếng Việt)

Skill **`or-scm-literature-review` (`v1.2.0`)** được cài đặt tại `~/.gemini/config/skills/or-scm-literature-review/` và công khai trên GitHub tại: https://github.com/vkas0812-sys/or-scm-literature-review.

Bản `v1.2.0` bổ sung:
1. **`upstream_skills/`:** Lưu trữ nguyên bản 6 skill tìm kiếm/kiểm toán (`Apache-2.0`) và 2 skill viết học thuật từ `K-Dense-AI` (`MIT`) với tên `UPSTREAM_SKILL.md` để agent khác có thể hiểu nguồn gốc và chạy dự phòng độc lập.
2. **`analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md`:** Toàn bộ số liệu benchmark thực nghiệm giải thích vì sao phải phối hợp 4 bước khép kín thay vì dùng đơn lẻ từng skill.
3. **`EXTENDING.md` & `--custom-venues-json`:** Hướng dẫn chi tiết cách agent mở rộng sang các tạp chí/lĩnh vực mới mà vẫn giữ nguyên cổng kiểm soát chất lượng DOI và tỷ lệ $\ge 80\%$ Q1/Q2.
