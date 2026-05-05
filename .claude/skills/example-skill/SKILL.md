---
name: example-skill
description: Placeholder skill — describe when this should auto-trigger or how to invoke it manually. The description is what Claude reads to decide whether to load this skill, so be specific about triggers and scope.
---

# Example Skill

> Placeholder skill. Replace with a real workflow.

## When to use

_Describe the trigger conditions. Be specific — Claude reads the `description` frontmatter to decide whether to load this skill._

## Steps

1. _Step one._
2. _Step two._
3. _Step three._

## Notes

- Skills can include other files in this folder (scripts, templates, references) — link to them from this `SKILL.md`.
- Keep `SKILL.md` short; large reference content goes in sibling files that the skill reads on demand.

## How to add another skill

Create a new folder under `.claude/skills/<skill-name>/` with its own `SKILL.md`. The folder name should match the `name` in frontmatter.
