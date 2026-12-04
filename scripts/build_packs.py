#!/usr/bin/env python3
"""Build layered skill packs from skills/ according to packs/packs.json.

A pack is one skill that bundles several skills, so a Copilot agent can carry
the base layer plus a specialty, an industry and a geography within Agent
Builder's 8-skill limit.

Each pack contains:
  SKILL.md                         a router: which playbook to use for which request
  references/playbook-<skill>.md   each member skill's instructions
  references/<file>.md             each member skill's reference files
If a pack would exceed 20 companion files, reference files are combined into
larger bundle files (section headings mark each original file).

skills/ on main stays the single source of truth. The build fails if any skill
or reference file under skills/ is missing from every pack.

Usage:
  python3 scripts/build_packs.py           rebuild packs/<layer>/<pack>/
  python3 scripts/build_packs.py --check   fail if the committed packs are out of date
"""
import filecmp
import json
import pathlib
import re
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS, PACKS = ROOT / "skills", ROOT / "packs"
MAX_FILES = 20
KEEP_SEPARATE = {"firm-profile"}  # files people edit; never bundled


def split_frontmatter(text):
    end = text.find("\n---", 4)
    fm = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([a-z]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm, text[end + 4:].lstrip("\n")


def ref_summary(skill_dir, stem, body):
    """What a reference file is for: its row in the skill's reference table, else its title."""
    m = re.search(r"^\|\s*(.+?)\s*\|\s*`references/" + re.escape(stem) + r"\.md`\s*\|\s*$", body, re.M)
    if m:
        return m.group(1).replace("|", "/")
    for line in (skill_dir / "references" / f"{stem}.md").read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip().replace("|", "/")
    return stem


def load_members(spec):
    members = []
    for m in spec["skills"]:
        path, only = (m, None) if isinstance(m, str) else (m["skill"], m["refs"])
        d = SKILLS / path
        fm, body = split_frontmatter((d / "SKILL.md").read_text())
        refs = sorted(p.stem for p in (d / "references").glob("*.md")) if (d / "references").exists() else []
        order = {s: i for i, s in enumerate(re.findall(r"references/([a-z0-9-]+)\.md", body))}
        refs.sort(key=lambda s: (order.get(s, 10_000), s))
        if only is not None:
            missing = set(only) - set(refs)
            if missing:
                sys.exit(f"packs.json: {path} has no references {sorted(missing)}")
            refs = [r for r in refs if r in only]
        members.append(dict(path=path, name=d.name, desc=fm["description"], body=body, refs=refs, dir=d,
                            when={r: ref_summary(d, r, body) for r in refs}))
    return members


def plan_files(members):
    """Map each reference stem to (file name in pack, bundled?)."""
    n_play = len(members)
    loose = [(m["name"], r) for m in members for r in m["refs"]]
    stems = [r for _, r in loose]
    dupes = {s for s in stems if stems.count(s) > 1}
    if dupes:
        sys.exit(f"duplicate reference names within a pack: {sorted(dupes)}")
    if n_play + len(loose) <= MAX_FILES:
        return {r: (f"{r}.md", False) for _, r in loose}, {}
    budget = MAX_FILES - n_play - sum(1 for _, r in loose if r in KEEP_SEPARATE)
    mapping, bundles = {}, {}
    for _, r in loose:
        if r in KEEP_SEPARATE:
            mapping[r] = (f"{r}.md", False)
    groups = [(m["name"], [r for r in m["refs"] if r not in KEEP_SEPARATE]) for m in members]
    groups = [(n, rs) for n, rs in groups if rs]
    total = sum(len(rs) for _, rs in groups)
    alloc = {n: max(1, budget * len(rs) // total) for n, rs in groups}
    while sum(alloc.values()) > budget:
        biggest = max(alloc, key=alloc.get)
        alloc[biggest] -= 1
    for name, rs in groups:
        k = min(alloc[name], len(rs))
        size = -(-len(rs) // k)
        for i in range(k):
            chunk = rs[i * size:(i + 1) * size]
            if not chunk:
                continue
            fname = f"{name}-part-{i + 1}.md" if k > 1 else f"{name}-references.md"
            bundles[fname] = chunk
            for r in chunk:
                mapping[r] = (fname, True)
    return mapping, bundles


def pack_index(spec_all):
    """Which packs hold each skill (as a playbook) and each reference file."""
    skill_where, ref_where = {}, {}
    for layer, packs in spec_all.items():
        if layer.startswith("_"):
            continue
        for pack, spec in packs.items():
            for m in load_members(spec):
                skill_where.setdefault(m["name"], []).append(pack)
                for r in m["refs"]:
                    ref_where.setdefault(r, []).append(pack)
    return skill_where, ref_where


def name_packs(packs, current):
    packs = [p for p in packs if p != current]
    if not packs:
        return "another pack"
    if len(packs) == 1:
        return f"the **{packs[0]}** pack"
    return "the " + " or ".join(f"**{p}**" for p in packs[:2]) + " packs"


def rewrite(text, members, mapping, index, pack, home):
    skill_where, ref_where = index
    in_pack = {m["name"] for m in members}

    def ref_target(stem):
        fname, bundled = mapping[stem]
        return f"`references/{fname}`" + (f" (section \"Source file: {stem}.md\")" if bundled else "")

    def elsewhere(stem, skill):
        return f"`{stem}.md` (from the {skill} skill; in {name_packs(ref_where.get(stem, []), pack)})"

    # `x.md` (in the **S** skill)
    def cross(m):
        stem, skill = m.group(1), m.group(2)
        return ref_target(stem) if stem in mapping else elsewhere(stem, skill)
    text = re.sub(r"`([a-z0-9-]+)\.md` \(in the \*\*([a-z0-9-]+)\*\* skill\)", cross, text)

    # `references/x.md` inside a member
    def local(m):
        stem = m.group(1)
        if stem in mapping:
            return ref_target(stem)
        owner = home.get(stem)
        return elsewhere(stem, owner) if owner else m.group(0)
    text = re.sub(r"`references/([a-z0-9-]+)\.md`", local, text)

    # **skill-name** mentions
    def bold(m):
        s = m.group(1)
        if s in in_pack:
            return f"**{s}** (`references/playbook-{s}.md`)"
        if s in skill_where:
            return f"**{s}** (in {name_packs(skill_where[s], pack)})"
        return m.group(0)
    text = re.sub(r"\*\*([a-z0-9]+(?:-[a-z0-9]+)+)\*\*(?! \()", bold, text)
    return text


def drop_missing_rows(body, refs):
    out = []
    for line in body.splitlines():
        m = re.search(r"\| `references/([a-z0-9-]+)\.md` \|\s*$", line)
        if m and m.group(1) not in refs:
            continue
        out.append(line)
    return "\n".join(out) + "\n"


def build(dest, spec_all):
    index = pack_index(spec_all)
    home = {p.stem: p.parent.parent.name for p in SKILLS.glob("*/*/references/*.md")}
    covered_skills, covered_refs = set(), set()
    for layer, packs in spec_all.items():
        if layer.startswith("_"):
            continue
        for pack, spec in packs.items():
            members = load_members(spec)
            mapping, bundles = plan_files(members)
            out = dest / layer / pack / "references"
            out.mkdir(parents=True)
            for m in members:
                covered_skills.add(m["path"])
                covered_refs.update(f"{m['path']}/{r}" for r in m["refs"])
                body = drop_missing_rows(m["body"], set(m["refs"]))
                body = rewrite(body, members, mapping, index, pack, home)
                (out / f"playbook-{m['name']}.md").write_text(
                    f"# Playbook: {m['name']}\n\n> Use when: {m['desc']}\n\n{body}")
            for m in members:
                for r in m["refs"]:
                    fname, bundled = mapping[r]
                    if bundled:
                        continue
                    src = (m["dir"] / "references" / f"{r}.md").read_text()
                    (out / fname).write_text(rewrite(src, members, mapping, index, pack, home))
            for fname, stems in bundles.items():
                owner = next(m for m in members if stems[0] in m["refs"])
                parts = [f"# Bundled reference files from the {owner['name']} skill\n\n"
                         "## Contents\n\n"
                         "This file combines several reference files. Find the section you need in the table, "
                         "then go to its heading (\"Source file: <name>.md\") and read only that section.\n\n"
                         "| Section | Use it for |\n|---|---|\n"
                         + "".join(f"| Source file: {s}.md | {owner['when'][s]} |\n" for s in stems)]
                for s in stems:
                    src = (owner["dir"] / "references" / f"{s}.md").read_text()
                    parts.append(f"\n---\n\n# Source file: {s}.md\n\n" + rewrite(src, members, mapping, index, pack, home))
                (out / fname).write_text("".join(parts))
            (dest / layer / pack / "SKILL.md").write_text(router(pack, layer, spec, members, mapping, bundles))
    all_skills = {str(p.parent.relative_to(SKILLS)) for p in SKILLS.glob("*/*/SKILL.md")}
    all_refs = {f"{p.parent.parent.relative_to(SKILLS)}/{p.stem}" for p in SKILLS.glob("*/*/references/*.md")}
    missing = sorted(all_skills - covered_skills) + sorted(all_refs - covered_refs)
    if missing:
        sys.exit("Not in any pack (add them to packs/packs.json):\n  " + "\n  ".join(missing))


def router(pack, layer, spec, members, mapping, bundles):
    lines = [
        "---", f"name: {pack}", f"description: {spec['description']}", "---", "",
        f"# {spec['title']}", "",
        "<!-- Generated automatically from skills/ on main. Edit the source skills, not this file. -->", "",
        f"This pack bundles {len(members)} skill{'s' if len(members) > 1 else ''} as playbooks.", "",
        "## How to use this pack", "",
        "1. Pick the playbook below whose \"Use when\" matches the request.",
        "2. Open that playbook in `references/` and follow it.",
        "3. Open other reference files only when the playbook points to them.",
        "4. When a playbook names a skill that isn't in this pack, it says which pack holds it; if that pack isn't installed, continue with general practice and say so.", "",
        "## Playbooks", "", "| Playbook | Use when | File |", "|---|---|---|",
    ]
    for m in members:
        lines.append(f"| {m['name']} | {m['desc'].replace('|', '/')} | `references/playbook-{m['name']}.md` |")
    lines += ["", "## Reference files", "",
              "Open only the file (and, in a combined file, only the section) the playbook step needs.", "",
              "| File | Contains | Use it for |", "|---|---|---|"]
    listed = set()
    for m in members:
        for r in m["refs"]:
            fname, bundled = mapping[r]
            if fname in listed:
                continue
            listed.add(fname)
            stems = bundles[fname] if bundled else [r]
            what = ", ".join(s + ".md" for s in stems)
            use = "; ".join(f"{s}.md: {m['when'][s]}" if bundled else m["when"][s] for s in stems)
            lines.append(f"| `references/{fname}` | {what} (from {m['name']}) | {use} |")
    lines += ["", "## Layers", "",
              "Agents are built in layers: the three base packs, then one specialty, one industry and one geography pack. "
              "An engagement-manager agent takes the lead pack in place of a specialty and orchestrates specialist agents. "
              "See `copilot/agents/README.md` in the repository.", ""]
    return "\n".join(lines)


def main():
    spec_all = json.loads((PACKS / "packs.json").read_text())
    layers = [k for k in spec_all if not k.startswith("_")]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        build(tmp, spec_all)
        if "--check" in sys.argv:
            def same(a, b):
                cmp = filecmp.dircmp(a, b)
                if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
                    return False
                return all(same(a / d, b / d) for d in cmp.common_dirs)
            stale = [l for l in layers if not (PACKS / l).exists() or not same(tmp / l, PACKS / l)]
            if stale:
                sys.exit(f"Packs out of date in {stale}: run python3 scripts/build_packs.py and commit.")
            print("Packs are up to date and cover every skill and reference file.")
            return
        for l in layers:
            shutil.rmtree(PACKS / l, ignore_errors=True)
            shutil.copytree(tmp / l, PACKS / l)
    print(f"Built packs in {', '.join(layers)}.")


if __name__ == "__main__":
    main()
