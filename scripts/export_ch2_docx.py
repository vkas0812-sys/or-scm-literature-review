#!/usr/bin/env python3
"""Export Chapter 2 Markdown + Dual Comparison CSVs into a Portrait/Landscape Word (.docx) package."""

from __future__ import annotations

import argparse
import csv
import pathlib
import re
import sys

try:
    import docx
    from docx.enum.section import WD_ORIENT, WD_SECTION
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import nsdecls
    from docx.shared import Inches, Pt, RGBColor
except ImportError as exc:  # pragma: no cover
    print(f"ERROR: python-docx is required for export_ch2_docx.py ({exc}). Install via: pip install python-docx", file=sys.stderr)
    raise SystemExit(1)

HEX_NAVY = "003366"
HEX_ALT = "F5F7FA"
HEX_THESIS = "DCE8F5"
HEX_BORDER = "CBD5E1"
RGB_NAVY = RGBColor(0, 51, 102)
RGB_DARK = RGBColor(30, 30, 30)


def _set_cell_shading(cell, hex_color: str) -> None:
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def _set_cell_borders(cell) -> None:
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f"</w:tcBorders>"
    )
    cell._tc.get_or_add_tcPr().append(borders)


def _set_repeat_header(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def _add_formatted_runs(p, text: str, base_size: float = 11.0) -> None:
    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2])
            r.bold = True
        elif tok.startswith("*") and tok.endswith("*"):
            r = p.add_run(tok[1:-1])
            r.italic = True
        else:
            r = p.add_run(tok)
        r.font.name = "Times New Roman"
        r.font.size = Pt(base_size)
        r.font.color.rgb = RGB_DARK


def _compute_widths(ncols: int, total_in: float = 10.59) -> list[float]:
    if ncols == 11:
        return [1.15, 0.45, 0.90, 1.05, 1.05, 1.05, 1.00, 1.05, 0.95, 1.05, 0.89]
    if ncols == 8:
        return [1.20, 1.35, 1.30, 1.35, 1.25, 1.25, 1.15, 1.74]
    w = round(total_in / max(ncols, 1), 2)
    return [w] * ncols


def _add_csv_table(doc: docx.Document, csv_path: pathlib.Path, title: str) -> None:
    h = doc.add_heading(title, level=3)
    for r in h.runs:
        r.font.name = "Times New Roman"
        r.font.color.rgb = RGB_NAVY
        r.font.size = Pt(11.5)

    with csv_path.open("r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if not rows:
        return

    col_widths = _compute_widths(len(rows[0]))
    tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    for r_idx, row_vals in enumerate(rows):
        row = tbl.rows[r_idx]
        is_header = r_idx == 0
        ck = row_vals[0].lower()
        is_thesis = (r_idx == len(rows) - 1) and ("this thesis" in ck or "this study" in ck)
        if is_header:
            _set_repeat_header(row)

        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            cell.width = Inches(col_widths[c_idx])
            _set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.text = ""
            run = p.add_run(val)
            run.font.name = "Times New Roman"

            if is_header:
                _set_cell_shading(cell, HEX_NAVY)
                run.bold = True
                run.font.size = Pt(8.0)
                run.font.color.rgb = RGBColor(255, 255, 255)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif is_thesis:
                _set_cell_shading(cell, HEX_THESIS)
                run.bold = True
                run.font.size = Pt(7.5)
                run.font.color.rgb = RGB_NAVY
            else:
                if r_idx % 2 == 0:
                    _set_cell_shading(cell, HEX_ALT)
                run.bold = c_idx == 0
                run.font.size = Pt(7.5)
                run.font.color.rgb = RGB_DARK


def export_docx(
    md_path: pathlib.Path,
    table_a_csv: pathlib.Path,
    table_b_csv: pathlib.Path,
    output_docx: pathlib.Path,
    title: str,
    subtitle: str,
) -> None:
    md_text = md_path.read_text(encoding="utf-8")
    doc = docx.Document()

    sec0 = doc.sections[0]
    sec0.page_width = Inches(8.27)
    sec0.page_height = Inches(11.69)
    sec0.top_margin = Inches(0.85)
    sec0.bottom_margin = Inches(0.85)
    sec0.left_margin = Inches(1.0)
    sec0.right_margin = Inches(0.85)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = p_title.add_run(f"{title}\n")
    rt.bold = True
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(14)
    rt.font.color.rgb = RGB_NAVY
    if subtitle:
        rs = p_title.add_run(subtitle)
        rs.italic = True
        rs.font.name = "Times New Roman"
        rs.font.size = Pt(10.5)
        rs.font.color.rgb = RGB_DARK

    in_inline_table = False
    tables_inserted = False
    section_mode = "prose"
    rev_tbl = None

    for line in md_text.splitlines():
        s = line.strip()
        if s.startswith("# ") or s == "---" or s.startswith("## Replacement Text"):
            continue
        if s.startswith("#### Table 2.A") or s.startswith("#### Table 2.B"):
            in_inline_table = True
            continue
        if in_inline_table:
            if s.startswith("|") or s == "":
                continue
            in_inline_table = False

        if s.startswith("#### Research Gaps"):
            if not tables_inserted:
                sec_land = doc.add_section(WD_SECTION.NEW_PAGE)
                sec_land.orientation = WD_ORIENT.LANDSCAPE
                sec_land.page_width = Inches(11.69)
                sec_land.page_height = Inches(8.27)
                sec_land.top_margin = Inches(0.55)
                sec_land.bottom_margin = Inches(0.55)
                sec_land.left_margin = Inches(0.55)
                sec_land.right_margin = Inches(0.55)

                _add_csv_table(doc, table_a_csv, "Table 2.A: Detailed Literature Comparison and Positioning of This Thesis")
                doc.add_page_break()
                _add_csv_table(doc, table_b_csv, "Table 2.B: Algorithmic and Mathematical Comparison vs. This Thesis")

                sec_port = doc.add_section(WD_SECTION.NEW_PAGE)
                sec_port.orientation = WD_ORIENT.PORTRAIT
                sec_port.page_width = Inches(8.27)
                sec_port.page_height = Inches(11.69)
                sec_port.top_margin = Inches(0.85)
                sec_port.bottom_margin = Inches(0.85)
                sec_port.left_margin = Inches(1.0)
                sec_port.right_margin = Inches(0.85)
                tables_inserted = True

            h = doc.add_heading(s.lstrip("# ").strip(), level=3)
            for r in h.runs:
                r.font.name = "Times New Roman"
                r.font.color.rgb = RGB_NAVY
            section_mode = "gaps"
            continue

        if s.startswith("## Expanded Bibliography"):
            section_mode = "refs"
            h = doc.add_heading(s.lstrip("# ").strip(), level=2)
            for r in h.runs:
                r.font.name = "Times New Roman"
                r.font.color.rgb = RGB_NAVY
            continue

        if s.startswith("## Response to Reviewer"):
            section_mode = "reviewer"
            h = doc.add_heading(s.lstrip("# ").strip(), level=2)
            for r in h.runs:
                r.font.name = "Times New Roman"
                r.font.color.rgb = RGB_NAVY
            continue

        if s.startswith("### "):
            h = doc.add_heading(s[4:], level=2)
            for r in h.runs:
                r.font.name = "Times New Roman"
                r.font.color.rgb = RGB_NAVY
                r.font.size = Pt(12.5)
            continue

        if s.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_after = Pt(4)
            _add_formatted_runs(p, s[2:], base_size=10.0)
            continue

        if section_mode == "reviewer" and s.startswith("|"):
            if s.startswith("| :---"):
                continue
            cells_txt = [c.strip() for c in s.strip("|").split("|")]
            widths = [2.2, 2.5, 1.0, 0.7]
            if rev_tbl is None:
                rev_tbl = doc.add_table(rows=1, cols=len(cells_txt))
                rev_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                for ci, val in enumerate(cells_txt):
                    c = rev_tbl.rows[0].cells[ci]
                    c.width = Inches(widths[ci] if ci < len(widths) else 1.5)
                    _set_cell_shading(c, HEX_NAVY)
                    _set_cell_borders(c)
                    r = c.paragraphs[0].add_run(val)
                    r.bold = True
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(9.0)
                    r.font.color.rgb = RGBColor(255, 255, 255)
            else:
                row = rev_tbl.add_row()
                for ci, val in enumerate(cells_txt):
                    c = row.cells[ci]
                    c.width = Inches(widths[ci] if ci < len(widths) else 1.5)
                    _set_cell_borders(c)
                    p = c.paragraphs[0]
                    p.text = ""
                    _add_formatted_runs(p, val, base_size=9.0)
            continue

        if not s:
            continue

        p = doc.add_paragraph()
        if section_mode == "refs" and re.match(r"^\d+\.\s+", s):
            clean_ref = re.sub(r"^\d+\.\s+", "", s)
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.first_line_indent = Inches(-0.4)
            p.paragraph_format.space_after = Pt(4)
            _add_formatted_runs(p, clean_ref, base_size=10.5)
        elif section_mode == "gaps" and re.match(r"^\d+\.\s+", s):
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_after = Pt(5)
            _add_formatted_runs(p, s, base_size=11.0)
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.35
            p.paragraph_format.space_after = Pt(6)
            _add_formatted_runs(p, s, base_size=11.0)

    output_docx.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_docx)
    print(f"Exported Word document: {output_docx} ({output_docx.stat().st_size:,} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Chapter 2 Markdown and Dual CSV Tables to formatted Word (.docx).")
    parser.add_argument("--markdown", required=True, help="Path to Chapter 2 draft Markdown file.")
    parser.add_argument("--table-a-csv", required=True, help="Path to table_a_detailed_positioning.csv.")
    parser.add_argument("--table-b-csv", required=True, help="Path to table_b_algorithmic_comparison.csv.")
    parser.add_argument("--output-docx", required=True, help="Output .docx filepath.")
    parser.add_argument("--title", default="CHAPTER 2 EXPANSION PACKAGE — LITERATURE REVIEW & POSITIONING", help="Document title banner.")
    parser.add_argument("--subtitle", default="OR/SCM 4-Stream Literature Synthesis, Dual Comparison Tables & Verified APA 7 Bibliography", help="Document subtitle.")
    args = parser.parse_args()

    export_docx(
        md_path=pathlib.Path(args.markdown).expanduser().resolve(),
        table_a_csv=pathlib.Path(args.table_a_csv).expanduser().resolve(),
        table_b_csv=pathlib.Path(args.table_b_csv).expanduser().resolve(),
        output_docx=pathlib.Path(args.output_docx).expanduser().resolve(),
        title=args.title,
        subtitle=args.subtitle,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
