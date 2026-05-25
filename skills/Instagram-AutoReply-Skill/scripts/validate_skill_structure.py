#!/usr/bin/env python3
"""
Validate that the Instagram-AutoReply-Skill directory contains all required files.
Usage: python3 validate_skill_structure.py
"""

import os
import sys

SKILL_NAME = "Instagram-AutoReply-Skill"

REQUIRED_REFERENCES = [
    "instagram-api-guide.md",
    "keyword-matching-patterns.md",
    "reply-templates-guide.md",
    "automation-platforms.md",
    "rate-limits-safety.md",
    "compliance-guide.md",
]

REQUIRED_SCRIPTS = [
    "generate_reply_config.py",
    "validate_skill_structure.py",
    "test_keyword_matcher.py",
]

REQUIRED_ASSETS = [
    "reply-config-template.json",
    "sample-replies-template.md",
    "setup-checklist.md",
]


def find_skill_root():
    current = os.path.dirname(os.path.abspath(__file__))
    while current != os.path.dirname(current):
        candidate = os.path.join(current, "skills", SKILL_NAME)
        if os.path.isdir(candidate):
            return candidate
        current = os.path.dirname(current)
    return None


def check_frontmatter(skill_md_path: str) -> list:
    errors = []
    with open(skill_md_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    if not lines or lines[0] != "---":
        errors.append("SKILL.md is missing opening '---' frontmatter delimiter")
        return errors

    try:
        end_index = lines.index("---", 1)
    except ValueError:
        errors.append("SKILL.md is missing closing '---' frontmatter delimiter")
        return errors

    frontmatter_lines = lines[1:end_index]
    fields = {}
    for line in frontmatter_lines:
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()

    if "name" not in fields or not fields["name"]:
        errors.append("SKILL.md frontmatter missing 'name' field")
    if "description" not in fields or not fields["description"]:
        errors.append("SKILL.md frontmatter missing 'description' field")

    return errors


def validate(skill_dir: str) -> list:
    errors = []

    skill_md = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(skill_md):
        errors.append("Missing: SKILL.md")
    else:
        errors.extend(check_frontmatter(skill_md))

    for ref in REQUIRED_REFERENCES:
        path = os.path.join(skill_dir, "references", ref)
        if not os.path.isfile(path):
            errors.append(f"Missing reference: {ref}")

    for script in REQUIRED_SCRIPTS:
        path = os.path.join(skill_dir, "scripts", script)
        if not os.path.isfile(path):
            errors.append(f"Missing script: {script}")

    for asset in REQUIRED_ASSETS:
        path = os.path.join(skill_dir, "assets", asset)
        if not os.path.isfile(path):
            errors.append(f"Missing asset: {asset}")

    return errors


def main():
    skill_dir = find_skill_root()
    if not skill_dir:
        print(f"Error: Could not locate skills/{SKILL_NAME} directory.")
        sys.exit(1)

    print(f"Validating: {skill_dir}\n")
    errors = validate(skill_dir)

    if not errors:
        print("Validation passed: all required skill files are present.")
        sys.exit(0)

    print(f"Validation failed with {len(errors)} issue(s):")
    for err in errors:
        print(f"  - {err}")
    sys.exit(1)


if __name__ == "__main__":
    main()
