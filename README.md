# GitHub Repo Senior Standard Audit

**Paid skill — $15 one-time** · by Vikram R · [Agensi](https://agensi.io/skills/github-repo-senior-standard-audit) · [Agensi creator profile](https://www.agensi.io/creators/agensi-io-creators-vikram-r) · [LinkedIn](https://www.linkedin.com/in/vikram1318) · [GitHub](https://github.com/VIKRAM-1318)

> **Showcase only:** this repo is the public showcase for the paid Agensi skill. It contains the README, architecture, and verified sample output — not the full skill package (no SKILL.md, no scripts). Get the full skill on Agensi: https://agensi.io/skills/github-repo-senior-standard-audit

Audit a GitHub repo against the senior standard — complete README, LICENSE, .gitignore, no node_modules or large binaries, topics, CI — and get a 0–100 score with a severity-ranked findings table where every gap has a concrete fix.

> **Install via Agensi MCP:** connect at `mcp.agensi.io/mcp/auth`, then install `github-repo-senior-standard-audit` from the Agensi marketplace.

## The problem

Repos grow one commit at a time, and the same gaps keep showing up:

1. **Missing standard files** — no LICENSE (no one can legally reuse the code), no README, no .gitignore (secrets and caches get committed by accident).
2. **Committed junk** — `node_modules` in git, binaries and files over 10 MB bloating every clone.
3. **Invisible repos** — no description, no topics, default branch still `master`, no CI checking anything on push.

Each one is cheap to fix once found and expensive to leave: the repo looks unfinished to everyone who opens it. This skill finds every gap before anyone else does.

## Architecture

Script-first, stdlib-only, manifest-only:

```text
repo manifest JSON ──▶ main_pipeline.py ──▶ score + ranked findings (Markdown + JSON)
                                                │
                                                ▼
                                          validate_output.py
                                          (schema · ranked order · score math · counts)
                                                │
                                                ▼
                                          findings report + fixes
```

- `scripts/main_pipeline.py` — 12 deterministic checks; CLI with `--input`, `--output`, `--json`. Score starts at 100, subtracts each finding's points (High 10–15, Medium 5–8, Low 3–4); verdict PASS at 70 or above.
- `scripts/validate_output.py` — gates the report; must print `Validation passed: 0 errors` before delivery.
- No live repo is read. No GitHub connection. No credentials. No manifest data leaves your machine. No `eval`/`exec` on untrusted input.

## What's included (in the full skill)

```text
├── SKILL.md                        # Gated multi-stage workflow, [ASSUMPTION] discipline
├── README.md
├── CHANGELOG.md
├── LICENSE                         # Commercial-Restricted Notice
├── requirements.txt                # Stdlib only — no third-party deps
├── scripts/
│   ├── main_pipeline.py
│   └── validate_output.py
├── references/
│   ├── decision_matrix.md          # Senior heuristics / trade-off rules
│   └── failure_modes.md            # Common traps & recovery
├── templates/
│   └── output_template.md
└── sample_data/
    ├── sample_input.json           # Fictional sample repo manifest
    └── expected_output.md          # Verified dry-run output
```

## Quick start (with the full skill)

```bash
# 1. Install via Agensi MCP (mcp.agensi.io/mcp/auth), or buy on Agensi
# 2. Run the audit on the fictional sample manifest
python3 scripts/main_pipeline.py --input sample_data/sample_input.json --output /tmp/repo-audit-out.md

# 3. Validate the output (must report 0 errors)
python3 scripts/validate_output.py --markdown /tmp/repo-audit-out.md --json /tmp/repo-audit-out.json

# 4. Audit your own repo: build a manifest JSON with
#    repo_name, description, topics, files (path + size_bytes),
#    has_readme, readme_sections, readme_length_chars, has_license,
#    has_gitignore, has_ci, default_branch, large_files, committed_binaries
#    and pass it as --input
```

## Verified sample output

Real dry run on the fictional sample repo `fictional-shop-analytics`, 2026-11-30:

```text
Repo: fictional-shop-analytics
Score: 28/100 (FAIL)
Total findings: 9
High: 4 | Medium: 4 | Low: 1
1. [High] NO_LICENSE (-15) — no LICENSE file in the repo
2. [High] COMMITTED_NODE_MODULES (-12) — node_modules committed
3. [High] COMMITTED_BINARY (-10) — assets/model.bin, 40.0 MB binary committed
4. [High] README_STUB (-10) — README is 120 chars, 1 section
5. [Medium] LARGE_FILE (-6) — assets/model.bin over the 10 MB limit
6. [Medium] NO_CI (-6) — no CI configured
7. [Medium] NO_TOPICS (-5) — no topics set
8. [Medium] README_MISSING_SECTIONS (-5) — missing installation, usage, results, structure, license
9. [Low] DEFAULT_BRANCH_NOT_MAIN (-3) — default branch is 'master', not 'main'
```

Before: a repo with no LICENSE, a 120-char README, `node_modules` committed, a 40 MB binary in git, no CI, no topics, default branch `master`. After: score **28/100 (FAIL)** with 9 ranked findings and a concrete fix for each — 72 points deducted in total. Validator result: `Validation passed: 0 errors`. Full report: `sample_data/expected_output.md` (in the full skill package).

## Pricing & support

**$15 one-time** — Commercial-Restricted Notice. Get it on Agensi: https://agensi.io/skills/github-repo-senior-standard-audit

Questions or issues: open an issue on GitHub, or reach Vikram via [LinkedIn](https://www.linkedin.com/in/vikram1318).

## Limits

- Manifest-only — the audit scores what the manifest says. If the manifest is stale, the score is stale; regenerate it from the live repo before auditing.
- Checks are structural, not qualitative: a long README can still be badly written, and a present CI workflow can still be broken.
- No live GitHub connection, no repo reads, no pushes, no credentials required. Sample data is fictional.
