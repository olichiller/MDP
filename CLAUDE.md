# MDP — Project Instructions

TU Delft MDP course, group 19 — collaborative LaTeX report writing assisted by a Claude agent team. Reports are authored in Overleaf and synced to this repo via zip push/pull.

## Read these first

- [`MEMORY.md`](MEMORY.md) — running session log: what was decided, built, and what's pending.
- [`CONTEXT/agent-team.md`](CONTEXT/agent-team.md) — writer / reviewer / requirements-tracker design, file ownership, slash commands.
- [`CONTEXT/report-style.md`](CONTEXT/report-style.md) — TUD-report2020 conventions, packages, macros.
- [`CONTEXT/rubric.md`](CONTEXT/rubric.md) — Report 2 formative rubric + reviewer output format.
- [`CONTEXT/change-tracking.md`](CONTEXT/change-tracking.md) — `tudelft-warm-purple` change-marking discipline via the `changes` package.
- [`CONTEXT/sync-workflow.md`](CONTEXT/sync-workflow.md) — Overleaf zip push/pull + Playwright preview.

## House rules

- Author attribution: paragraphs Olivier writes end with `(OLIVIER)` (matches Report 1's surname pattern).
- Retroactive edits use the `changes` package macros (`\added[id=r2]{…}`, `\replaced[id=r2]{new}{old}`, `\deleted[id=r2]{…}`) coloured `tudelft-warm-purple`. Never inline raw `\textcolor` for change marks.
- Run mode is **experimental agent teams** (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in `.claude/settings.json`). Spawn teams via `/mdp-section`, `/mdp-apply-changes`, `/mdp-team-audit`.
- Never commit secrets. `.sync/` and LaTeX build output are gitignored.

## Update discipline

After any session that decides something new, changes a convention, or finishes a milestone: append a new entry to `MEMORY.md` *and* update the relevant `CONTEXT/*.md` file. Treat stale context as a bug.

## See also

- [`AGENTS.md`](AGENTS.md) — cross-tool agent guidance.
- [`.claude/rules/`](.claude/rules/) — path-scoped LaTeX rules.
- [`.claude/agents/`](.claude/agents/) — team member definitions.
- [`CLAUDE.local.md`](CLAUDE.local.md) — your private overrides (gitignored).
