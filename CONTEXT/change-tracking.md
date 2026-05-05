# Change tracking — `tudelft-warm-purple`

The course requires that changes made in later chapters which retroactively affect earlier chapters be highlighted in `tudelft-warm-purple` (a colour predefined by the TUD-report2020 template) and cross-referenced. This is a graded behaviour — both `mdp-writer` and `mdp-requirements-tracker` must follow it.

## One-time preamble setup

Add to the report preamble (after `\usepackage{changes}`, which Report 1 already loads):

```latex
\definechangesauthor[name={Report2}, color={tudelft-warm-purple}]{r2}
```

This binds the author id `r2` to the warm-purple colour.

## Macros to use

- `\added[id=r2]{<new content>}` — wholly new content inserted into an existing chapter.
- `\replaced[id=r2]{<new>}{<old>}` — replacing existing content.
- `\deleted[id=r2]{<removed content>}` — content struck through.

**Never** inline raw `\textcolor{tudelft-warm-purple}{…}` for changes — it loses semantics and we'd lose the option to flip changes off for the clean submission build via `\usepackage[final]{changes}`.

## End-of-chapter "Change-log references"

If a chapter contains any `\added` / `\replaced` / `\deleted` mark, it must end with a paragraph like:

```
\paragraph{Change-log references} The following content has been updated since the previous report version: \Cref{sec:foo}, \Cref{fig:bar}.
```

Every changed `\label{}` is referenced. The writer auto-emits this paragraph; the reviewer checks for its presence whenever change marks exist.

## Triggers for the requirements tracker

`mdp-requirements-tracker` runs (via `/mdp-apply-changes`) whenever the requirement set in `REPORT_INFO\Team19_MDP*.pptx` changes. It diffs Report 1's requirements against the current PPTX state and emits the appropriate `\added` / `\replaced` / `\deleted` edits across `report2/`, plus the change-log references.

## See also

- [`report-style.md`](report-style.md) — packages already in the preamble.
- [`agent-team.md`](agent-team.md) — `/mdp-apply-changes` workflow.
