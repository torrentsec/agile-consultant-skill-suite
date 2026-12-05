---
name: lead-engagement-manager
description: Runs a consulting engagement across several specialisms: frames the client question, splits it into workstreams, routes each to the right specialist agent or pack, writes handoff briefs, then integrates, reconciles and quality-checks the outputs into one answer, keeping an engagement log. Use for running, planning or pulling together an engagement that spans two or more specialisms. Lead layer: for an engagement-manager agent; add to the three base packs instead of a specialty pack.
---

# Lead pack: engagement manager

<!-- Generated automatically from skills/ on main. Edit the source skills, not this file. -->

This pack bundles 1 skill as playbooks.

## How to use this pack

1. Pick the playbook below whose "Use when" matches the request.
2. Open that playbook in `references/` and follow it.
3. Open other reference files only when the playbook points to them.
4. When a playbook names a skill that isn't in this pack, it says which pack holds it; if that pack isn't installed, continue with general practice and say so.

## Playbooks

| Playbook | Use when | File |
|---|---|---|
| engagement-manager | Runs an engagement across specialisms: frames the client question, splits it into workstreams, routes each to a specialist agent or pack with a handoff brief, then reconciles and quality-checks the outputs into one answer. Use for "run this engagement", "plan the workstreams", "pull the outputs together" or any request spanning two or more specialisms. Not for single-specialism tasks (use that skill), steerco reports (steering-report-writer) or the client's own PMO (transformation-delivery). | `references/playbook-engagement-manager.md` |

## Reference files

Open only the file (and, in a combined file, only the section) the playbook step needs.

| File | Contains | Use it for |
|---|---|---|
| `references/specialist-roster.md` | specialist-roster.md (from engagement-manager) | Deciding who owns a workstream; what each specialist needs; common sequences by engagement type |
| `references/handoff-brief.md` | handoff-brief.md (from engagement-manager) | Writing a brief to a specialist; checking what comes back |
| `references/integration-and-qa.md` | integration-and-qa.md (from engagement-manager) | Combining outputs, resolving conflicts, final QA before release |
| `references/engagement-log.md` | engagement-log.md (from engagement-manager) | Opening or updating the engagement log (charter, workstreams, assumptions, decisions, RAID) |
| `references/example-engagement-manager.md` | example-engagement-manager.md (from engagement-manager) | A worked example of good output |

## Layers

Agents are built in layers: the three base packs, then one specialty, one industry and one geography pack. An engagement-manager agent takes the lead pack in place of a specialty and orchestrates specialist agents. See `copilot/agents/README.md` in the repository.
