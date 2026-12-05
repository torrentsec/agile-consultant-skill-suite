#!/usr/bin/env python3
"""Check that each routing prompt in docs/evals.md picks the right skill.

Copilot's orchestrator chooses a skill from the installed skills' names and
descriptions alone. This script does the same with a Claude model: for every
prompt in tables A and A2 of docs/evals.md it shows the model only the names and
descriptions, asks which skill fits, and compares the answer with the expected
skill (and the "must not load" neighbour, where there is one).

It is a proxy, not the real host: a different model makes the choice. Use it to
catch description regressions early, then confirm important changes in Copilot.

Usage:
  python3 scripts/eval_routing.py                    # route against skills/
  python3 scripts/eval_routing.py --coverage         # offline checks only, no model calls
  python3 scripts/eval_routing.py --packs packs      # route against layered packs
  options: --model ID  --workers N  --min-pass 0.95  --report FILE  --only TEXT

Credentials: `ant auth login`, or set ANTHROPIC_API_KEY. Each run makes one
model call per prompt.
"""
import argparse
import concurrent.futures
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVALS = ROOT / "docs" / "evals.md"
ROW_RE = re.compile(r'^\|\s*"(?P<prompt>.+?)"\s*\|\s*(?P<expected>[^|]+?)\s*\|(?:\s*(?P<avoid>[^|]+?)\s*\|)?\s*$')
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)+")
DEFAULT_MODEL = "claude-opus-5-5"

SYSTEM = """You are the skill router of an AI assistant for consultants.
The user's message is shown next. Choose the one installed skill whose description best fits it, judging only by the names and descriptions below, exactly as an orchestrator does before any skill is loaded. Respect each description's "Not for ... (use X)" clauses. Answer "none" only if no skill fits at all.

Installed skills:
{catalogue}"""


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 4)
    fm = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([a-z]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip("'\"")
    return fm


def load_cases(path=EVALS):
    """Rows of tables A and A2: (prompt, expected skill, skills that must not load)."""
    text = path.read_text(encoding="utf-8")
    start, end = text.find("\n## A."), text.find("\n## B.")
    cases = []
    for line in text[start:end].splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        expected_cell = m.group("expected")
        names = NAME_RE.findall(expected_cell)
        if not names:
            continue
        avoid = NAME_RE.findall(expected_cell.split("(not", 1)[1]) if "(not" in expected_cell else []
        if m.group("avoid"):
            avoid += NAME_RE.findall(m.group("avoid"))
        cases.append({"prompt": m.group("prompt"), "expected": names[0], "avoid": sorted(set(avoid))})
    return cases


def load_skills(root):
    """name -> description for skills/<collection>/<skill>/SKILL.md."""
    return {p.parent.name: frontmatter(p)["description"] for p in sorted(root.glob("*/*/SKILL.md"))}


def load_packs(root):
    """(pack -> description, pack -> set of member skill names) from a packs/ folder."""
    spec = json.loads((root / "packs.json").read_text(encoding="utf-8"))
    descs, members = {}, {}
    for layer, packs in spec.items():
        if layer.startswith("_"):
            continue
        for pack, body in packs.items():
            descs[pack] = frontmatter(root / layer / pack / "SKILL.md")["description"]
            members[pack] = {(m if isinstance(m, str) else m["skill"]).split("/")[-1] for m in body["skills"]}
    return descs, members


def coverage(cases, names, members=None):
    """Offline checks: names exist, and every skill (or pack) has at least one prompt."""
    problems = []
    known = set().union(*members.values()) if members else set(names)
    for c in cases:
        for n in [c["expected"], *c["avoid"]]:
            if n not in known:
                problems.append(f'unknown skill "{n}" in prompt: {c["prompt"]}')
    expected = {c["expected"] for c in cases}
    if members:
        # Packs can hold skills that exist only on the packs branch (e.g. geo packs),
        # so an uncovered pack is a note, not a failure.
        for pack, skills in members.items():
            if not skills & expected:
                print(f"NOTE     pack {pack} has no routing prompt for any of its skills")
    else:
        for n in names:
            if n not in expected:
                problems.append(f"skill {n} has no routing prompt in docs/evals.md tables A or A2")
    return problems


def route(client, model, system, choices, prompt):
    """Ask the model which choice fits; returns (choice, reason)."""
    import anthropic

    schema = {
        "type": "object",
        "properties": {
            "skill": {"type": "string", "enum": choices + ["none"]},
            "reason": {"type": "string"},
        },
        "required": ["skill", "reason"],
        "additionalProperties": False,
    }
    try:
        response = client.beta.messages.create(
            model=model,
            max_tokens=4000,
            system=system,
            cache_control={"type": "ephemeral"},  # the catalogue is identical on every call
            messages=[{"role": "user", "content": prompt}],
            output_config={"effort": "low", "format": {"type": "json_schema", "schema": schema}},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
    except anthropic.AuthenticationError:
        raise
    except anthropic.RateLimitError:
        return "error", "rate limited after retries"
    except anthropic.APIStatusError as e:
        return "error", f"API error {e.status_code}: {e.message}"
    except anthropic.APIConnectionError:
        return "error", "network error"
    if response.stop_reason == "refusal":
        return "error", "model declined the request"
    text = next((b.text for b in response.content if b.type == "text"), "")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return "error", f"unparseable answer: {text[:80]}"
    return data["skill"], data["reason"]


def judge(case, choice, members=None):
    if choice == "error":
        return False
    if members:
        held = members.get(choice, set())
        return case["expected"] in held
    return choice == case["expected"] and choice not in case["avoid"]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--skills", default=str(ROOT / "skills"), help="skills folder (default: skills/)")
    ap.add_argument("--packs", help="route against a packs folder (layered-packs branch) instead of skills")
    ap.add_argument("--coverage", action="store_true", help="offline checks only; no model calls")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--min-pass", type=float, default=0.95, help="fail below this pass rate (default 0.95)")
    ap.add_argument("--report", help="also write a Markdown report to this file")
    ap.add_argument("--only", help="run only prompts containing this text")
    args = ap.parse_args()

    cases = load_cases()
    if args.packs:
        descs, members = load_packs(pathlib.Path(args.packs))
    else:
        descs, members = load_skills(pathlib.Path(args.skills)), None
        if not descs:
            sys.exit(f"no skills found under {args.skills}")

    problems = coverage(cases, list(descs), members)
    for p in problems:
        print(f"COVERAGE {p}")
    print(f"{len(cases)} routing prompts, {len(descs)} {'packs' if members else 'skills'}: {len(problems)} coverage problems")
    if args.coverage:
        sys.exit(1 if problems else 0)

    try:
        import anthropic
    except ImportError:
        sys.exit("pip install anthropic   (needed for model-based routing; use --coverage to skip)")

    if args.only:
        cases = [c for c in cases if args.only.lower() in c["prompt"].lower()]
    choices = sorted(descs)
    system = SYSTEM.format(catalogue="\n".join(f"- {n}: {descs[n]}" for n in choices))
    client = anthropic.Anthropic()

    results = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {pool.submit(route, client, args.model, system, choices, c["prompt"]): c for c in cases}
            for f in concurrent.futures.as_completed(futures):
                c = futures[f]
                choice, reason = f.result()
                results.append({**c, "choice": choice, "reason": reason, "pass": judge(c, choice, members)})
    except anthropic.AuthenticationError:
        sys.exit("No Anthropic credentials: run `ant auth login` or set ANTHROPIC_API_KEY")

    results.sort(key=lambda r: (r["pass"], r["expected"]))
    passed = sum(r["pass"] for r in results)
    rate = passed / len(results) if results else 1.0
    lines = [
        f"# Routing eval: {passed}/{len(results)} passed ({rate:.0%}), model {args.model}",
        "",
        "| Result | Prompt | Expected | Picked | Model's reason |",
        "|---|---|---|---|---|",
    ]
    for r in results:
        lines.append(f'| {"PASS" if r["pass"] else "FAIL"} | {r["prompt"]} | {r["expected"]} | {r["choice"]} | {r["reason"]} |')
    report = "\n".join(lines) + "\n"
    print(report)
    if args.report:
        pathlib.Path(args.report).write_text(report, encoding="utf-8")
    if problems or rate < args.min_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
