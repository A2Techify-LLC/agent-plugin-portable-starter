# Agent Plugin Portable Starter

This is a tiny Agent Plugins 1.0 starter from A2Techify. It demonstrates the portable core that can be shared across compatible agent clients:

- a root `plugin.json` manifest,
- one Agent Skill under `skills/repo-context-pack/SKILL.md`,
- local validation with no paid API, account, or secret.

The example skill helps an agent build a short repository context pack before it starts coding. That makes the repo useful as a starter package and as a practical pattern for internal engineering plugins.

## Why This Exists

Agent Plugins 1.0 standardizes how reusable agent capabilities are packaged. The portable core is intentionally small:

- metadata in `plugin.json`,
- skills in immediate child directories of `skills/`,
- optional MCP server configuration in root `mcp.json`.

Client-specific capabilities should live in documented extension namespaces instead of being mixed into the portable manifest.

## Layout

```text
agent-plugin-portable-starter/
├── plugin.json
├── skills/
│   └── repo-context-pack/
│       ├── SKILL.md
│       └── references/
│           └── checklist.md
├── scripts/
│   └── validate_plugin.py
├── tests/
│   └── test_validate_plugin.py
├── README.md
└── LICENSE
```

## Run The Smoke Test

Use the Python standard library validator:

```bash
python scripts/validate_plugin.py
```

Run the test with `pytest` if you have it installed:

```bash
python -m pytest
```

The validator is intentionally small. It checks the starter's portable structure, but it is not a replacement for a full client implementation or the official schemas.

## Adapt This Starter

1. Rename the package and update `plugin.json`.
2. Replace `skills/repo-context-pack/SKILL.md` with your own skill.
3. Keep each skill in `skills/<skill-name>/SKILL.md`.
4. Add `mcp.json` only when you have an actual MCP server to expose.
5. Put client-specific hooks, commands, UI, or marketplace files under a documented reverse-domain extension namespace.
6. Re-run `python scripts/validate_plugin.py`.

## References

- Agent Plugins specification: https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md
- Agent Plugins example: https://github.com/agentplugins/agent-plugins-example
- GitHub changelog: https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app
