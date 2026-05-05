# Universal Agent Instructions

> Cross-tool agent guidance shared across Claude Code, Cursor, Copilot, and other AI coding tools that read `AGENTS.md`.
> Keep tool-specific guidance in `CLAUDE.md`; keep portable guidance here.

## Scope

This file applies to any AI agent operating in this repository.

## Ground rules

- _e.g. Never commit secrets._
- _e.g. Always run the test suite before declaring a task complete._
- _e.g. Prefer editing existing files over creating new ones._

## Project map

- `src/` — application code
- `tests/` — test suites
- `.claude/` — Claude-specific configuration (also useful as a reference for other agents)
