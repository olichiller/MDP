# MDP — Session Memory

> Append the latest session at the top. One entry per session.
> Each entry: date, what was decided, what was built, what's pending.

## 2026-05-05 — agent-team scaffolding built

**Built**
- `.claude/agents/mdp-writer.md`, `mdp-reviewer.md`, `mdp-requirements-tracker.md` — three role definitions, sonnet, tools as planned (writer + tracker get Read/Write/Edit/Glob/Grep; reviewer is read-only).
- `.claude/skills/mdp-writing-style/SKILL.md` — auto-loads on `*.tex` under `report1/` or `report2/`, and on `*.bib`.
- `.claude/rules/mdp-latex.md` — path-scoped hard rules (labels, asset folders, preamble preservation, change-tracking discipline, attribution).
- `.claude/commands/mdp-section.md`, `mdp-apply-changes.md`, `mdp-team-audit.md`, `mdp-sync.md`, `mdp-preview.md`.
- `.claude/docs/mdp-report-context.md` — quick reference; Overleaf project URL and GitHub remote are still `_TODO_`.
- `.claude/hooks/subagent-progress.ps1` — pipe-tested with a fake `mdp-writer` payload, exit 0, log line written. BurntToast preferred; if not installed, the script logs only (MessageBox fallback removed because it would block the lead session on a modal popup).
- `.claude/settings.json` — `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` env, `SubagentStop` and `Stop` hooks both wired to the script (matcher `*` — script does its own filtering on role names).
- `.gitignore` extended for LaTeX build output (`*.aux`, `*.log`, `*.bbl`, `*.bcf`, `*.run.xml`, `*.toc`, `*.out`, `*.synctex.gz`, `_minted-*/`, `*.fls`, `*.fdb_latexmk`), `.sync/`, and `.claude/logs/`.
- `git init` ran in `C:\CLAUDE\MDP`. No commits yet.

**Blocked / still pending after this session**
- `REPORT_INFO\Report1_Group19.zip.zip` is a 626 KB partial Chrome download (`.crdownload` sibling at the same byte count). `Expand-Archive` fails with "central directory not found". Olivier needs to re-download Report 1's zip before `report1/` can be populated.
- LibreOffice is not installed on this machine, so the PPTX→PDF headless conversion is skipped. `mdp-requirements-tracker` will fall back to asking for slide screenshots dropped into `report2/_assets/` until either LibreOffice is installed or screenshots are provided. The PPTX filename has 69 trailing spaces — quote carefully.
- Playwright MCP not yet installed (separate one-time setup per the original plan). `/mdp-preview` and the `/mdp-sync push` upload step depend on it.
- Overleaf project URL and GitHub remote URL are still `_TODO_` placeholders in `.claude/docs/mdp-report-context.md`.
- Restart Claude Code so the `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` env flag is loaded by the harness.
- First `/mdp-preview` run requires interactive Overleaf login (cookies persist after).

**Verification recipe**
Verbatim in the original plan; re-stated here for reference:
1. Restart Claude Code, confirm agent-team mode is live.
2. Note `/cost`. Run `/mdp-section "2.1 Functional Hierarchy"`. Two teammates spawn; writer emits `report2/chapters/2_1_functional_hierarchy.tex` with at least one `(OLIVIER)`; reviewer posts a 5-line scorecard; writer revises if any criterion < 2; lead reports final scorecard. Toast/log fires per teammate completion. Note `/cost` again; log delta to `.claude/logs/team-cost.log`.
3. Run `/mdp-apply-changes` — needs Report 1 extracted and slide artifacts present.
4. Run `/mdp-sync push` and `/mdp-preview` — need Playwright MCP installed and Overleaf URL filled in.

## 2026-05-05 — initial setup session

**Decided**
- Run mode: experimental agent teams (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`).
- Repo layout: single repo at `C:\CLAUDE\MDP` with `report1/`, `report2/`, `.sync/`, `.claude/logs/`.
- Author attribution: `(OLIVIER)` at end of paragraphs Olivier writes.
- Change marking: `changes` package, author id `r2`, colour `tudelft-warm-purple`.
- Overleaf sync: manual zip push/pull (no Premium); keep latest only per direction.
- Visual review: Playwright MCP (pending VS Code restart).
- Hooks: `SubagentStop` → Windows toast + log line for `mdp-writer` / `mdp-reviewer` / `mdp-requirements-tracker`.
- Latex-fixer agent: out of scope — compile in Overleaf.
- Confirmed Olivier wants direct answers about tool capability limits (e.g. agent-teams vs subagents distinction); doesn't appreciate hand-waving.

**Built so far**
- This memory infrastructure: slim `CLAUDE.md`, `MEMORY.md`, `CONTEXT/` folder with 5 docs.
- Plan document for the agent-team setup (copied to user's external notes; project copy at `C:\Users\Olivier\.claude\plans\starry-sprouting-scone.md`).

**Pending after VS Code restart**
- Install Playwright MCP server.
- Extract `REPORT_INFO\Report1_Group19.zip.zip` → `report1/`.
- Convert `REPORT_INFO\Team19_MDP*.pptx` → `report2/_assets/team19-mdp.pdf` (LibreOffice headless if installed; else keep PPTX).
- `git init` + private GitHub remote.
- Create `.claude/agents/mdp-writer.md`, `mdp-reviewer.md`, `mdp-requirements-tracker.md`.
- Create `.claude/skills/mdp-writing-style/SKILL.md`.
- Create `.claude/rules/mdp-latex.md` (path-scoped to `report1/**/*.tex`, `report2/**/*.tex`, `**/*.bib`).
- Create slash commands: `mdp-section`, `mdp-apply-changes`, `mdp-team-audit`, `mdp-sync` (pull/push), `mdp-preview`.
- Update `.claude/settings.json` with the experimental-team env flag + `SubagentStop` hook.
- Create `.claude/hooks/subagent-progress.ps1` (BurntToast or MessageBox fallback).
- First `/mdp-preview` run: log into Overleaf interactively once so cookies persist.

**Open questions / future**
- Cost A/B: do one subagent-mode baseline run (flag off) to compare against team-mode for same `/mdp-section` invocation. Log deltas in `.claude/logs/team-cost.log`.
- Whether to add a final-pass agent that strips `\added/\replaced/\deleted` marks for the clean submission build.
