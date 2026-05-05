---
name: mdp-writing-style
description: Auto-load when editing MDP report LaTeX (any *.tex under report1/ or report2/, or any *.bib in this repo). Encodes the TUD-report2020 conventions, the (OLIVIER) attribution rule, the changes-package change-tracking discipline, and the writer's output rule (clean compilable LaTeX, no markdown narration).
globs: ["report1/**/*.tex", "report2/**/*.tex", "**/*.bib"]
---

# MDP writing style

The conventions every writer agent (and any session editing report LaTeX) must follow.

## Document setup

- Class: **TUD-report2020** (custom, based on `book`).
- Engine: **XeLaTeX** preferred; `nativefonts` class option enables pdfLaTeX fallback.
- Bibliography: **BibLaTeX + Biber**. Preamble carries `\usepackage{biblatex}` and `\addbibresource{report.bib}`.
- Citation command: confirm by reading `report1/mdp_report.tex` once Report 1 is extracted. **Match Report 1 exactly** — do not introduce a second style.

## Packages already in Report 1's preamble (reuse verbatim)

`biblatex`, `changes`, `booktabs`, `xcolor`, `xspace`, `enumitem`, `mdframed`. Reuse the full preamble; do not invent your own.

## One-time addition for Report 2

After `\usepackage{changes}`, add:

```latex
\definechangesauthor[name={Report2}, color={tudelft-warm-purple}]{r2}
```

This is the *only* preamble change you make.

## Macros (already defined in Report 1)

- `\notes{...}` — italics-blue annotations (in-text reviewer notes, **not** change marks).
- `mdframed` environment — formal problem-statement boxes.

## Author attribution

End each paragraph **Olivier wrote** with `(OLIVIER)`. All caps, matches Report 1's `(LOMMERS)` / `(STEIN)` pattern. Co-authored paragraphs are not tagged.

## Change tracking

Never inline raw `\textcolor{tudelft-warm-purple}{...}` for retroactive edits. Always use the `changes` macros:

| Intent | Macro |
|---|---|
| New content in an existing chapter | `\added[id=r2]{<new>}` |
| Replace existing content | `\replaced[id=r2]{<new>}{<old>}` |
| Strike content out | `\deleted[id=r2]{<old>}` |

If a chapter contains any change mark, it must end with:

```latex
\paragraph{Change-log references} The following content has been updated since the previous report version: \Cref{<label1>}, \Cref{<label2>}.
```

list every changed `\label{}`.

## Formatting discipline

- Paragraph separation: `\vspace{0.5em}` then `\noindent` between paragraphs that need breathing room.
- Figures live in `report2/figures/<descriptive-name>.<ext>`; SysML diagrams in `report2/diagrams/`.
- Every figure has a descriptive caption and a `\label{fig:...}`.
- Cross-references use `\Cref{}` (capital C).
- Tight nested lists: `enumitem`.
- Voice: formal-technical academic. Long, descriptive sentences explaining system architecture and design rationale.

## Output rule (writer agents specifically)

Emit **clean compilable LaTeX only**. No markdown narration. No triple-backtick fences around code blocks. No commentary outside `% comments`. The `mdp-writer` agent's text output goes straight into a `.tex` file via `Write` / `Edit`.

## See also

- `CONTEXT/report-style.md` — same content, repo-level reference for non-skill contexts.
- `CONTEXT/change-tracking.md` — full change-tracking rationale.
- `CONTEXT/rubric.md` — what the reviewer checks.
