# Dual Comparison Tables & Q1/Q2 Quality Gate Specification

To clearly position an OR/SCM thesis against prior literature and immediately satisfy reviewer demands for theoretical positioning, journal rigor, and algorithmic transparency, **every literature review produced by this skill MUST output two complementary comparison tables**, each ending with a **"This Thesis (This Study)"** row and passing the **Q1/Q2 Venue Quality Gate**.

---

## 1. Table A — Detailed Literature Positioning Matrix (`Table 2.A` / `Table 2.X`)

Focuses on **domain scope, network architecture, research gaps, and managerial realism**.

| Column Key (`JSON`) | Column Header (Markdown) | Coding Standard |
| :--- | :--- | :--- |
| `citation_key` | Study (Author, Year) | Author(s) + Year (e.g., `Wang & Minner (2025)` or `This Thesis (Kieu, 2026)`) |
| `year` | Year | 4-digit integer |
| `journal` | Outlet / Tier | Canonical journal + vol/issue (e.g., `CAIE, 200`, `Management Science, 67(1)`) |
| `stream` | Primary Stream | One of the 4–5 review streams (`Multi-Echelon`, `Risk Pooling`, `Transshipment/VP`, `Decision-Focused/SAA`) |
| `network_topology` | Network Topology | Single-loc / Dual-echelon / Multi-echelon (`CIW -> 2 Hubs -> 5 Channels`) |
| `pooling_transshipment` | Pooling & Transshipment | `No` / `Risk Pooling` / `Fixed Pooling` / `Virtual Pooling` / `Lateral Transshipment` |
| `segmentation_demand_regime` | Segmentation / Demand Regime | `Uniform` / `ABC-XYZ` / `Syntetos-Boylan` / `SKU x Channel` |
| `forecasting_inventory_coupling` | Forecast-Inventory Coupling | `Exogenous Dist.` / `Historical SAA` / `Point Forecast` / `Residual-Joint SAA` / `End-to-End DFL` |
| `lead_time_industry_context` | Lead Time & Context | Lead time ($L=0$, $L=3\text{–}4$ mo) + industry (e-commerce, spare parts, imported wine) |
| `operational_financial_constraints` | Working Capital / MOQ / Case-Pack | `None` / `Budget` / `Case-pack + MOQ + Working Capital` |
| `validation_data` | Validation & Empirical Data | Analytical / Synthetic / Real ERP (`720,193 rows, OOS`) |

---

## 2. Table B — Algorithmic & Mathematical Comparison (`Table 2.B` / `Table 2.Y`)

Focuses on **technical formulations, uncertainty modeling, solvers, discretization, and trade-offs vs. This Thesis**.

| Column Key (`JSON`) | Column Header (Markdown) | Coding Standard |
| :--- | :--- | :--- |
| `citation_key` | Study (Author, Year) | Exact same `citation_key` as Table A |
| `forecasting_demand_model` | Demand / Forecast Engine | E.g., `None (empirical i.i.d.)`, `MQRNN quantile`, `Rule-based Hybrid (SARIMA+LGB Tweedie) / TES / Hier.` |
| `uncertainty_scenario_engine` | Uncertainty / Scenario Gen. | Parametric Normal / Empirical SAA / Residual-Joint $\max(0, \hat{\mu} + e_t)$ / DRO Ambiguity Set |
| `optimization_formulation` | Optimization Model | Closed-form Newsvendor / Two-stage Stochastic LP/MILP / Multi-period DP/RL / Differentiable Layer |
| `solution_method_solver` | Solution Method / Solver | Exact DP / Sample Average Approx. (LP via CBC/Gurobi) / Benders / Progressive Hedging / Heuristic |
| `discretization_post_opt` | Discretization & Allocation | Continuous / Integer MIP / Post-LP Case Rounding + Hamilton Channel Allocation + MOQ Audit |
| `scalability_complexity` | Scalability & Runtime | Single-SKU / 4-SKU pilot / Large-scale (`1,163 SKUs`, linear LP scales polynomially) |
| `key_tradeoff_vs_this_thesis` | Key Difference vs. This Thesis | Concise 1-sentence technical contrast (what prior work lacks or solves differently) |

---

## 3. Automated Q1/Q2 Venue Quality Gate (`scripts/build_comparison_tables.py`)

In addition to checking required Table A & Table B columns and DOI/arXiv presence (`--strict-doi`), `build_comparison_tables.py --strict-q1-q2` classifies every prior study's `journal` field against the OR/SCM journal registry (`Q1`, `Q2`, `arXiv/Preprint`, `Low-Tier`, or `Unclassified`) and outputs metrics in `validation_summary.json`:

```json
{
  "total_records": 21,
  "prior_work_records": 20,
  "this_thesis_rows": 1,
  "records_with_local_provenance": 20,
  "journal_tier_breakdown": {
    "Q1": 20,
    "Q2": 0,
    "Preprint": 0,
    "Low-Tier": 0,
    "Unclassified": 0
  },
  "q1_q2_share_pct": 100.0,
  "flagged_low_tier_records": [],
  "status": "OK"
}
```

- When `--strict-q1-q2` is passed, the script **exits with code 1** if `flagged_low_tier_records` is non-empty OR if `q1_q2_share_pct < min_q1_q2_ratio * 100` (default `80.0%`).
- Optional per-record override: set `"journal_tier": "Q1"` (or `"Q2"`) only for verified specialist journals not yet listed in the built-in classifier dictionary.

---

## 4. Provenance & Anti-Hallucination Rules for Table Entries

1. For papers with local PDFs processed by `paper-processing`, verify `provenance` using `dataset-curator/scripts/verify_provenance.py`.
2. For paywalled Q1/Q2 papers retrieved via OpenAlex metadata/abstract only, cite ONLY verified metadata/abstract claims, record `source_type: "openalex_metadata"`, and never extrapolate algorithmic details you did not observe.
3. Always place `"is_this_thesis": true` as the **last row** in both Markdown/CSV/Word tables so reviewers can scan vertically down any column and see the exact contribution gap filled by the thesis.
