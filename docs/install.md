# Installing the skills

Each skill is a folder containing `SKILL.md` and, for most skills, a `references/` folder. Individual skills are in `skills/<collection>/<skill-name>/`; layered packs (also skills) are in `packs/<layer>/<pack-name>/`. Zip and upload either kind the same way. How you install a skill depends on where you use it. **Microsoft and Claude expect zip files built the opposite way round**, so read the right section.

Checked against the platforms' documentation in December 2026. These products change often; if a menu has moved, follow the current vendor documentation.

## Quick reference

| Where | What you upload | Zip layout |
|---|---|---|
| Microsoft Copilot Chat | One zip per skill (or `SKILL.md` alone) | `SKILL.md` **at the root** of the zip |
| Copilot Studio agent | One zip per skill | `SKILL.md` **at the root** of the zip |
| Agent Builder (Microsoft 365 Copilot) | One zip per skill, max 8 per agent | `SKILL.md` **at the root** of the zip |
| Copilot Cowork | Skill folders in OneDrive, or a zip | No zip needed with OneDrive |
| GitHub Copilot (VS Code, CLI, cloud agent) | Skill folders | No zip |
| Claude (web, desktop) | One zip per skill | The **skill folder** at the root of the zip |
| Claude Code | Skill folders | No zip |

## Zipping for Microsoft Copilot (`SKILL.md` at the root)

Zip the **contents** of the skill folder, not the folder itself.

- **Windows:** open `skills/<collection>/<skill-name>/`, select `SKILL.md` and `references`, right-click → **Send to → Compressed (zipped) folder**. Rename the zip to `<skill-name>.zip`.
- **Mac:** open the skill folder, select `SKILL.md` and `references`, right-click → **Compress 2 items**. Rename to `<skill-name>.zip`.
- **Command line:** `cd skills/<collection>/<skill-name> && zip -r ../../../<skill-name>.zip .`

Check: open the zip. You should see `SKILL.md` straight away, not a folder.

A skill without a `references/` folder can be uploaded as `SKILL.md` on its own in Copilot Studio and Copilot Chat. Agent Builder needs a zip.

## Zipping for Claude (folder at the root)

Zip the **skill folder itself**.

- **Windows / Mac:** go to `skills/<collection>/`, right-click the `<skill-name>` folder and compress it.
- **Command line:** `cd skills/<collection> && zip -r ../../<skill-name>.zip <skill-name>`

Check: open the zip. You should see one folder named after the skill, with `SKILL.md` inside it.

## Microsoft Copilot

### Copilot Studio agent (recommended for teams)
1. Create an agent and paste `copilot/instructions-template.md` into **Instructions**.
2. Add your firm's knowledge base under **Knowledge**.
3. On the **Build** tab, select **Skills → Add skill → Upload a skill**, and upload each skill's zip (Microsoft layout).
4. Test with the prompts in `docs/evals.md` and check the activity view to see which skill or pack fired.

### Agent Builder (Microsoft 365 Copilot)
Same as Copilot Studio, but an agent can have **at most 8 skills**. Use the layered packs: 3 base + 1 specialty + 1 industry + 1 geography = 6 (see `copilot/agents/README.md`). Agent Builder can't connect agents to each other, so an engagement-manager agent there is a single agent with up to two specialty packs (see `copilot/agents/engagement-manager.md`).

### Copilot Chat (personal)
Home → **Agents** → **More agents** → **Add → Upload skill**, then upload a skill's zip or its `SKILL.md`. Needs a Microsoft 365 Copilot licence.

### Copilot Cowork (personal, no zip)
Copy skill folders into OneDrive at `Documents/Cowork/skills/<skill-name>/` (lowercase `skills`) from a desktop browser or synced folder. Flatten the collection level: the skill folder sits directly under `skills/`. Start a new conversation to pick them up.

### For administrators
Organisation-wide deployment goes through a Microsoft 365 app package (manifest plus a `skills/` folder) uploaded in the Microsoft 365 admin center. A package can hold up to 20 skills, which is why each collection in this repo is capped at 20.

## GitHub Copilot

Copy skill folders (without the collection level) into `.github/skills/` in a repository, or `~/.copilot/skills/` for personal use.

## Claude

- **Web and desktop:** Customize → Skills → upload each skill's zip (Claude layout).
- **Claude Code:** copy skill folders into `~/.claude/skills/` or a project's `.claude/skills/`.

## Platform limits these skills are built to

| Limit | Value | Applies to |
|---|---|---|
| Skill instructions (SKILL.md) | Under 20,000 characters | Microsoft |
| SKILL.md length | Under 500 lines | Claude guidance |
| Companion files | Up to 20 per skill, 10 MB per skill | Copilot Cowork |
| Directory depth | Maximum 3 | Agent Builder |
| Skills per agent | 8 | Agent Builder |
| Files across all of an agent's skills | 350 | Agent Builder |
| Zip size | 50 MB | Agent Builder |
| Skills per agent | 100 | Copilot Studio |
| `name` | 1–64 lowercase letters, digits, hyphens; matches folder | All |
| `description` | Up to 1,024 characters | All |
| File types | `.md` only in this repo (on every platform's allow-list) | All |

GitHub checks every skill against these limits automatically whenever the repository changes, so you don't need to run anything before uploading.
