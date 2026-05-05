---
description: Drive Playwright MCP to the Overleaf project, screenshot the rendered PDF preview, and report visual issues.
---

# /mdp-preview

Visual review of the live Overleaf preview.

## Steps

1. Read `.claude/docs/mdp-report-context.md` for the Overleaf project URL. If it's still `_TODO_`, ask the user for the URL before driving the browser.
2. Drive the Playwright MCP to that URL. The first run requires interactive Overleaf login by the user — Playwright's user-data dir persists cookies between runs, so subsequent runs reach the editor directly.
3. Wait for the PDF preview pane to render fully. Be patient — Overleaf compiles in the background; check that the spinner has cleared before screenshotting.
4. Screenshot the full PDF preview pane (full-page if the preview supports scroll-capture; otherwise viewport screenshot of each page).
5. Save to `.claude/logs/preview-<timestamp>.png` (timestamp `yyyyMMdd-HHmmss`).
6. Delete older `preview-*.png` files in `.claude/logs/` so only the latest preview is kept.
7. Read the screenshot back, then summarise visual issues for the user: layout problems, overflowing tables, missing figures, broken cross-references showing as `??`, change marks visibility (warm-purple highlights present?), placeholder text that should have been replaced.

## Pre-conditions

- Playwright MCP installed.
- Overleaf project URL set.

## If something goes wrong

If the preview never renders or login fails, stop, save whatever screenshot you have, and report — do not retry indefinitely.
