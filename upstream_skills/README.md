# Vendored Upstream Skills & Provenance Manifest

This directory preserves the verbatim original upstream Agent Skills evaluated and synthesized into **`or-scm-literature-review` (`v1.2.0`)**. Keeping the source skills inside the repository serves three purposes for downstream agents and human reviewers:

1. **Architectural Transparency:** Future AI agents can inspect the exact prompts, scripts, and constraints of every upstream component to understand why this closed-loop OR/SCM pipeline was designed the way it was (see [../analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md](../analysis/SKILL_BENCHMARK_AND_DESIGN_RATIONALE.md)).
2. **Standalone Fallback Execution:** If an agent runs in a minimal environment (e.g., Codex CLI, Cursor, or CI/CD without the `scientific-literature` plugin suite pre-installed), it can execute the vendored Python scripts under `antigravity-scientific-literature/*/scripts/` directly via `uv run` or `python3`.
3. **Safe Modular Extensibility:** When a task outgrows standard OR/SCM boundaries (see [../EXTENDING.md](../EXTENDING.md)), agents can adapt or re-enable excluded components without breaking the core pipeline.

---

## Naming Convention (`UPSTREAM_SKILL.md`)

> **Important (Collision Prevention):** Every vendored skill's original `SKILL.md` is intentionally renamed to `UPSTREAM_SKILL.md` (with zero content edits).
>
> This prevents recursive Agent Skill loaders (Antigravity, Codex, Claude Code, Cursor) from registering duplicate or conflicting top-level skills from nested subdirectories while keeping 100% of the upstream documentation readable.

---

## Upstream Component & Decision Matrix

| Upstream Component | Source Origin & License | Role in `or-scm-literature-review` | Integration Status | Rationale Summary |
| :--- | :--- | :--- | :---: | :--- |
| `antigravity-scientific-literature/literature_search_openalex` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Stage 1 Primary Discovery | **ADOPTED (Core)** | Covers 1960s–2025 Q1 OR/SCM classics & modern papers with DOI, citation count, venue metadata, and keyless polite-pool access—provided `--filter title.search:` / quoted phrases are enforced. |
| `antigravity-scientific-literature/literature_search_arxiv` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Stage 1 Frontier Supplement | **ADOPTED (Supplement)** | Captures 2024–2026 *Predict-then-Optimize* / decision-focused inventory preprints missing from archival indexes; insufficient alone due to absence of classical 1960–2011 OR papers and print DOIs. |
| `antigravity-scientific-literature/paper_processing` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Stage 2 PDF Decomposition | **ADOPTED (Core)** | Converts multi-column OR PDFs into page-numbered `.txt` (`paper_manifest.json`) and detects HTML paywalls/spoofs cleanly. |
| `antigravity-scientific-literature/dataset_curator` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Stage 2 Provenance Schema | **ADAPTED** | Supplying exact PDF page-quote provenance (`verify_provenance.py`) for Table 2.A & Table 2.B rows without fabrication. |
| `antigravity-scientific-literature/citation_checker` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Stage 4 Citation Audit Gate | **ADOPTED (Mandatory)** | Deterministic CrossRef + OpenAlex verification (`check_existence.py`); catches hallucinated DOIs, volume/year drift, and auto-recovers missing DOIs. |
| `antigravity-scientific-literature/paper_finder` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Stage 2 Bulk PDF Fetcher | **OPTIONAL** | Useful for Open Access repositories (arXiv, university repos, CC-BY CAIE), but hits HTTP `403` on paywalled INFORMS/Elsevier Q1 venues without institutional access. |
| `k-dense-ai/literature-review` | `K-Dense-AI/scientific-agent-skills` (`MIT`, 229 lines) | Stage 3 Thematic Synthesis | **ADAPTED (Distilled)** | Adopted thematic synthesis, contradiction/gap bridging, and chronological evolution framing; stripped biomedical PRISMA/PubMed/CONSORT assumptions. |
| `k-dense-ai/scientific-writing` | `K-Dense-AI/scientific-agent-skills` (`MIT`, 381 lines) | Stage 3 Peer-Review Protocol | **ADAPTED (Distilled)** | Adopted the 7-Step Peer-Review Revision workflow, claim-evidence traceability, and prose polish rules; stripped clinical/biomedical reporting checklists and paid external API scripts. |
| `pubmed_database`, `literature_search_europepmc`, `literature_search_biorxiv`, `clinical_trials_database` | Antigravity `scientific-literature` plugin (`Apache-2.0`) | Biomedical / Clinical Search | **EXCLUDED (Out of Scope)** | Life-science & clinical trial repositories add noise for supply chain, logistics, and stochastic optimization—unless extending the skill to Healthcare/Pharma Operations (see `EXTENDING.md`). |

---

## Standalone Fallback Usage (Without Installed Plugins)

If your agent environment does not have the `scientific-literature` plugin active, invoke the vendored scripts directly from this directory. Example for Stage 1 OpenAlex search and Stage 4 citation auditing:

```bash
# Stage 1: Filtered OpenAlex search via vendored script
uv run python upstream_skills/antigravity-scientific-literature/literature_search_openalex/scripts/openalex_cli.py \
  --filter 'title.search:risk pooling,title_and_abstract.search:inventory' \
  --sort cited_by_count:desc \
  --per-page 20

# Stage 4: CrossRef + OpenAlex existence audit via vendored script
uv run python upstream_skills/antigravity-scientific-literature/citation_checker/scripts/check_existence.py \
  --input path/to/manuscript.md \
  --output path/to/verification.json
```

All upstream files retain their original licenses:
- `antigravity-scientific-literature/LICENSE-APACHE-2.0` (`Apache License 2.0`) & `SKILL_LICENSES.md`
- `k-dense-ai/LICENSE-MIT-KDENSE` (`MIT License`, Copyright 2025 K-Dense Inc.)
