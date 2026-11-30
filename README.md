# GitHub Repo Senior Standard Audit

**Commercial Skill ($15 one-time)** · by Vikram R · [Agensi Listing](https://agensi.io/skills/github-repo-senior-standard-audit) · [Creator Profile](https://www.agensi.io/creators/agensi-io-creators-vikram-r) · [LinkedIn](https://www.linkedin.com/in/vikram1318) · [GitHub](https://github.com/VIKRAM-1318)

> **Showcase repository:** This public repository documents the architecture, scoring model, sample manifest, and verified output for **GitHub Repo Senior Standard Audit**. The full commercial package (`SKILL.md`, `main_pipeline.py`, `validate_output.py`, and reference matrices) is distributed via [Agensi](https://agensi.io/skills/github-repo-senior-standard-audit).

---

## Project Overview

Repositories often accumulate structural debt one commit at a time:
1. **Missing baseline governance** — no `LICENSE`, stub `README.md`, or missing `.gitignore` leading to accidental cache/secret commits.
2. **Bloated git history** — committed `node_modules/`, compiled binaries, or >10 MB artifacts slowing down every clone.
3. **Low discoverability & zero automation** — missing repository description, topics, `master` default branch, or absent CI workflows.

GitHub Repo Senior Standard Audit evaluates a repository manifest against 12 deterministic checks and produces a **0–100 score** (`PASS >= 70`) with a severity-ranked findings table and concrete remediation steps.

---

## Key Features

- **12 deterministic structural checks** — evaluates `README.md` completeness, `LICENSE`, `.gitignore`, CI presence, topics, default branch, `node_modules`, binaries, and >10 MB files.
- **Weighted scoring model** — starts at `100` and deducts points by severity (`High: 10–15`, `Medium: 5–8`, `Low: 3–4`).
- **Dual output & self-validation** — emits both Markdown and JSON reports, gated by `validate_output.py` (`Validation passed: 0 errors`).
- **Offline, manifest-only design** — zero live GitHub API calls, zero credentials, and no `eval`/`exec` on untrusted input.

---

## Architecture

```mermaid
flowchart LR
    A["Repo Manifest (JSON)"] --> B["main_pipeline.py (12 Checks)"]
    B --> C["Score Engine (100 - Deductions)"]
    B --> D["Severity Ranker (High / Medium / Low)"]
    C & D --> E["Markdown + JSON Report"]
    E --> F["validate_output.py (Schema & Math Gate)"]
    F -->|"0 errors"| G["Final Audit Report & Fixes"]
```

---

## Audit Scoreboard Preview

Sample dry-run output on the fictional manifest `fictional-shop-analytics` (`examples/sample_manifest.json`):

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ GITHUB REPO SENIOR STANDARD AUDIT             Repo: fictional-shop-analytics │
│ Score: [ 28 / 100 ]   Verdict: FAIL (Threshold >= 70)   Findings: 9 (-72 pts)│
│ Breakdown: High: 4  |  Medium: 4  |  Low: 1                                  │
├────┬────────┬─────────────────────────┬──────┬───────────────────────────────┤
│ #  │ Sev    │ Check Code              │ Pts  │ Finding Summary               │
├────┼────────┼─────────────────────────┼──────┼───────────────────────────────┤
│  1 │ High   │ NO_LICENSE              │ -15  │ No LICENSE file in repo       │
│  2 │ High   │ COMMITTED_NODE_MODULES  │ -12  │ node_modules committed        │
│  3 │ High   │ COMMITTED_BINARY        │ -10  │ assets/model.bin (40.0 MB)    │
│  4 │ High   │ README_STUB             │ -10  │ 120 chars, 1 section only     │
│  5 │ Medium │ LARGE_FILE              │  -6  │ assets/model.bin > 10 MB      │
│  6 │ Medium │ NO_CI                   │  -6  │ No CI workflow configured     │
│  7 │ Medium │ NO_TOPICS               │  -5  │ No repository topics set      │
│  8 │ Medium │ README_MISSING_SECTIONS │  -5  │ Missing install/usage/license │
│  9 │ Low    │ DEFAULT_BRANCH_NOT_MAIN │  -3  │ Default branch is 'master'    │
└────┴────────┴─────────────────────────┴──────┴───────────────────────────────┘
  Validator: Validation passed: 0 errors
```

---

## Repository Structure

```text
github-repo-senior-standard-audit/
├── README.md                       # Showcase documentation & scoring specification
├── LICENSE.md                      # Commercial-Restricted Notice
├── .gitignore
├── examples/
│   └── sample_manifest.json        # Fictional sample manifest (fictional-shop-analytics)
└── tests/
    └── test_showcase_manifest.py   # Showcase manifest & score-math verification tests
```

---

## Quick Start (Full Package)

Once installed from [Agensi](https://agensi.io/skills/github-repo-senior-standard-audit) (or via `mcp.agensi.io/mcp/auth`):

```bash
# Run the audit on a repository manifest
python3 scripts/main_pipeline.py --input sample_data/sample_input.json --output /tmp/repo-audit-out.md

# Validate report schema, ranked order, and score math (must report 0 errors)
python3 scripts/validate_output.py --markdown /tmp/repo-audit-out.md --json /tmp/repo-audit-out.json
```

---

## Testing (Showcase Verification)

```bash
python -m py_compile tests/test_showcase_manifest.py
pytest -v
```

`tests/test_showcase_manifest.py` verifies that required showcase files exist and that the sample manifest deductions (`72` points across 9 findings) match the documented `28/100 (FAIL)` score.

---

## Security & Limits

- **Manifest-only:** scores reflect the supplied JSON manifest; stale manifests yield stale scores.
- **Structural checks:** verifies presence, size, and section coverage rather than prose quality or CI runtime correctness.
- **Zero external network access:** no GitHub tokens, live repo clones, or remote telemetry.

---

## License

Commercial-Restricted Notice — see [LICENSE.md](LICENSE.md).
