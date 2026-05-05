---
description: Pre-deadline parallel review — spawns 5 reviewer teammates, one per rubric criterion, and consolidates a single scorecard.
---

# /mdp-team-audit

You are the **lead** of an MDP Report 2 audit team. Run this before any submission deadline.

## Steps

1. Note the current `/cost`. You will log the delta at the end.
2. Read `CLAUDE.md`, `CONTEXT/agent-team.md`, and `CONTEXT/rubric.md` if not already in context.
3. Spawn **five** teammates, all using the `mdp-reviewer` definition. Brief each one with exactly one rubric criterion to score:
   - Reviewer 1 → Template Quality
   - Reviewer 2 → Contributors Attribution
   - Reviewer 3 → Chapter 2.1 Functional Hierarchy
   - Reviewer 4 → Chapter 2.2 N-Square Chart
   - Reviewer 5 → Chapter 2.3 Functional Flow
4. Each reviewer reads `report2/` (and Report 1 where rubric criterion 2 references prior attribution) and posts its single criterion block in the format from `CONTEXT/rubric.md`.
5. If two reviewers' fixes contradict each other, message both via direct messages to reconcile. Have them produce a joint clarification before you finalise.
6. Concatenate the five blocks in rubric order and append the closing line:
   ```
   **Total: <sum>/15 — <band>**
   ```
   Bands: any `0` → automatic rejection; `5–7` needs work; `8–12` good but mind details; `>13` good start.
7. Post the consolidated scorecard to the user.
8. Append the `/cost` delta to `.claude/logs/team-cost.log` with note "team-audit".

## Why this is the team-mode justification

Five parallel reviewers in independent sessions is exactly the workload that subagent mode serialises and team mode parallelises. The cost delta vs. a single-session reviewer is the number you want logged for the A/B comparison.
