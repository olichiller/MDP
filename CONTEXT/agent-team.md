# Agent team design

The MDP report is authored by a small Claude agent team running in **experimental agent-teams mode** (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). Each teammate is a full Claude Code session sharing a task list with the lead; the role catalog lives in `.claude/agents/*.md`.

## Members

| Role | Definition file | Tools | Owns |
|---|---|---|---|
| Writer | `.claude/agents/mdp-writer.md` | Read, Write, Edit, Glob, Grep | `report2/chapters/*.tex` |
| Reviewer | `.claude/agents/mdp-reviewer.md` | Read, Glob, Grep (read-only) | nothing — reports back |
| Requirements tracker | `.claude/agents/mdp-requirements-tracker.md` | Read, Write, Edit, Glob, Grep | targeted edits across `report2/` for change marking |

File ownership is enforced by each agent's `tools` allowlist — reviewer cannot write, so writer/reviewer cannot conflict on disk.

## Slash commands → team spawns

- **`/mdp-section <name>`** — spawns writer + reviewer. Shared task list: *draft → review → revise (if any criterion <2) → final scorecard*. Writer claims `draft`; reviewer claims `review` once `draft` is `done` and messages writer with fixes.
- **`/mdp-apply-changes`** — spawns single-member team using `mdp-requirements-tracker` to apply PPTX requirement deltas to `report2/` with `tudelft-warm-purple` marks (see [`change-tracking.md`](change-tracking.md)) and add change-log references to affected chapters.
- **`/mdp-team-audit`** — spawns 5 reviewer teammates in parallel, one per rubric criterion (see [`rubric.md`](rubric.md)). They reconcile contradictions via direct messaging; lead returns a consolidated scorecard. Use before submission deadlines — this is what team mode actually justifies cost-wise.

## Hooks

`.claude/hooks/subagent-progress.ps1` fires on `SubagentStop` (and on team members' `Stop` events). It filters on the three MDP role names, appends a timestamped line to `.claude/logs/subagent-progress.log`, and emits a Windows toast.

## Cost monitoring

Before/after each team run, note `/cost`; log deltas to `.claude/logs/team-cost.log`. For an A/B comparison, temporarily flip the env flag off and run the same `/mdp-section` in subagent mode.

## See also

- [`rubric.md`](rubric.md) — what the reviewer scores against.
- [`report-style.md`](report-style.md) — what the writer conforms to.
- [`change-tracking.md`](change-tracking.md) — what the requirements tracker emits.
