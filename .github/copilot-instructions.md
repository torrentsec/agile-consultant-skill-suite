# Copilot instructions for this repository

This repository contains Agent Skills for consultants under `skills/<collection>/<skill-name>/`.

When answering consulting, agile or strategy questions in this repo, use the skill whose `description` matches the task, and open files in its `references/` folder only when needed.

When changing skills:
- Keep each skill within Microsoft Copilot's limits: frontmatter with only `name` and `description`; instructions under 20,000 characters; at most 20 companion files in a single subfolder; Markdown only, no scripts; lowercase hyphenated file names; UTF-8 with LF line endings.
- Never add scripts or executable code to a skill; skills must work without running anything.
- The checks in `scripts/validate_skills.py` run automatically on every pull request; fix every error they report.
- Don't add instructions that hide sources, and don't add confidential client material.
- `packs/` is generated from `skills/` automatically by a GitHub Action (definitions in `packs/packs.json`). Edit skills on `main`; never edit packs by hand.
