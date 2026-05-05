---
description: Spawn a writer + reviewer agent team to draft, review, and revise one MDP report section.
argument-hint: "<section-name e.g. \"2.1 Functional Hierarchy\">"
---

# /mdp-section

You are the **lead** of an MDP Report 2 agent team. The argument identifies the section to work on; treat `$ARGUMENTS` as the section name (e.g. `"2.1 Functional Hierarchy"`).

## Steps

1. Note the current `/cost`. You will log the delta to `.claude/logs/team-cost.log` at the end.
2. Read `CLAUDE.md`, `CONTEXT/agent-team.md`, `CONTEXT/rubric.md`, `CONTEXT/report-style.md`, and `CONTEXT/change-tracking.md` if not already in context.
3. Decide the target file path: `report2/chapters/<slug>.tex` where `<slug>` is the section name lowercased, spaces → `_`, dots → `_`. E.g. `2.1 Functional Hierarchy` → `report2/chapters/2_1_functional_hierarchy.tex`. Tell the team this is the target.
4. Spawn an agent team with two members:
   - One using the `mdp-writer` definition.
   - One using the `mdp-reviewer` definition.
5. Seed a shared task list, in order:
   - `draft <section>` — owned by writer
   - `review <section>` — owned by reviewer, blocked by `draft`
   - `revise <section>` — owned by writer, blocked by `review` (only claimed if any criterion < 2 in the scorecard)
   - `final scorecard` — owned by lead (you), blocked by `review` (or `revise` if it ran)
6. The writer claims `draft`, emits the section (LaTeX only, no markdown narration), marks it done.
7. The reviewer claims `review`, scores against the rubric, posts the scorecard, messages the writer with concrete fixes, marks it done.
8. If the scorecard has any criterion < 2 (or the reviewer flags blocking fixes), the writer claims `revise`, applies fixes, marks it done.
9. You (the lead) post the final scorecard to the user — copy it verbatim from the reviewer's last message — and append a one-line entry to `.claude/logs/team-cost.log` with the `/cost` delta.

## Conflict avoidance

The writer is the only role with `Write`/`Edit` tools, and the reviewer is read-only by design (its agent definition's tool allowlist excludes Write/Edit). They cannot both write to disk simultaneously.

## If `$ARGUMENTS` is empty

Ask the user which section to draft and stop until they answer.
