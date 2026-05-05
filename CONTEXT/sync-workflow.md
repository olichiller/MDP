# Sync workflow — Overleaf ↔ local (no Premium)

Without an Overleaf paid plan there's no native Git integration, so we sync via zip import/export. Slash commands wrap the dance and clean up old zips.

## Folders

- `.sync/` — scratch folder for in-flight zips. **Gitignored.** Only the latest zip per direction is retained.
- `report2/` — the working copy that gets zipped/unzipped.

## Pull (Overleaf → local) — `/mdp-sync pull`

1. In Overleaf: *Menu → Download → Source* — saves a `.zip`.
2. Move it to `C:\CLAUDE\MDP\.sync\overleaf-in.zip` (or whatever path the command prints — confirm before running).
3. The command extracts on top of `report2/`, then deletes any older inbound zip in `.sync/`. Only the most recent inbound zip survives.

## Push (local → Overleaf) — `/mdp-sync push`

1. The command zips `report2/` into `.sync/overleaf-out-<timestamp>.zip`, then deletes any older outbound zip.
2. Optionally drives Playwright to your Overleaf project and uploads the new zip — this **overwrites the project on Overleaf**, so the command confirms with you first.
3. After successful upload, only the latest outbound zip remains locally.

## Visual review — `/mdp-preview`

Drives Playwright MCP to the Overleaf project URL (set in `CONTEXT/`-adjacent config or `.claude/docs/mdp-report-context.md` once we create it), waits for the PDF preview to render, screenshots it to `.claude/logs/preview-<timestamp>.png`, then I read the image and call out layout issues. Only the latest preview PNG is kept.

## First-run requirement

The first Playwright session needs interactive Overleaf login. Cookies persist into Playwright's user-data dir between runs.

## See also

- [`agent-team.md`](agent-team.md) — slash commands at a glance.
