---
name: repo-context-pack
description: Build a concise repository context pack for an agent before it starts coding, including project purpose, important commands, risk areas, and files to inspect first.
license: MIT
metadata:
  version: "0.1.0"
---

# Repo Context Pack

Use this skill when an agent needs to understand a software repository before editing it.

## Inputs

Ask for or infer:

- the repository root,
- the user's requested change,
- the preferred test command if the repository does not make it obvious.

## Workflow

1. Inspect the project shape.
   - Read `README.md`, package manifests, lockfiles, build config, test config, and obvious app entry points.
   - Prefer fast file search such as `rg --files` when available.
   - Do not load generated directories such as `node_modules`, `.venv`, `dist`, `build`, or coverage output.

2. Identify the likely edit area.
   - Search for symbols, routes, command names, UI labels, failing test names, or config keys from the user request.
   - Note the smallest set of files that probably controls the behavior.

3. Build the context pack.
   - Summarize the project purpose in two or three sentences.
   - List the main runtime, framework, and package manager.
   - List the commands that appear safe and useful: install, test, lint, typecheck, run.
   - List the files an agent should read first.
   - List risks: migrations, auth, external APIs, secrets, generated files, shared helpers, or unclear ownership.

4. Recommend the first action.
   - If the requested change is clear, name the first file to inspect or test to run.
   - If context is missing, ask one focused question.

## Output Format

Return:

```markdown
## Project

## Request

## Commands

## Files To Read First

## Risks

## First Action
```

Keep the pack short enough that another agent can use it as working context without rereading the whole repository.
