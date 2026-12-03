#!/usr/bin/env python3
"""Build dual Markdown/CSV comparison tables (Detailed Positioning + Algorithmic) anchored on This Thesis."""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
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
        description="Validate curated OR/SCM records and generate dual Markdown/CSV comparison tables anchored on This Thesis."
    )
    parser.add_argument("--input-json", required=True, help="Path to curated literature JSON file.")
    parser.add_argument("--output-dir", required=True, help="Directory for rendered Markdown, CSV, and validation summary.")
    parser.add_argument(
        "--strict-doi",
        action="store_true",
        help="Fail with exit code 1 if any non-thesis row lacks a valid DOI/arXiv URL in 'doi_or_url' or 'provenance.paper_id'.",
    )
    args = parser.parse_args()

    in_path = pathlib.Path(args.input_json).expanduser().resolve()
    out_dir = pathlib.Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    payload = json.loads(in_path.read_text(encoding="utf-8"))
    records = _unwrap_records(payload)

    prior_rows = [r for r in records if not _is_thesis_row(r)]
    thesis_rows = [r for r in records if _is_thesis_row(r)]
    ordered_rows = prior_rows + thesis_rows

    missing_fields: list[dict[str, Any]] = []
    missing_doi: list[str] = []
    provenance_count = 0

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

    summary = {
        "total_records": len(ordered_rows),
        "prior_work_records": len(prior_rows),
        "this_thesis_rows": len(thesis_rows),
        "records_with_local_provenance": provenance_count,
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
        f"Built Table A & Table B cleanly: {len(prior_rows)} prior studies + {len(thesis_rows)} 'This Thesis' row(s) -> {out_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
