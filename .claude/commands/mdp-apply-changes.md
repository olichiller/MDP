---
description: Spawn the requirements tracker to mirror the latest Team19 PowerPoint deltas into report2/ with tudelft-warm-purple change marks.
---

# /mdp-apply-changes

You are the **lead** of a single-member MDP agent team. Spawn one teammate using the `mdp-requirements-tracker` definition.

## Steps

1. Note the current `/cost`. You will log the delta at the end.
2. Read `CLAUDE.md`, `CONTEXT/agent-team.md`, and `CONTEXT/change-tracking.md` if not already in context.
3. Verify pre-conditions:
   - `report1/` exists (Report 1 has been extracted). If not, stop and tell the user to extract `REPORT_INFO\Report1_Group19.zip.zip` first.
   - Either `report2/_assets/team19-mdp.pdf` exists (LibreOffice headless conversion) **or** `report2/_assets/` contains slide screenshots. If neither, ask the user to provide one before spawning.
4. Spawn the requirements tracker. Seed a single shared task: `apply-pptx-deltas`.
5. The tracker reads Report 1's requirements + the current PPTX, diffs them, and emits `\added[id=r2]` / `\replaced[id=r2]` / `\deleted[id=r2]` edits across `report2/` plus an end-of-chapter "Change-log references" paragraph in every affected chapter. It must use the `changes` package macros — never raw `\textcolor`.
6. When the tracker reports done, surface to the user:
   - List of files touched
   - Counts of `\added` / `\replaced` / `\deleted` calls
   - Whether the preamble's `\definechangesauthor[...,r2]` line was added (it should already exist after the first run)
7. Append the `/cost` delta to `.claude/logs/team-cost.log`.

## Why a single-member team (and not just a subagent)

Kept on the team pathway so cost numbers are comparable to `/mdp-section` runs. Once an A/B baseline run has happened, this can drop back to a plain subagent invocation.
