---
description: Hard rules for MDP report LaTeX — preserved labels, asset folders, retroactive-change discipline, preamble preservation.
globs: ["report1/**/*.tex", "report2/**/*.tex", "**/*.bib"]
alwaysApply: false
---

# MDP LaTeX hard rules

These apply whenever editing `*.tex` under `report1/` or `report2/`, or any `*.bib` in the repo.

## Labels

- Never break an existing `\label{}`. Cross-references in other chapters depend on them.
- New labels follow the pattern `<kind>:<descriptive-slug>` — `fig:`, `tab:`, `sec:`, `eq:`, `diag:`, `req:`.

## Assets

- Figures → `report2/figures/<descriptive-name>.<ext>`.
- SysML / diagrams → `report2/diagrams/`.
- Slide / PPTX exports for the requirements tracker → `report2/_assets/`.

## Preamble

- Reuse Report 1's preamble verbatim when seeding `report2/`.
- The **only** sanctioned addition for Report 2 is:
  ```latex
  \definechangesauthor[name={Report2}, color={tudelft-warm-purple}]{r2}
  ```
  placed after `\usepackage{changes}`.
- Do not introduce new packages without explicit approval.

## Retroactive changes

All retroactive edits to existing content go through the `changes` package:

- `\added[id=r2]{<new>}`
- `\replaced[id=r2]{<new>}{<old>}`
- `\deleted[id=r2]{<old>}`

Never inline raw `\textcolor{tudelft-warm-purple}{...}` for change marks — that loses semantics and breaks the clean-build pass.

If a chapter contains change marks, it ends with:

```latex
\paragraph{Change-log references} The following content has been updated since the previous report version: \Cref{...}, \Cref{...}.
```

## Author attribution

Paragraphs Olivier wrote end with `(OLIVIER)`. All caps. No exceptions.

## Output

Writer agents emit **only** valid compilable LaTeX — no markdown narration around code, no triple-backtick fences. Comments inside the file use `%`.

## Read before editing

- `CONTEXT/report-style.md`
- `CONTEXT/change-tracking.md`
- `CONTEXT/rubric.md`
- `report1/mdp_report.tex` (once extracted)
