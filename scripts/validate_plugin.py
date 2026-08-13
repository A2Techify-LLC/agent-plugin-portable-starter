#!/usr/bin/env python3
"""Small local validator for the portable parts of this starter plugin."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
ALLOWED_MANIFEST_KEYS = {
    "$schema",
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "extensions",
}
NAME_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def fail(message: str) -> None:
    print(f"validation failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_manifest() -> dict:
    manifest_path = ROOT / "plugin.json"
    if not manifest_path.exists():
        fail("plugin.json is missing")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"plugin.json is not valid JSON: {exc}")
    if not isinstance(manifest, dict):
        fail("plugin.json must contain a JSON object")
    return manifest


def validate_manifest(manifest: dict) -> None:
    unknown = sorted(set(manifest) - ALLOWED_MANIFEST_KEYS)
    if unknown:
        fail(f"plugin.json has unsupported top-level fields: {', '.join(unknown)}")
    if manifest.get("$schema") != PLUGIN_SCHEMA:
        fail("plugin.json has the wrong Agent Plugins schema")
    name = manifest.get("name")
    if not isinstance(name, str) or not NAME_PATTERN.match(name):
        fail("plugin.json name must be 1-64 characters using letters, numbers, dots, underscores, or hyphens")
    if "keywords" in manifest and not all(isinstance(item, str) for item in manifest["keywords"]):
        fail("plugin.json keywords must be strings")
    author = manifest.get("author")
    if author is not None:
        if not isinstance(author, dict):
            fail("plugin.json author must be an object")
        if set(author) - {"name", "email", "url"}:
            fail("plugin.json author may only contain name, email, and url")
        if not all(isinstance(value, str) for value in author.values()):
            fail("plugin.json author values must be strings")


def validate_skills() -> None:
    skills_dir = ROOT / "skills"
    if not skills_dir.exists():
        return
    for skill_dir in sorted(path for path in skills_dir.iterdir() if path.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            fail(f"{skill_dir.relative_to(ROOT)} is missing SKILL.md")
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            fail(f"{skill_md.relative_to(ROOT)} is missing YAML front matter")
        front_matter = text.split("---", 2)[1]
        expected = f"name: {skill_dir.name}"
        if expected not in front_matter:
            fail(f"{skill_md.relative_to(ROOT)} must declare {expected!r}")
        if "description:" not in front_matter:
            fail(f"{skill_md.relative_to(ROOT)} is missing a description")


def main() -> None:
    manifest = load_manifest()
    validate_manifest(manifest)
    validate_skills()
    print("plugin validation passed")


if __name__ == "__main__":
    main()
