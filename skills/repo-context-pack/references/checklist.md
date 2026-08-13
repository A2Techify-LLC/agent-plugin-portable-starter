# Repo Context Pack Checklist

- The skill lives at `skills/repo-context-pack/SKILL.md`.
- The skill name in front matter matches its parent directory.
- The plugin root has `plugin.json`.
- `plugin.json` uses `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`.
- The manifest contains only Agent Plugins 1.0 top-level fields.
- No secrets, tokens, account IDs, or private infrastructure details are packaged.
- Any client-specific behavior goes in a documented reverse-domain extension directory, not the portable manifest.
