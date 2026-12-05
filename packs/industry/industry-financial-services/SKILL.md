---
name: industry-financial-services
description: Financial services context: banking, insurance, asset management and payments economics, KPIs and benchmarks, plus a regulatory lens for stress-testing designs against UK and EU financial-services rules (SM&CR, Consumer Duty, operational resilience, DORA, outsourcing, model risk, EU AI Act). Use when the client is a bank, insurer, asset manager, payments firm or other financial institution. Industry layer: add to the base packs and a specialty pack.
---

# Industry pack: financial services

<!-- Generated automatically from skills/ on main. Edit the source skills, not this file. -->

This pack bundles 2 skills as playbooks.

## How to use this pack

1. Pick the playbook below whose "Use when" matches the request.
2. Open that playbook in `references/` and follow it.
3. Open other reference files only when the playbook points to them.
4. When a playbook names a skill that isn't in this pack, it says which pack holds it; if that pack isn't installed, continue with general practice and say so.

## Playbooks

| Playbook | Use when | File |
|---|---|---|
| regulated-industry-lens | Stress-tests agile operating models and delivery governance against regulatory and control expectations (UK/EU financial services in depth), and integrates risk and control into agile delivery. Use when designing or reviewing an agile model for a bank, insurer or other regulated client, or the user mentions accountability regimes, operational resilience, outsourcing, model risk, consumer outcomes or audit. Not legal advice. Not for sector economics or benchmarks (use industry-intelligence). | `references/playbook-regulated-industry-lens.md` |
| industry-intelligence | Sector primers: economics, KPIs, benchmarks, regulation and typical engagements in financial services, healthcare and life sciences, consumer and retail, energy and utilities, TMT, industrials, hospitality and travel, public sector and defence, real estate and infrastructure, and India. Use to get up to speed on an industry, sense-check sector benchmarks or form sector hypotheses. Not for checking a design against UK/EU financial regulation (use regulated-industry-lens). | `references/playbook-industry-intelligence.md` |

## Reference files

Open only the file (and, in a combined file, only the section) the playbook step needs.

| File | Contains | Use it for |
|---|---|---|
| `references/uk-eu-financial-services.md` | uk-eu-financial-services.md (from regulated-industry-lens) | UK / EU financial services — implications for agile operating models |
| `references/example-regulated-industry-lens.md` | example-regulated-industry-lens.md (from regulated-industry-lens) | Worked example: regulatory stress test of an agile design |
| `references/industry-heuristics.md` | industry-heuristics.md (from industry-intelligence) | Industry benchmarks or sector-specific knowledge |
| `references/industry-intelligence.md` | industry-intelligence.md (from industry-intelligence) | Industry intelligence, rapid orientation for 8 sectors |
| `references/financial-services.md` | financial-services.md (from industry-intelligence) | Financial services: banking, insurance, asset management, payments; NIM, ROE, CET1, combined ratio; Basel IV / 3.1, PSD3 and PSR, private credit |

## Layers

Agents are built in layers: the three base packs, then one specialty, one industry and one geography pack. An engagement-manager agent takes the lead pack in place of a specialty and orchestrates specialist agents. See `copilot/agents/README.md` in the repository.
