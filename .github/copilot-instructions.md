# Copilot instructions for this repository

This repository contains Agent Skills for consultants under `skills/<collection>/<skill-name>/`.

When answering consulting, agile or strategy questions in this repo, use the skill whose `description` matches the task, and open files in its `references/` folder only when needed.

When changing skills:
- Keep each skill within Microsoft Copilot's limits: frontmatter with only `name` and `description`; instructions under 20,000 characters; at most 20 companion files in a single subfolder; Markdown only; lowercase hyphenated file names; UTF-8 with LF line endings.
- Run `python3 scripts/validate_skills.py` and fix every error.
- Don't add instructions that hide sources, and don't add confidential client material.
- `packs/` is generated from `skills/` by `python3 scripts/build_packs.py` (definitions in `packs/packs.json`). Edit skills, then rebuild; never edit packs by hand.
