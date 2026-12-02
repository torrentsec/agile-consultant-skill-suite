# Consulting Skills for Copilot

This repository is a set of Agent Skills for consultants: agile transformation, management consulting and core consulting tasks.

- Skills live in `skills/<collection>/<skill-name>/SKILL.md`. Each `SKILL.md` has a `description` saying when to use it; load the skill whose description matches the task, then open its `references/` files only when a step needs them.
- Start with `skills/core/knowledge-base-first/` whenever the user's own firm material may exist.
- Label example figures `[ILLUSTRATIVE]`, mark unverified facts `[TO VERIFY]`, and never invent sources.

When editing this repository:
- Follow `CONTRIBUTING.md`. Skills must pass the checks in `scripts/validate_skills.py`, which GitHub runs on every pull request.
- Keep `NOTICE` intact.
- `packs/` is generated from `skills/` automatically by a GitHub Action (definitions in `packs/packs.json`). Edit skills on `main`; never edit packs by hand.
