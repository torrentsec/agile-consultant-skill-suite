#!/usr/bin/env python3
"""Run the routing prompts in docs/evals.json against a model and report which skill it picks.

This approximates the first stage of skill loading in Copilot and Claude: the model sees
only each skill's name and description and must choose one (or none). It tests the
descriptions, not the skill bodies. Still check routing in the real agent's activity view.

Needs the Anthropic Python SDK (pip install anthropic) and a credential
(`ant auth login`, or set ANTHROPIC_API_KEY). Each run calls the API once per prompt
and is billed; the skill list is cached between calls to keep the cost down.

Usage:
  python3 scripts/run_routing_evals.py                    run every prompt
  python3 scripts/run_routing_evals.py --only backlog     prompts whose expected skill contains "backlog"
  python3 scripts/run_routing_evals.py --model claude-opus-5-5
Exit code 1 if any prompt routes to the wrong skill.
"""
import argparse
import json
import pathlib
import re
import sys

import anthropic

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_skills():
    skills = {}
    for md in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        text = md.read_text(encoding="utf-8")
        name = re.search(r"^name:\s*(.+)$", text, re.M).group(1).strip()
        desc = re.search(r"^description:\s*(.+)$", text, re.M).group(1).strip()
        skills[name] = desc
    return skills


def build_system(skills):
    listing = "\n".join(f"- {n}: {d}" for n, d in skills.items())
    return (
        "You are the skill router for a consultant's assistant. Read the user's request and pick "
        "the one installed skill that should load for it, using only the names and descriptions below. "
        "If no skill fits (small talk, a general fact, a task unrelated to consulting work), answer none.\n\n"
        "Reply with only the skill name, or the word none. No other text.\n\n"
        f"Installed skills:\n{listing}"
    )


def route(client, model, system, prompt):
    response = client.beta.messages.create(
        model=model,
        max_tokens=2000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "low"},
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": prompt}],
    )
    if response.stop_reason == "refusal":
        return "(refused)"
    text = "".join(b.text for b in response.content if b.type == "text").strip().lower()
    return text.split()[0].strip("`.\"'") if text else "(empty)"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--model", default="claude-opus-5-5")
    parser.add_argument("--only", help="run only prompts whose expected skill contains this text")
    args = parser.parse_args()

    skills = load_skills()
    evals = json.loads((ROOT / "docs" / "evals.json").read_text(encoding="utf-8"))
    cases = [(c["prompt"], c["expect"], c.get("not", [])) for c in evals["routing"]]
    cases += [(c["prompt"], "none", []) for c in evals.get("negative", [])]
    if args.only:
        cases = [c for c in cases if args.only in c[1]]

    client = anthropic.Anthropic()
    system = build_system(skills)
    failures = 0
    for prompt, expect, avoid in cases:
        try:
            got = route(client, args.model, system, prompt)
        except anthropic.APIConnectionError as e:
            sys.exit(f"Could not reach the API: {e}")
        except anthropic.APIStatusError as e:
            sys.exit(f"API error {e.status_code}: {e.message}")
        ok = got == expect
        failures += not ok
        note = " (a skill it must not pick)" if got in avoid else ""
        print(f"{'PASS' if ok else 'FAIL'}  {prompt[:70]:<70}  expected {expect}, got {got}{note}")
    print(f"\n{len(cases) - failures}/{len(cases)} prompts routed as expected")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
