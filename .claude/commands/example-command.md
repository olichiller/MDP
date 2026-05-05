---
description: Placeholder slash command — invoked as /example-command
argument-hint: [optional-arg]
---

# /example-command

> Placeholder custom slash command. Replace with a real workflow.

When the user types `/example-command`, this prompt is sent to Claude.

## Example body

You are running the `example-command` workflow. Steps:

1. _Step one — describe what to inspect or do._
2. _Step two._
3. _Report back with: …_

If `$ARGUMENTS` was provided, treat it as: _describe how the argument is used._

## How to add another command

Create a new `<command-name>.md` file in this folder. The filename (without `.md`) becomes the slash command name. Frontmatter is optional but recommended (`description`, `argument-hint`, `allowed-tools`).
