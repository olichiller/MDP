# Report style — TUD-report2020

Conventions extracted from Report 1's source. The writer must match these.

## Document class & engine

- Class: `TUD-report2020` (TU Delft custom, based on `book`).
- Engine: **XeLaTeX** preferred (TrueType fonts + TU Delft house style). `nativefonts` class option enables pdflatex fallback.
- Bibliography: BibLaTeX + Biber. Preamble has `\usepackage{biblatex}` and `\addbibresource{report.bib}`.

## Packages already loaded

`biblatex`, `changes`, `booktabs`, `xcolor`, `xspace`, `enumitem`, `mdframed`. The writer reuses Report 1's preamble verbatim — never invents its own.

## Macros to use (already defined)

- `\notes{…}` — italics-blue annotations (in-text reviewer notes, not change marks).
- `mdframed` environment — formal problem-statement boxes.
- `(OLIVIER)` — author attribution at the end of paragraphs Olivier wrote. All-caps surname, matches Report 1's pattern (e.g. `(LOMMERS)`, `(STEIN)`).

## Formatting discipline

- Paragraph separation: `\vspace{0.5em}` followed by `\noindent` between paragraphs that need extra breathing room.
- Figures: live in `report2/figures/<descriptive-name>.<ext>`. Caption is descriptive; every figure has `\label{fig:…}`. Cross-references use `\Cref{}`.
- SysML diagrams: live in `report2/diagrams/`.
- Lists: use `enumitem` for tight nested lists when needed.
- Voice: formal-technical academic. Long, descriptive sentences explaining system architecture and design rationale.

## Output rule for the writer

Emit clean compilable LaTeX only — no markdown narration, no triple-backtick fences around code blocks, no commentary outside `% comments`.

## Unconfirmed (verify on first session that has the extracted source)

- Exact citation command (`\autocite{}` vs `\cite{}` vs `\parencite{}`) — read `report1/mdp_report.tex` once extracted.
- Whether Report 1 already sets `\definechangesauthor` for any author. If yes, reuse the id pattern; if no, the writer adds the `r2` author entry.

## See also

- [`change-tracking.md`](change-tracking.md) — the `changes` package conventions.
