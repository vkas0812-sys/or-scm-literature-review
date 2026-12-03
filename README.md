# OR/SCM Closed-Loop Literature Review & Positioning Skill (`v1.1.0`)

[![Visibility: Public](https://img.shields.io/badge/GitHub-Public-blue)](https://github.com/vkas0812-sys/or-scm-literature-review)
[![Version: v1.1.0](https://img.shields.io/badge/Version-v1.1.0-green)](#)
[![Domain: OR / Supply Chain](https://img.shields.io/badge/Domain-OR%20%2F%20SCM-navy)](#)

An Agent Skill (`SKILL.md` standard) for **Operations Research (OR), Supply Chain Management (SCM), Inventory Optimization, and Demand Forecasting** theses and journal manuscripts.

It orchestrates a **4-stage closed-loop workflow** combining Q1/Q2 bibliographic search, PDF provenance extraction, **automated Q1/Q2 journal quality gates**, **two mandatory benchmark tables against "This Thesis"**, Portrait/Landscape `.docx` export, thematic synthesis & peer-review revision rules, and CrossRef/OpenAlex citation auditing.

---

## 4-Stage Pipeline Architecture

```text
[Stage 1: Multi-Scale Q1/Q2 Search] --> OpenAlex (filtered title/abstract) + arXiv (2024-2026)
         |                               Master's: 35-50 sources | PhD/Journal: 50-80+ sources (>=80% Q1/Q2)
         v
[Stage 2: Provenance, Gate & Tables]--> paper-processing + dataset-curator + build_comparison_tables.py
         |                               Enforces --strict-doi & --strict-q1-q2; renders Table 2.A & Table 2.B
         v
[Stage 3: Thematic Prose & .docx]   --> Stream-by-stream synthesis + 7-Step Peer-Review Protocol + export_ch2_docx.py
         |                               Exports Portrait A4 prose + Landscape A4 wide tables + APA 7 bibliography
         v
[Stage 4: Citation Audit Gate]      --> citation-checker (CrossRef + OpenAlex) + Citations Viewer sidecar
                                         Verifies 100% DOIs/titles before submission
```

## What's New in `v1.1.0`

1. **Multi-Scale Q1/Q2 Targets:** Explicit sizing and stream budgets for **Master's Theses (35–50 verified sources)** and **PhD / Q1 Journal Papers (50–80+ verified sources)**, paired with a curated Q1/Q2 OR/SCM journal registry and low-tier venue replacement rules (*IJSR, IJRPR, IOSR*).
2. **Automated Q1/Q2 Venue Quality Gate (`--strict-q1-q2`):** `scripts/build_comparison_tables.py` classifies each cited outlet into `Q1`, `Q2`, `Preprint`, `Low-Tier`, or `Unclassified`, fails fast if low-tier venues remain unreplaced or Q1/Q2 share falls below `--min-q1-q2-ratio` (default `0.80`), and logs `journal_tier_breakdown` and `q1_q2_share_pct` in `validation_summary.json`.
3. **Reusable Portrait/Landscape Word Exporter (`scripts/export_ch2_docx.py`):** Converts revised Chapter 2 Markdown + Table 2.A/2.B CSVs into publication-ready `.docx` with wide Landscape pages dedicated to **Table 2.A** (11 columns) and **Table 2.B** (8 columns) and highlighted **`This Thesis`** rows.

## Directory Structure

```text
or-scm-literature-review/
├── SKILL.md
├── README.md
├── LICENSE
├── .gitignore
├── references/
│   ├── stage1_openalex_arxiv_queries.md      # Query cookbook + Multi-scale & Q1/Q2 registry
│   ├── comparison_tables_spec.md             # Table 2.A/2.B specs + Q1/Q2 gate JSON contract
│   └── thematic_writing_and_peer_review.md   # Thematic synthesis + 7-step peer-review protocol
├── resources/
│   ├── table_a_positioning_template.md
│   ├── table_b_algorithmic_template.md
│   └── reviewer_response_template.md
└── scripts/
    ├── build_comparison_tables.py            # Zero-dependency table builder + DOI/Q1/Q2 validator
    └── export_ch2_docx.py                    # Portrait/Landscape Word (.docx) exporter
```

## Quick Install & CLI Usage

```bash
# Install into global Antigravity skills
git clone https://github.com/vkas0812-sys/or-scm-literature-review.git ~/.gemini/config/skills/or-scm-literature-review

# Stage 2: Build dual tables + enforce DOI & >=80% Q1/Q2 quality gate
python3 scripts/build_comparison_tables.py \
  --input-json path/to/curated_literature_corpus.json \
  --output-dir path/to/tables \
  --strict-doi \
  --strict-q1-q2 \
  --min-q1-q2-ratio 0.80

# Stage 3: Export Portrait/Landscape Word (.docx) package
python3 scripts/export_ch2_docx.py \
  --markdown path/to/Ch2_Expanded_Literature_Review_Draft.md \
  --table-a-csv path/to/tables/table_a_detailed_positioning.csv \
  --table-b-csv path/to/tables/table_b_algorithmic_comparison.csv \
  --output-docx path/to/Ch2_Expanded_Literature_Review_Draft.docx
```

## Hướng dẫn nhanh (Tiếng Việt)

Skill **`or-scm-literature-review` (`v1.1.0`)** được cài đặt tại `~/.gemini/config/skills/or-scm-literature-review/` và công khai trên GitHub tại: https://github.com/vkas0812-sys/or-scm-literature-review. Bản nâng cấp này tự động kiểm soát chuẩn tạp chí **Q1/Q2 ($\ge 80\%$)**, gắn cờ loại bỏ tạp chí yếu (*IJSR, IJRPR, IOSR*), hỗ trợ quy mô **35–50 nguồn (Thạc sĩ)** hoặc **50–80+ nguồn (Tiến sĩ / Bài báo Q1)**, và xuất thẳng file Word `.docx` có trang ngang (Landscape) cho **Bảng 2.A** và **Bảng 2.B** đối chiếu với **`This Thesis`**.
