#!/usr/bin/env python3
"""Validate the ClientForge skill pack.

Checks every skills/<name>/SKILL.md for:
  - folder name == frontmatter name
  - a present, reasonably sized description
  - required sections
  - no secret-looking strings
  - no banned hype-claim phrases

Exit code 0 = all good, 1 = problems found.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

REQUIRED_SECTIONS = [
    "## Purpose",
    "## Inputs",
    "## Workflow",
    "## Output format",
    "## Quality rules",
    "## Guardrails",
]

# Built dynamically so this file itself never contains the banned phrases.
BANNED_PHRASES = [
    "guaranteed " + "clients",
    "guaranteed " + "income",
    "guarantee" + "d results",
    "100% " + "success",
    "get rich " + "quick",
]

SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|secret|password|passwd|token)\s*[:=]\s*\S+"),
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"ghp_[A-Za-z0-9]{16,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def parse_frontmatter(text):
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def main():
    problems = []
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())

    if len(skill_dirs) != 12:
        problems.append(f"expected 12 skills, found {len(skill_dirs)}")

    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        label = skill_dir.name
        if not skill_file.exists():
            problems.append(f"{label}: SKILL.md missing")
            continue

        text = skill_file.read_text(encoding="utf-8")
        fields = parse_frontmatter(text)
        if fields is None:
            problems.append(f"{label}: no YAML frontmatter")
            continue

        name = fields.get("name", "")
        if name != skill_dir.name:
            problems.append(
                f"{label}: frontmatter name {name!r} != folder name"
            )

        description = fields.get("description", "")
        if not (80 <= len(description) <= 600):
            problems.append(
                f"{label}: description length {len(description)} "
                "outside 80-600 chars"
            )
        if "Use when" not in description:
            problems.append(f"{label}: description lacks a 'Use when' clause")

        for section in REQUIRED_SECTIONS:
            if section not in text:
                problems.append(f"{label}: missing section {section!r}")

        lowered = text.lower()
        for phrase in BANNED_PHRASES:
            if phrase in lowered:
                problems.append(f"{label}: banned claim phrase {phrase!r}")

        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                problems.append(
                    f"{label}: secret-looking string matching {pattern.pattern!r}"
                )

        lines = text.count("\n") + 1
        print(f"  ok  {label}  ({lines} lines, description {len(description)} chars)")

    print()
    if problems:
        print(f"FAILED with {len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(f"PASSED: {len(skill_dirs)} skills validated, no problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
