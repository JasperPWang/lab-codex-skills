#!/usr/bin/env python3
"""Standard-library skill validator for shared bundles.

This intentionally checks only the portable invariants needed before publishing:
frontmatter exists, `name` and `description` are present, and the name is valid.
It avoids requiring PyYAML on lab machines.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")


def extract_frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = re.search(r"(?m)^---[ \t]*$", text[4:])
    if not end:
        raise ValueError("unterminated YAML frontmatter")
    return text[4:4 + end.start()]


def has_description(frontmatter: str) -> bool:
    match = re.search(r"(?m)^description[ \t]*:(.*)$", frontmatter)
    if not match:
        return False
    value = re.sub(r"\s+#.*$", "", match[1]).strip()
    if not value or value.startswith(("|", ">")):
        # Accept multiline scalars, but never consume the next top-level key.
        for line in frontmatter[match.end():].splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            return line.startswith(" ")
        return False
    return value.lower() not in ("null", "~") and bool(value.strip("'\"").strip())


def parse_name(frontmatter: str) -> str:
    match = re.search(r"(?m)^name[ \t]*:[ \t]*(.+)$", frontmatter)
    if not match:
        raise ValueError("missing name")
    value = match.group(1).strip().strip('"').strip("'")
    if not NAME_RE.match(value) or value.startswith("-") or value.endswith("-") or "--" in value:
        raise ValueError(f"invalid skill name: {value!r}")
    return value


def validate_skill(skill_dir: Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        raise ValueError("SKILL.md not found")
    frontmatter = extract_frontmatter(skill_md.read_text(encoding="utf-8"))
    parse_name(frontmatter)
    if not has_description(frontmatter):
        raise ValueError("missing description")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: simple-validate-skills.py <skill-root>", file=sys.stderr)
        return 2

    root = Path(argv[1])
    count = 0
    failures: list[str] = []
    for skill_md in sorted(root.glob("*/SKILL.md")):
        skill_dir = skill_md.parent
        try:
            validate_skill(skill_dir)
            count += 1
        except Exception as exc:  # noqa: BLE001 - report every validation issue.
            failures.append(f"{skill_dir.name}: {exc}")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    if count == 0:
        print("no skills found", file=sys.stderr)
        return 1

    print(f"validated skills: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

