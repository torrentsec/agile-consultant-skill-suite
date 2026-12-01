#!/usr/bin/env python3
"""Validate skills/ against the Agent Skills spec and Microsoft Copilot packaging limits.

Checks per skill folder:
  - SKILL.md exists at the folder root with YAML frontmatter
  - frontmatter has `name` and `description` (other keys produce a warning:
    Copilot Chat / Cowork expect only these two)
  - name is kebab-case, <= 64 chars and matches the folder name
  - description is 10-1024 chars (warning above 500, which some Copilot
    surfaces truncate)
  - SKILL.md body <= 500 lines
  - companion files nest at most one level (skill/<subfolder>/<file>)
  - <= 20 companion files, <= 5 MB per file, <= 10 MB per skill
  - every `references/...` path mentioned in SKILL.md exists
Suite-level: <= 20 skills (Cowork plugin limit), unique names.

Usage: python3 scripts/validate_skills.py [skills_dir]
Exit code 1 on any error.
"""
import pathlib
import re
import sys

MAX_FILES = 20
MAX_FILE_BYTES = 5 * 1024 * 1024
MAX_SKILL_BYTES = 10 * 1024 * 1024
MAX_SKILLS = 20
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    fm, body = text[4:end], text[end + 4:]
    data = {}
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            data[m.group(1)] = m.group(2).strip().strip("'\"")
    return data, body


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    errors, warnings, names = [], [], []
    skills = sorted(p for p in root.iterdir() if p.is_dir())
    if len(skills) > MAX_SKILLS:
        warnings.append(f"{len(skills)} skills: a single Cowork plugin package holds at most {MAX_SKILLS}")

    for skill in skills:
        tag = skill.name
        md = skill / "SKILL.md"
        if not md.is_file():
            errors.append(f"{tag}: missing SKILL.md at folder root")
            continue
        fm, body = parse_frontmatter(md.read_text(encoding="utf-8"))
        if fm is None:
            errors.append(f"{tag}: SKILL.md has no YAML frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        extra = set(fm) - {"name", "description"}
        if extra:
            warnings.append(f"{tag}: extra frontmatter keys {sorted(extra)} may be ignored or rejected by Copilot")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{tag}: name '{name}' must be kebab-case and <= 64 chars")
        if name != tag:
            errors.append(f"{tag}: name '{name}' must match folder name")
        if not 10 <= len(desc) <= 1024:
            errors.append(f"{tag}: description is {len(desc)} chars (must be 10-1024)")
        elif len(desc) > 500:
            warnings.append(f"{tag}: description is {len(desc)} chars (>500 may be truncated in some Copilot surfaces)")
        lines = body.count("\n")
        if lines > 500:
            errors.append(f"{tag}: SKILL.md body is {lines} lines (keep <= 500)")
        names.append(name)

        files = [p for p in skill.rglob("*") if p.is_file()]
        companions = [p for p in files if p != md]
        total = sum(p.stat().st_size for p in files)
        if len(companions) > MAX_FILES:
            errors.append(f"{tag}: {len(companions)} companion files (max {MAX_FILES})")
        if total > MAX_SKILL_BYTES:
            errors.append(f"{tag}: {total} bytes total (max {MAX_SKILL_BYTES})")
        for p in files:
            rel = p.relative_to(skill)
            if len(rel.parts) > 2:
                errors.append(f"{tag}: {rel} is nested too deep (max skill/<folder>/<file>)")
            if p.stat().st_size > MAX_FILE_BYTES:
                errors.append(f"{tag}: {rel} exceeds 5 MB")
        for ref in set(re.findall(r"`((?:references|assets|scripts)/[^`]+)`", body)):
            if not (skill / ref).is_file():
                errors.append(f"{tag}: SKILL.md references missing file {ref}")

    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        errors.append(f"duplicate skill names: {sorted(dupes)}")

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"{len(skills)} skills checked: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
