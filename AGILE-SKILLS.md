# Agile Transformation Skill Suite

A set of 14 small, focused [Agent Skills](https://agentskills.io) for agile, product and transformation consultants. Built so a firm can plug in **its own knowledge base** and get an agent that works the way its consultants do. Designed first for **Microsoft Copilot** (Copilot Chat, Copilot Studio agents, Cowork), and portable to GitHub Copilot, Claude, and other tools that support the Agent Skills standard.

> Based on [claude-skill-management-consultant-B1](https://github.com/DogInfantry/claude-skill-management-consultant-B1) by DogInfantry. The original `skill/` folder is unchanged; this suite lives in `skills/`. See `NOTICE`.

## Why a separate suite?

The original skill is one large skill with 100+ reference files, which works well in Claude but exceeds Microsoft's Copilot skill packaging limits (about 20 companion files per skill, and files nested no deeper than `skill-name/folder/file`). This suite splits agile consulting into self-contained skills that each fit those limits, so each can be uploaded on its own and loaded only when relevant.

## The skills

| Skill | Use it for |
|---|---|
| `knowledge-base-first` | Searching your firm's knowledge base first, citing sources, flagging gaps. **Configure `references/firm-profile.md`.** |
| `agile-maturity-assessment` | Discovery diagnostics: interview guides, scoring rubric, heatmaps, findings |
| `operating-model-designer` | Target operating models, scaling options, decision rights, transition roadmaps |
| `workshop-designer` | Facilitator-ready agendas, methods, and follow-up for client workshops |
| `retrospective-facilitator` | Retro formats, run sheets, team health checks, write-ups with owned actions |
| `quarterly-planning-facilitator` | PI / big-room planning readiness, agenda, dependencies, ROAM, confidence vote |
| `backlog-coach` | Story quality (INVEST), acceptance criteria, splitting, WSJF and backlog health |
| `agile-metrics-okrs` | OKRs, flow and DORA metrics, outcome KPIs, transformation benefits |
| `leadership-coaching` | Coaching plans, GROW session prep, difficult conversations, question bank |
| `stakeholder-engagement-planner` | Stakeholder maps, change impact, comms plans, resistance playbook |
| `steering-report-writer` | Steerco packs, status reports, sponsor emails with honest RAG |
| `agile-proposal-builder` | Proposals, RFP responses, SoWs: win themes, phasing, assumptions, red team |
| `pyramid-executive-writing` | Minto/SCQA structure, exec summaries, action titles, deck storylines |
| `regulated-industry-lens` | Stress-testing agile designs against UK/EU financial-services regulation and controls |

## Structure

```
skills/
└── <skill-name>/            ← folder name = `name` in frontmatter
    ├── SKILL.md             ← frontmatter (name, description) + instructions
    └── references/          ← optional, one level only
        └── <file>.md
```

Every skill passes `scripts/validate_skills.py`, which enforces the Agent Skills spec plus Copilot's limits (≤20 companion files, ≤5 MB per file, ≤10 MB per skill, one folder level, ≤20 skills per Cowork package).

## Make it yours (5 minutes)

1. Fork this repo.
2. Fill in `skills/knowledge-base-first/references/firm-profile.md`: your firm name, where knowledge lives, your names for methods, confidentiality rules, house style.
3. Optional: replace the default rubric, templates and checklists in each skill's `references/` with your firm's versions. Keep file names, or update the paths in `SKILL.md`.
4. Run `python3 scripts/validate_skills.py` to check every skill still fits the spec and Copilot's limits.

Keep anything confidential (client names, proprietary methods) in a **private** fork or in your knowledge base, not in a public repo.

## Install

### Zip a skill for upload
Copilot uploads take one zip per skill, with `SKILL.md` at the **root** of the zip (not inside a folder). Zip the *contents* of the skill folder, not the folder itself:

- **Windows:** open `skills/<skill-name>/`, select `SKILL.md` and `references`, right-click → **Send to → Compressed (zipped) folder**.
- **Mac:** open `skills/<skill-name>/`, select `SKILL.md` and `references`, right-click → **Compress**.
- **Command line:** `cd skills/<skill-name> && zip -r ../../<skill-name>.zip .`

A skill with no `references/` folder can be uploaded as `SKILL.md` on its own.

### Copilot Studio agent (recommended for a team)
1. Create an agent; paste `copilot/agent-instructions.md` into **Instructions** and edit the brackets.
2. Add your knowledge base (SharePoint library, files) under **Knowledge**.
3. On the **Build** tab, add skills → **Upload** each skill's zip.
4. Test with the conversation starters; use the activity/reasoning view to check the right skill fires. A skill that fires too often has too broad a description; one that never fires has too narrow a description.

### Microsoft Copilot Chat (personal)
Home → Agents → More agents → Add → **Upload skill**, then upload each skill's zip. Requires a Microsoft 365 Copilot licence.

### Copilot Cowork (personal, no admin)
Copy the skill folders from `skills/` into OneDrive `/Documents/Cowork/skills/` (lowercase) from a desktop browser or synced folder, then start a new conversation. No zipping needed.

### GitHub Copilot (VS Code, CLI, cloud agent)
Copy the skill folders into `.github/skills/` in a repo, or `~/.copilot/skills/` for personal use.

### Claude
Copy the skill folders into `~/.claude/skills/` (Claude Code) or upload each skill's zip under Settings → Capabilities → Skills.

Microsoft's skill features are changing quickly and some are in preview. Check current Microsoft documentation if menus differ from the above.

## Design principles

- **Knowledge base first**: the agent reuses your firm's material and cites it; generic content is the fallback.
- **No invention**: placeholders instead of made-up credentials, numbers or regulations.
- **Small and routable**: each description says when to use the skill and when not to, so the orchestrator picks the right one.
- **Instructions vs skills**: always-true behaviour lives in the agent instructions; task procedures live in skills.

## Contributing

PRs welcome: new skills (e.g. value stream mapping, agile HR, product discovery), sector reference files for `regulated-industry-lens` (healthcare, energy, public sector, other jurisdictions), and improved templates. Run the validator before opening a PR.
