# Dual Comparison Tables Specification (Anchored on "This Thesis")

To clearly position an OR/SCM thesis against prior literature and immediately satisfy reviewer demands for theoretical positioning and algorithmic rigor, **every literature review produced by this skill MUST output two complementary comparison tables**, each ending with a **"This Thesis (This Study)"** row.

---

## 1. Table A — Detailed Literature Positioning Matrix (`Table 2.X`)

Focuses on **domain scope, network architecture, research gaps, and managerial realism**.

| Column Key (`JSON`) | Column Header (Markdown) | Coding Standard |
| :--- | :--- | :--- |
| `citation_key` | Study (Author, Year) | Author(s) + Year (e.g., `Wang & Minner (2025)` or `**This Thesis**`) |
| `year` | Year | 4-digit integer |
| `journal` | Outlet / Tier | Canonical journal abbreviation + tier if helpful (`EJOR (Q1)`) |
| `stream` | Primary Stream | One of the 4–5 review streams (`Multi-Echelon`, `Risk Pooling`, `Transshipment/VP`, `Decision-Focused/SAA`, `Domain Context`) |
| `network_topology` | Network Topology | Single-loc / Dual-echelon / Multi-echelon (`CIW -> 2 Hubs -> 5 Channels`) |
| `pooling_transshipment` | Pooling & Transshipment | `No` / `Risk Pooling` / `Fixed Pooling` / `Virtual Pooling` / `Lateral Transshipment` |
| `segmentation_demand_regime` | Segmentation / Demand Regime | `Uniform` / `ABC-XYZ` / `Syntetos-Boylan` / `SKU x Channel` |
| `forecasting_inventory_coupling` | Forecast-Inventory Coupling | `Exogenous Dist.` / `Historical SAA` / `Point Forecast` / `Residual-Joint SAA` / `End-to-End DFL` |
| `lead_time_industry_context` | Lead Time & Context | Lead time ($L=0$, $L=3\text{–}4$ mo) + industry (e-commerce, spare parts, imported wine) |
| `operational_financial_constraints` | Working Capital / MOQ / Case-Pack | `None` / `Budget` / `Case-pack + MOQ + Working Capital` |
| `validation_data` | Validation & Empirical Data | Analytical / Synthetic / Real ERP (`720k rows, OOS`) |

---

## 2. Table B — Algorithmic & Mathematical Comparison (`Table 2.Y`)

Focuses on **technical formulations, uncertainty modeling, solvers, discretization, and trade-offs vs. This Thesis**.

| Column Key (`JSON`) | Column Header (Markdown) | Coding Standard |
| :--- | :--- | :--- |
| `citation_key` | Study (Author, Year) | Exact same `citation_key` as Table A |
| `forecasting_demand_model` | Demand / Forecast Engine | E.g., `None (empirical i.i.d.)`, `MQRNN quantile`, `Rule-based Hybrid (SARIMA+LGB Tweedie) / TES / Hier.` |
| `uncertainty_scenario_engine` | Uncertainty / Scenario Gen. | Parametric Normal / Empirical SAA / Residual-Joint $\max(0, \hat{\mu} + e)$ / DRO Ambiguity Set |
| `optimization_formulation` | Optimization Model | Closed-form Newsvendor / Two-stage Stochastic LP/MILP / Multi-period DP/RL / Differentiable Layer |
| `solution_method_solver` | Solution Method / Solver | Exact DP / Sample Average Approx. (LP via CBC/Gurobi) / Benders / Progressive Hedging / Heuristic |
| `discretization_post_opt` | Discretization & Allocation | Continuous / Integer MIP / Post-LP Case Rounding + Hamilton Channel Allocation + MOQ Audit |
| `scalability_complexity` | Scalability & Runtime | Single-SKU / 4-SKU pilot / Large-scale (`1,163 SKUs`, linear LP scales polynomially) |
| `key_tradeoff_vs_this_thesis` | Key Difference vs. This Thesis | Concise 1-sentence technical contrast (what prior work lacks or solves differently) |

---

## 3. Unified JSON Schema (Compatible with `dataset-curator` & `build_comparison_tables.py`)

Store curated records in a JSON array where each element satisfies both `dataset-curator` provenance rules and `scripts/build_comparison_tables.py`:

```json
[
  {
    "citation_key": "Wang & Minner (2025)",
    "year": 2025,
    "journal": "Computers & Industrial Engineering (200, 110842)",
    "doi_or_url": "https://doi.org/10.1016/j.cie.2024.110842",
    "stream": "Transshipment / Virtual Pooling",
    "is_this_thesis": false,
    "network_topology": "Multi-location (CDCs, RDCs, LTCs)",
    "pooling_transshipment": "Yes (Fixed Pooling vs. Virtual Pooling)",
    "segmentation_demand_regime": "Yes (Post-hoc ABC-XYZ on >7,700 SKUs)",
    "forecasting_inventory_coupling": "No (Direct historical i.i.d. SAA, no ML forecast)",
    "lead_time_industry_context": "Negligible L=0; digital commerce",
    "operational_financial_constraints": "No (No budget, MOQ, or case-pack)",
    "validation_data": "Real logistics dataset (>7,700 SKUs, rolling OOS)",
    "forecasting_demand_model": "None (historical empirical demand vectors)",
    "uncertainty_scenario_engine": "Non-parametric i.i.d. empirical SAA",
    "optimization_formulation": "Two-stage stochastic MILP (FP) & LP (VP)",
    "solution_method_solver": "Exact LP/MILP solver over SAA scenarios",
    "discretization_post_opt": "Continuous base-stock levels",
    "scalability_complexity": "High (7,700+ SKUs via SKU decomposition)",
    "key_tradeoff_vs_this_thesis": "Assumes L=0 and stationary i.i.d. history; lacks ML residual scenarios, multi-month import L, working-capital budget, and case-pack/MOQ conversion.",
    "provenance": {
      "id": "prov-wang-minner-2025",
      "paper_id": "10.1016/j.cie.2024.110842",
      "file_path": "/abs/path/to/2025_Data-driven_Multi-location_Inventory_Placement.pdf",
      "source_type": "pdf_text",
      "page_number": 1,
      "target_text": "we propose a data-driven stochastic program under two different demand fulfillment policies, namely fixed and virtual pooling.",
      "fields": {}
    }
  },
  {
    "citation_key": "This Thesis (Kieu, 2026)",
    "year": 2026,
    "journal": "Master's Thesis (IU - VNU HCMC)",
    "doi_or_url": "N/A (This Study)",
    "stream": "Integrated Segmentation-Forecasting-SAA-VP",
    "is_this_thesis": true,
    "network_topology": "3-tier Dual-Hub (CIW Cat Lai -> 2 Hubs -> 5 Channels)",
    "pooling_transshipment": "Yes (VP vs. FP vs. Decentralized benchmark)",
    "segmentation_demand_regime": "Yes (Pre-model SKU x Channel ABC-XYZ + Syntetos-Boylan)",
    "forecasting_inventory_coupling": "Yes (Rule-assigned ML/Stat forecasts + joint residual SAA)",
    "lead_time_industry_context": "Long ocean freight L=3-4 mo; imported wine (TWV)",
    "operational_financial_constraints": "Yes (Working-capital budget + 6-bottle case + 600-bottle MOQ)",
    "validation_data": "4-yr real ERP (720,193 rows, 1,163 SKUs, OOS Sep-Dec 2024)",
    "forecasting_demand_model": "A-priori rule engine (Hybrid SARIMA+LGB, TES, SARIMA, LGB Tweedie, MA_4, Hierarchical)",
    "uncertainty_scenario_engine": "Correlated residual-joint SAA max(0, mu_hat + e_t) & L-month rolling coverage",
    "optimization_formulation": "Two-stage stochastic LP (VP) / MILP (FP) with beta-derived critical ratio & budget cap",
    "solution_method_solver": "Exact SAA LP/MILP via PuLP COIN-OR CBC",
    "discretization_post_opt": "Ceiling 6-bottle case rounding + Hamilton Largest-Remainder channel split + MOQ audit",
    "scalability_complexity": "High (1,163 SKUs in OOS align; 404 series ML; Top-40 execution plan)",
    "key_tradeoff_vs_this_thesis": "Baseline benchmark: integrates domain segmentation, empirical cross-channel error correlation, long L, and physical PO constraints, while deliberately staying single-period static SAA rather than multi-period DP."
  }
]
```

## 4. Provenance & Anti-Hallucination Rules for Table Entries

1. For papers with local PDFs processed by `paper-processing`, verify `provenance` using `dataset-curator/scripts/verify_provenance.py`.
2. For paywalled Q1 papers retrieved via OpenAlex metadata/abstract only, cite ONLY verified metadata/abstract claims, record `source_type: "openalex_metadata"`, and never extrapolate algorithmic details you did not observe in the abstract or verified text.
3. Always place `"is_this_thesis": true` as the **last row** in both Markdown tables so reviewers can scan vertically down any column and see the exact contribution gap filled by the thesis.
