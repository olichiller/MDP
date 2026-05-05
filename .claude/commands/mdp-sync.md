---
description: Manual Overleaf zip sync — pull (Overleaf → local) or push (local → Overleaf). Keeps only the latest zip per direction in .sync/.
argument-hint: "pull | push"
---

# /mdp-sync

Manual Overleaf sync. Treat `$ARGUMENTS` as either `pull` or `push`. If empty, ask the user.

## Pull — Overleaf → local

1. Tell the user: download the project zip from Overleaf (*Menu → Download → Source*) and place it at `C:\CLAUDE\MDP\.sync\overleaf-in.zip`. **Wait for confirmation that the file exists.**
2. Verify the file exists. If not, stop and report.
3. Extract on top of `report2/`. Use PowerShell's `Expand-Archive -Force` so existing files are overwritten.
4. After successful extract, delete any older inbound zips in `.sync/` so only the most recent one survives. (Match name pattern `overleaf-in*.zip`; keep the newest by `LastWriteTime`.)
5. Report: list of files written/modified, and which prior inbound zip(s) were deleted.

## Push — local → Overleaf

1. Build a timestamp: `Get-Date -Format yyyyMMdd-HHmmss`.
2. Zip the contents of `report2/` (not the `report2/` folder itself — its files at the archive root) into `.sync/overleaf-out-<timestamp>.zip`. Use `Compress-Archive`.
3. Delete any older outbound zips in `.sync/` (pattern `overleaf-out-*.zip`); keep only the new one.
4. Confirm with the user before driving Playwright to upload — uploading **overwrites the project on Overleaf**. Once the user confirms, drive the Playwright MCP to the Overleaf project URL (in `.claude/docs/mdp-report-context.md` once filled in), upload the zip, wait for the import to complete, screenshot the result.
5. Report: zip path, what was deleted, whether the upload succeeded.

## Pre-conditions

- `.sync/` exists. Create it if missing (`New-Item -ItemType Directory -Force -Path .sync`).
- For `push`, `report2/` is non-empty.
- For Playwright upload, the Overleaf project URL is set in `.claude/docs/mdp-report-context.md`. If still `_TODO_`, ask the user for it before driving the browser.
