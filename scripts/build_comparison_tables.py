#!/usr/bin/env python3
"""Build dual Markdown/CSV comparison tables (Positioning + Algorithmic) with DOI & Q1/Q2 venue quality gates."""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import sys
from typing import Any

TABLE_A_COLUMNS: list[tuple[str, str]] = [
    ("citation_key", "Study (Author, Year)"),
    ("year", "Year"),
    ("journal", "Outlet / Tier"),
    ("stream", "Primary Stream"),
    ("network_topology", "Network Topology"),
    ("pooling_transshipment", "Pooling & Transshipment"),
    ("segmentation_demand_regime", "Segmentation / Demand Regime"),
    ("forecasting_inventory_coupling", "Forecast-Inventory Coupling"),
    ("lead_time_industry_context", "Lead Time & Context"),
    ("operational_financial_constraints", "Working Capital / MOQ / Case-Pack"),
    ("validation_data", "Validation & Data"),
]

TABLE_B_COLUMNS: list[tuple[str, str]] = [
    ("citation_key", "Study (Author, Year)"),
    ("forecasting_demand_model", "Demand / Forecast Engine"),
    ("uncertainty_scenario_engine", "Uncertainty / Scenario Gen."),
    ("optimization_formulation", "Optimization Formulation"),
    ("solution_method_solver", "Solution Method / Solver"),
    ("discretization_post_opt", "Discretization & Allocation"),
    ("scalability_complexity", "Scalability & Complexity"),
    ("key_tradeoff_vs_this_thesis", "Key Difference vs. This Thesis"),
]

LOW_TIER_PATTERNS: tuple[str, ...] = (
    r"\bijsr\b",
    r"international journal of science and research",
    r"\bijrpr\b",
    r"international journal of research publication and reviews",
    r"\biosr\b",
    r"\bijar\b",
    r"international journal of advanced research",
    r"materials today[: ]+proceedings",
)

Q1_JOURNAL_PATTERNS: tuple[str, ...] = (
    r"\bmanagement science\b",
    r"\boperations research\b",
    r"\bm&som\b",
    r"manufacturing\s*&\s*service operations management",
    r"production and operations management",
    r"\bpom\b",
    r"mathematics of operations research",
    r"math\.?\s*oper\.?\s*res\.?",
    r"transportation science",
    r"european journal of operational research",
    r"\bejor\b",
    r"international journal of production economics",
    r"\bijpe\b",
    r"international journal of production research",
    r"\bijpr\b",
    r"international journal of forecasting",
    r"\bijf\b",
    r"computers\s*&\s*industrial engineering",
    r"\bcaie\b",
    r"\bomega\b",
    r"transportation research part [be]",
    r"computers\s*&\s*operations research",
    r"decision support systems",
    r"iise transactions",
    r"iie transactions",
    r"\bneurocomputing\b",
    r"cornell hospitality quarterly",
    r"siam journal on optimization",
    r"mathematical programming",
)

Q2_JOURNAL_PATTERNS: tuple[str, ...] = (
    r"naval research logistics",
    r"\bnrl\b",
    r"journal of the operational research society",
    r"\bjors\b",
    r"annals of operations research",
    r"\bor spectrum\b",
    r"flexible services and manufacturing",
    r"international journal of logistics management",
    r"supply chain management:\s*an international journal",
    r"journal of business logistics",
    r"journal of wine economics",
    r"applied system innovation",
)


def _unwrap_records(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        records = payload
    elif isinstance(payload, dict):
        for key in ("records", "answer", "items", "papers"):
            if isinstance(payload.get(key), list):
                records = payload[key]
                break
        else:
            raise ValueError("Input JSON dict must contain a list under 'records', 'answer', 'items', or 'papers'.")
    else:
        raise ValueError("Input JSON root must be a list of record objects or a wrapper dict.")

    if not all(isinstance(r, dict) for r in records):
        raise ValueError("Every item in the curated records list must be a JSON object.")
    return records


def _is_thesis_row(rec: dict[str, Any]) -> bool:
    if rec.get("is_this_thesis") is True:
        return True
    ck = str(rec.get("citation_key", "")).lower()
    return "this thesis" in ck or "this study" in ck


def _clean_cell(val: Any, bold: bool = False) -> str:
    text = str(val if val is not None else "").replace("\n", " ").replace("|", "\\|").strip()
    if not text:
        text = "—"
    if bold and not (text.startswith("**") and text.endswith("**")):
        return f"**{text}**"
    return text


def _valid_doi_or_url(val: Any) -> bool:
    s = str(val or "").strip()
    return s.startswith("https://doi.org/") or s.startswith("http://doi.org/") or s.startswith("https://arxiv.org/") or s.startswith("10.")


def _load_custom_venues(
    custom_path: pathlib.Path | None,
) -> tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...], str | None]:
    """Load optional regex patterns from a JSON file with Q1, Q2, and Low-Tier lists."""
    if custom_path is None:
        return Q1_JOURNAL_PATTERNS, Q2_JOURNAL_PATTERNS, LOW_TIER_PATTERNS, None

    resolved = custom_path.expanduser().resolve()
    data = json.loads(resolved.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("--custom-venues-json root must be a JSON object with keys 'Q1', 'Q2', 'Low-Tier'.")

    def _str_list(key: str) -> tuple[str, ...]:
        val = data.get(key, [])
        if not isinstance(val, list) or not all(isinstance(x, str) and x.strip() for x in val):
            raise ValueError(f"--custom-venues-json['{key}'] must be a list of non-empty pattern strings.")
        return tuple(x.strip().lower() for x in val)

    return (
        Q1_JOURNAL_PATTERNS + _str_list("Q1"),
        Q2_JOURNAL_PATTERNS + _str_list("Q2"),
        LOW_TIER_PATTERNS + _str_list("Low-Tier"),
        str(resolved),
    )


def _classify_venue(
    rec: dict[str, Any],
    q1_patterns: tuple[str, ...] = Q1_JOURNAL_PATTERNS,
    q2_patterns: tuple[str, ...] = Q2_JOURNAL_PATTERNS,
    low_tier_patterns: tuple[str, ...] = LOW_TIER_PATTERNS,
) -> str:
    journal = str(rec.get("journal") or "").lower()
    for pat in low_tier_patterns:
        if re.search(pat, journal):
            return "Low-Tier"
    for pat in q1_patterns:
        if re.search(pat, journal):
            return "Q1"
    for pat in q2_patterns:
        if re.search(pat, journal):
            return "Q2"
    explicit = str(rec.get("journal_tier") or "").strip().upper()
    if explicit in {"Q1", "Q2"}:
        return explicit
    if "arxiv" in journal and not any(re.search(p, journal) for p in q1_patterns + q2_patterns):
        return "Preprint"
    return "Unclassified"


def _render_markdown(title: str, columns: list[tuple[str, str]], rows: list[dict[str, Any]]) -> str:
    headers = [label for _, label in columns]
    lines = [
        f"# {title}",
        "",
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join([":---"] * len(headers)) + " |",
    ]
    for rec in rows:
        is_thesis = _is_thesis_row(rec)
        cells = [_clean_cell(rec.get(key, ""), bold=is_thesis) for key, _ in columns]
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")
    return "\n".join(lines)


def _write_csv(path: pathlib.Path, columns: list[tuple[str, str]], rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([label for _, label in columns])
        for rec in rows:
            writer.writerow([str(rec.get(key, "") or "").replace("\n", " ").strip() for key, _ in columns])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate curated OR/SCM records, enforce DOI & Q1/Q2 venue quality gates, and render dual Markdown/CSV comparison tables."
    )
    parser.add_argument("--input-json", required=True, help="Path to curated literature JSON file.")
    parser.add_argument("--output-dir", required=True, help="Directory for rendered Markdown, CSV, and validation summary.")
    parser.add_argument(
        "--strict-doi",
        action="store_true",
        help="Fail with exit code 1 if any non-thesis row lacks a valid DOI/arXiv URL in 'doi_or_url' or 'provenance.paper_id'.",
    )
    parser.add_argument(
        "--strict-q1-q2",
        action="store_true",
        help="Fail with exit code 1 if any low-tier venue is present or Q1/Q2 share falls below --min-q1-q2-ratio.",
    )
    parser.add_argument(
        "--min-q1-q2-ratio",
        type=float,
        default=0.80,
        help="Minimum required ratio of Q1+Q2 studies among prior-work records when --strict-q1-q2 is enabled (default: 0.80).",
    )
    parser.add_argument(
        "--custom-venues-json",
        default=None,
        help="Optional JSON file with 'Q1', 'Q2', and/or 'Low-Tier' regex pattern lists to extend the venue registry.",
    )
    args = parser.parse_args()

    in_path = pathlib.Path(args.input_json).expanduser().resolve()
    out_dir = pathlib.Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    q1_patterns, q2_patterns, low_tier_patterns, custom_venues_loaded = _load_custom_venues(
        pathlib.Path(args.custom_venues_json) if args.custom_venues_json else None
    )

    payload = json.loads(in_path.read_text(encoding="utf-8"))
    records = _unwrap_records(payload)

    prior_rows = [r for r in records if not _is_thesis_row(r)]
    thesis_rows = [r for r in records if _is_thesis_row(r)]
    ordered_rows = prior_rows + thesis_rows

    missing_fields: list[dict[str, Any]] = []
    missing_doi: list[str] = []
    provenance_count = 0
    tier_counts = {"Q1": 0, "Q2": 0, "Preprint": 0, "Low-Tier": 0, "Unclassified": 0}
    flagged_low_tier: list[dict[str, str]] = []
    unclassified_venues: list[dict[str, str]] = []

    required_keys = {k for k, _ in TABLE_A_COLUMNS} | {k for k, _ in TABLE_B_COLUMNS}
    for idx, rec in enumerate(ordered_rows, start=1):
        ck = str(rec.get("citation_key") or f"row-{idx}")
        absent = sorted(k for k in required_keys if not str(rec.get(k, "")).strip())
        if absent:
            missing_fields.append({"citation_key": ck, "missing_keys": absent})
        if not _is_thesis_row(rec):
            prov = rec.get("provenance")
            if isinstance(prov, dict) and prov.get("file_path"):
                provenance_count += 1
            doi_cand = rec.get("doi_or_url") or (prov.get("paper_id") if isinstance(prov, dict) else "")
            if not _valid_doi_or_url(doi_cand):
                missing_doi.append(ck)

            tier = _classify_venue(rec, q1_patterns, q2_patterns, low_tier_patterns)
            tier_counts[tier] += 1
            if tier == "Low-Tier":
                flagged_low_tier.append({"citation_key": ck, "journal": str(rec.get("journal") or "")})
            elif tier == "Unclassified":
                unclassified_venues.append({"citation_key": ck, "journal": str(rec.get("journal") or "")})

    n_prior = len(prior_rows)
    q1_q2_share_pct = round(((tier_counts["Q1"] + tier_counts["Q2"]) / n_prior * 100.0) if n_prior else 0.0, 2)

    summary = {
        "total_records": len(ordered_rows),
        "prior_work_records": n_prior,
        "this_thesis_rows": len(thesis_rows),
        "records_with_local_provenance": provenance_count,
        "custom_venues_loaded": custom_venues_loaded,
        "journal_tier_breakdown": tier_counts,
        "q1_q2_share_pct": q1_q2_share_pct,
        "flagged_low_tier_records": flagged_low_tier,
        "unclassified_venues": unclassified_venues,
        "missing_doi_or_url": missing_doi,
        "missing_required_fields": missing_fields,
        "status": "OK",
    }

    errors: list[str] = []
    if len(thesis_rows) == 0:
        errors.append("Missing required 'This Thesis' comparison row (set 'is_this_thesis': true).")
    if missing_fields:
        errors.append(f"{len(missing_fields)} record(s) have empty required table fields.")
    if args.strict_doi and missing_doi:
        errors.append(f"--strict-doi enabled: missing valid DOI/arXiv URL on {missing_doi}.")
    if args.strict_q1_q2:
        if flagged_low_tier:
            errors.append(f"--strict-q1-q2 enabled: flagged low-tier venue(s) {flagged_low_tier}.")
        min_pct = round(args.min_q1_q2_ratio * 100.0, 2)
        if q1_q2_share_pct < min_pct:
            errors.append(f"--strict-q1-q2 enabled: Q1+Q2 share {q1_q2_share_pct}% < required {min_pct}%.")

    if errors:
        summary["status"] = "FAILED"
        summary["errors"] = errors
        (out_dir / "validation_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    table_a_md = _render_markdown(
        "Table 2.X: Detailed Literature Comparison and Positioning of This Thesis",
        TABLE_A_COLUMNS,
        ordered_rows,
    )
    table_b_md = _render_markdown(
        "Table 2.Y: Algorithmic and Mathematical Comparison vs. This Thesis",
        TABLE_B_COLUMNS,
        ordered_rows,
    )

    (out_dir / "table_a_detailed_positioning.md").write_text(table_a_md, encoding="utf-8")
    (out_dir / "table_b_algorithmic_comparison.md").write_text(table_b_md, encoding="utf-8")
    _write_csv(out_dir / "table_a_detailed_positioning.csv", TABLE_A_COLUMNS, ordered_rows)
    _write_csv(out_dir / "table_b_algorithmic_comparison.csv", TABLE_B_COLUMNS, ordered_rows)
    (out_dir / "validation_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"Built Table A & Table B cleanly: {n_prior} prior studies ({q1_q2_share_pct}% Q1/Q2) + {len(thesis_rows)} 'This Thesis' row(s) -> {out_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
