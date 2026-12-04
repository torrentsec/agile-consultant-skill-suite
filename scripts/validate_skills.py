#!/usr/bin/env python3
"""Validate every skill so it loads in Microsoft Copilot, GitHub Copilot and Claude.

Layout: skills/<collection>/<skill-name>/SKILL.md (+ optional references/, assets/, scripts/)

The rules are the strictest common denominator of the platforms' published limits:
  - SKILL.md has YAML frontmatter with exactly `name` and `description`
  - name: 1-64 chars, lowercase letters/digits/hyphens, no leading, trailing or double
    hyphens, matches the folder name, unique across the repo
  - description: 1-1024 chars (warning above 500)
  - SKILL.md body under 20,000 characters (Microsoft) and 500 lines (Claude guidance)
  - companion files at most one folder below the skill (skill/<folder>/<file>), which keeps
    every skill within Agent Builder's maximum directory depth of 3
  - <= 20 companion files, <= 5 MB per file, <= 10 MB per skill (Cowork)
  - companion files are .md, .txt, .csv or .json only: no scripts or executable code,
    because corporate environments block them and the skills must work without running anything
  - file names: lowercase letters, digits, hyphens, underscores, dots; no spaces
  - text files are UTF-8 with LF line endings
  - every `references/` or `assets/` path mentioned in a skill's .md files exists
  - (warning) reference files over 45 KB have a "## Contents" list, so the agent can navigate them
  - <= 20 skills per collection, so a collection fits one Cowork plugin package

Extra checks on the source skills (skills/), not on generated packs, all warnings only:
  - the description has a "Not for ..." or "Do not use ..." clause, so neighbouring
    skills don't compete for the same request
  - every reference .md file has a "> **Last reviewed:** YYYY-MM" line under its title;
    files marked "not recorded" or reviewed over 12 months ago are counted (list them
    with --stale)
  - every skill is the expected skill for at least one routing prompt in docs/evals.json,
    every skill named there exists, and every prompt there also appears in docs/evals.md

Usage: python3 scripts/validate_skills.py [skills_dir] [--stale]     Exit code 1 on any error.
"""
import datetime
import json
import pathlib
import re
import sys

MAX_FILES, MAX_FILE_BYTES, MAX_SKILL_BYTES = 20, 5 * 1024 * 1024, 10 * 1024 * 1024
MAX_BODY_CHARS, MAX_BODY_LINES, MAX_PER_COLLECTION = 20_000, 500, 20
LONG_FILE_BYTES = 45_000  # long references need a contents list (warning only)
ALLOWED_EXT = {".md", ".txt", ".csv", ".json"}  # no scripts: skills must work without running code
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FILE_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
REDIRECT_RE = re.compile(r"\b(Not for|Do not use)\b")
REVIEWED_RE = re.compile(r"^> \*\*Last reviewed:\*\* (?:(\d{4})-(\d{2})|not recorded)", re.M)
STALE_MONTHS = 12


def frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    data = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            data[m.group(1)] = m.group(2).strip().strip("'\"")
    return data, text[end + 4:].lstrip("\n")


def check_skill(skill, errors, warnings, source=False, stale=None):
    tag = f"{skill.parent.name}/{skill.name}"
    md = skill / "SKILL.md"
    if not md.is_file():
        errors.append(f"{tag}: no SKILL.md at the skill folder root")
        return None
    fm, body = frontmatter(md.read_text(encoding="utf-8"))
    if fm is None:
        errors.append(f"{tag}: SKILL.md has no YAML frontmatter")
        return None
    name, desc = fm.get("name", ""), fm.get("description", "")
    if set(fm) != {"name", "description"}:
        errors.append(f"{tag}: frontmatter must have exactly name and description (found {sorted(fm)})")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{tag}: name '{name}' must be 1-64 chars of lowercase letters, digits and single hyphens")
    if name != skill.name:
        errors.append(f"{tag}: name '{name}' must match the folder name")
    if not 1 <= len(desc) <= 1024:
        errors.append(f"{tag}: description is {len(desc)} chars (must be 1-1024)")
    elif len(desc) > 500:
        warnings.append(f"{tag}: description is {len(desc)} chars; over 500 may be truncated in some UIs")
    if source and desc and not REDIRECT_RE.search(desc):
        warnings.append(f"{tag}: description has no 'Not for ... (use X)' clause; name the neighbouring skill to use instead")
    if len(body) >= MAX_BODY_CHARS:
        errors.append(f"{tag}: SKILL.md body is {len(body)} chars (must be under {MAX_BODY_CHARS})")
    if body.count("\n") > MAX_BODY_LINES:
        errors.append(f"{tag}: SKILL.md body is {body.count(chr(10))} lines (keep to {MAX_BODY_LINES})")

    files = [p for p in skill.rglob("*") if p.is_file()]
    companions = [p for p in files if p != md]
    if len(companions) > MAX_FILES:
        errors.append(f"{tag}: {len(companions)} companion files (max {MAX_FILES})")
    total = sum(p.stat().st_size for p in files)
    if total > MAX_SKILL_BYTES:
        errors.append(f"{tag}: {total} bytes in total (max {MAX_SKILL_BYTES})")
    for p in files:
        rel = p.relative_to(skill)
        if len(rel.parts) > 2:
            errors.append(f"{tag}: {rel} is nested too deep (use skill/<folder>/<file>)")
        if p.suffix not in ALLOWED_EXT:
            errors.append(f"{tag}: {rel} has file type {p.suffix or '(none)'}; use {sorted(ALLOWED_EXT)}")
        if not all(FILE_RE.match(part) for part in rel.parts) and p != md:
            errors.append(f"{tag}: {rel} needs a lowercase name with no spaces or special characters")
        if p.stat().st_size > MAX_FILE_BYTES:
            errors.append(f"{tag}: {rel} is over 5 MB")
        raw = p.read_bytes()
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"{tag}: {rel} is not UTF-8")
        if b"\r\n" in raw:
            errors.append(f"{tag}: {rel} has Windows (CRLF) line endings; use LF")
        if p.suffix == ".md" and p != md and p.stat().st_size > LONG_FILE_BYTES:
            if not re.search(r"^## (Contents|Table of contents)", p.read_text(encoding="utf-8"), re.M | re.I):
                warnings.append(f"{tag}: {rel} is over {LONG_FILE_BYTES // 1000} KB; add a '## Contents' list near the top so the agent can go straight to a section")
        if source and p.suffix == ".md" and rel.parts[0] == "references":
            head = "\n".join(p.read_text(encoding="utf-8").split("\n")[:6])
            m = REVIEWED_RE.search(head)
            if not m:
                warnings.append(f"{tag}: {rel} has no '> **Last reviewed:** YYYY-MM' line under its title")
            elif stale is not None:
                today = datetime.date.today()
                if not m.group(1) or (today.year - int(m.group(1))) * 12 + today.month - int(m.group(2)) > STALE_MONTHS:
                    stale.append(f"{tag}: {rel}")
        if p.suffix == ".md":
            for ref in set(re.findall(r"`((?:references|assets)/[^`\s]+)`", p.read_text(encoding="utf-8"))):
                if not (skill / ref).is_file():
                    errors.append(f"{tag}: {rel} points to missing file {ref}")
    return name


def check_evals(root, names, warnings):
    path = root.resolve().parent / "docs" / "evals.json"
    if not path.is_file():
        warnings.append("docs/evals.json not found; routing coverage not checked")
        return
    try:
        evals = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        warnings.append(f"docs/evals.json is not valid JSON: {e}")
        return
    covered = set()
    for case in evals.get("routing", []):
        for key in ("expect", "not"):
            vals = case.get(key) or []
            for skill in [vals] if isinstance(vals, str) else vals:
                if skill not in names:
                    warnings.append(f"docs/evals.json: '{case.get('prompt', '')[:50]}' names unknown skill '{skill}'")
        if case.get("expect"):
            covered.add(case["expect"])
    md = path.with_name("evals.md")
    md_text = md.read_text(encoding="utf-8") if md.is_file() else ""
    for case in evals.get("routing", []) + evals.get("negative", []):
        if f'"{case.get("prompt", "")}"' not in md_text:
            warnings.append(f"docs/evals.json: '{case.get('prompt', '')[:50]}' is not in docs/evals.md; keep the two in step")
    for skill in sorted(set(names) - covered):
        warnings.append(f"{skill}: no routing prompt in docs/evals.json expects this skill")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = pathlib.Path(args[0] if args else "skills")
    source = root.resolve().name == "skills"
    errors, warnings, names, count, stale = [], [], {}, 0, []
    for collection in sorted(p for p in root.iterdir() if p.is_dir()):
        skills = sorted(p for p in collection.iterdir() if p.is_dir())
        if len(skills) > MAX_PER_COLLECTION:
            errors.append(f"{collection.name}: {len(skills)} skills (max {MAX_PER_COLLECTION} per Cowork package)")
        for skill in skills:
            count += 1
            name = check_skill(skill, errors, warnings, source, stale)
            if name:
                names.setdefault(name, []).append(f"{collection.name}/{skill.name}")
    for name, where in names.items():
        if len(where) > 1:
            errors.append(f"duplicate skill name '{name}' in {where}")
    if source:
        check_evals(root, names, warnings)
        if stale:
            warnings.append(f"{len(stale)} reference files have no recorded review or one over {STALE_MONTHS} months old; "
                            "check their dated figures and rules, then update the line (list them with --stale)")
            if "--stale" in sys.argv:
                for s in stale:
                    print(f"STALE {s}")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"{count} skills checked: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
