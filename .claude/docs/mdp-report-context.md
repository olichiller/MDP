# MDP Report 2 — quick reference

Pointers and constants the agent team needs at a glance.

## Course / team

- Course: TU Delft MDP 2024-2025
- Team: Group 19
- Author roster (attribution markers in Report 1): `(LOMMERS)`, `(STEIN)`, …; Olivier uses `(OLIVIER)`.

## Report stack

- Class: **TUD-report2020** (custom, `book`-based)
- Engine: **XeLaTeX** preferred; `nativefonts` class option for pdfLaTeX fallback
- Bibliography: **BibLaTeX + Biber**, `\addbibresource{report.bib}`
- Preamble packages (already loaded in Report 1): `biblatex`, `changes`, `booktabs`, `xcolor`, `xspace`, `enumitem`, `mdframed`
- Custom macros: `\notes{...}` (italics-blue annotation), `mdframed` boxes for problem statements

## Sections (Report 2 graded chapters)

1. **2.1 Functional Hierarchy** — SysML BDD, ≥2 levels, numbered, traced to requirements.
2. **2.2 N-Square Chart** — consistency matrix matching the hierarchy.
3. **2.3 Functional Flow** — SysML activity diagram consistent with declared inputs/outputs and the operational scenario.

## Rubric (5 × 0–3 = 15)

1. Template Quality
2. Contributors Attribution
3. Chapter 2.1 Functional Hierarchy
4. Chapter 2.2 N-Square Chart
5. Chapter 2.3 Functional Flow

Bands: any `0` → automatic rejection; `5–7` needs work; `8–12` good but mind details; `>13` good start. Full text in `CONTEXT/rubric.md` and the source PDF at `REPORT_INFO\MDP20242025 Formative Rubric Report 2 20250422.pdf`.

## Authoritative source files

| Resource | Path |
|---|---|
| Rubric (PDF) | `REPORT_INFO\MDP20242025 Formative Rubric Report 2 20250422.pdf` |
| PowerPoint (diagrams + requirement deltas) | `REPORT_INFO\Team19_MDP*.pptx` |
| Report 1 source (zip) | `REPORT_INFO\Report1_Group19.zip.zip` |
| Report 1 extracted | `report1/` (extract once) |
| Report 2 working copy | `report2/` |
| Sync scratch | `.sync/` (gitignored, latest zip per direction only) |
| Logs | `.claude/logs/` |

## Overleaf

- Project URL: _TODO_ — fill in once known. The Playwright preview / push commands need this.
- First Playwright run requires interactive login; cookies persist into the Playwright user-data dir.

## GitHub remote

- Remote URL: _TODO_ — fill in once the private repo is created. `git remote add origin <url>` runs after the first local commit.

## Conventions index

- Author attribution rule, change-tracking rule, formatting discipline → `CONTEXT/report-style.md`, `CONTEXT/change-tracking.md`, `.claude/skills/mdp-writing-style/SKILL.md`.
- Agent-team layout, slash commands, hook → `CONTEXT/agent-team.md`.
- Sync workflow → `CONTEXT/sync-workflow.md`.
