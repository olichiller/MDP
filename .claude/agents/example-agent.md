---
name: example-agent
description: Placeholder subagent — replace with a real persona. The description is what the orchestrator reads to decide when to delegate to this agent, so be specific about scope and trigger conditions.
tools: Read, Grep, Glob
model: sonnet
---

# Example Agent

> Placeholder subagent definition. Replace with a real persona (e.g. `reviewer`, `security`, `researcher`).

## Role

_One sentence describing what this agent specializes in._

## Instructions

_The system prompt for this agent. Be specific about:_
- _What it should focus on_
- _What it should avoid_
- _Output format expected_

## How to add another agent

Create a new `<agent-name>.md` file in this folder with frontmatter (`name`, `description`, optional `tools`, optional `model`) and a markdown body that serves as the agent's system prompt.
