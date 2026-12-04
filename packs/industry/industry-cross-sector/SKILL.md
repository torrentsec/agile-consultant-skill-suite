---
name: industry-cross-sector
description: Sector primers for industries without their own pack yet: healthcare and life sciences, consumer and retail, energy and utilities, TMT, industrials, hospitality and travel, public sector and defence, real estate and infrastructure, plus Indian business houses and India sector primers. Use when the client is in one of these sectors or you need cross-sector benchmarks. Industry layer: add to the base packs and a specialty pack.
---

# Industry pack: cross-sector primers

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
| industry-intelligence | Sector primers: economics, KPIs, benchmarks, regulation and typical engagements in financial services, healthcare and life sciences, consumer and retail, energy and utilities, TMT, industrials, hospitality and travel, public sector and defence, real estate and infrastructure, and India. Use to get up to speed on an industry, sense-check sector benchmarks or form sector hypotheses. Not for checking a design against UK/EU financial regulation (use regulated-industry-lens). | `references/playbook-industry-intelligence.md` |

## Reference files

Open only the file (and, in a combined file, only the section) the playbook step needs.

| File | Contains | Use it for |
|---|---|---|
| `references/industry-heuristics.md` | industry-heuristics.md (from industry-intelligence) | Industry benchmarks or sector-specific knowledge |
| `references/industry-intelligence.md` | industry-intelligence.md (from industry-intelligence) | Industry intelligence, rapid orientation for 8 sectors |
| `references/healthcare-life-sciences.md` | healthcare-life-sciences.md (from industry-intelligence) | Healthcare and life sciences: hospital P&L, pharma pipelines, FDA pathways, CMS reimbursement, IRA drug negotiation, payers and PBMs, medtech |
| `references/consumer-retail-cpg.md` | consumer-retail-cpg.md (from industry-intelligence) | Consumer, Retail & CPG — Retail margins by format, GMROI, CPG P&L (trade spend 20-30%), private label dynamics, DTC disruption, category management, Amazon/e-commerce impact |
| `references/energy-resources-utilities.md` | energy-resources-utilities.md (from industry-intelligence) | Energy and utilities: upstream to downstream economics, LCOE, power and grids, data-centre load growth, US credits after the 2025 OBBBA, regulation |
| `references/technology-media-telecommunications.md` | technology-media-telecommunications.md (from industry-intelligence) | Technology, Media & Telecommunications — SaaS unit economics (ARR, NRR, CAC/LTV, Rule of 40), platform economics, network effects, 5G, streaming, semiconductor supply chain, antitrust/DMA, export controls |
| `references/industrial-manufacturing.md` | industrial-manufacturing.md (from industry-intelligence) | Industrial, Manufacturing & Supply Chain — OEE, OTIF, Lean/TPS, Six Sigma, Kraljic matrix, S&OP/SIOP, should-cost, Industry 4.0, automotive OEM/supplier economics, 3PL logistics, working capital benchmarks |
| `references/hospitality-travel-leisure.md` | hospitality-travel-leisure.md (from industry-intelligence) | Hospitality, Travel & Leisure — Hotel RevPAR/ADR/GOPPAR, management/franchise economics, airline CASK/RASK/load factor, cruise GGR, gaming hold rates, OTA commission economics, post-COVID structural shifts |
| `references/public-sector-government-defense.md` | public-sector-government-defense.md (from industry-intelligence) | Public sector and defence (mainly US): FAR/DFARS, contract vehicles, DoD acquisition, international development after the 2025 aid cuts, logic models |
| `references/real-estate-infrastructure.md` | real-estate-infrastructure.md (from industry-intelligence) | Real Estate & Infrastructure — Cap rates, NOI, DSCR, REPE fund mechanics, REIT (FFO/AFFO/NAV), PPP/PFI structures, proptech, data centers, infrastructure asset classes and return profiles, consulting engagement models |
| `references/india-corporate-houses.md` | india-corporate-houses.md (from industry-intelligence) | Indian business houses (Tata, Reliance, Adani, Aditya Birla, Mahindra, Bajaj, Vedanta, JSW, Piramal, RPG, Bharti) — structure, economics, strategic thrust, governance watch-outs, leadership programmes |
| `references/india-sector-primers.md` | india-sector-primers.md (from industry-intelligence) | India sector primers (28: auto, aviation, cement, defence manufacturing, e-commerce, ed-tech, electric vehicles (four-wheelers), financial services, banking, FMCG, food & beverage processing, food delivery, healthcare, hospitality, insurance, IT/ITES, logistics, media & entertainment, metals & mining, oil & gas, payments, pharmaceuticals, power, quick commerce, retail, semiconductors & electronics, steel, telecom) — a 28-row overview map with a five-forces column, then per sector: value chain, KPIs with formulas, regulators and the case tension — plus, on 20 of the 28, dated size & growth, five forces, cost vs revenue drivers and key terms; and a "sizing traps across sectors" section |

## Layers

Agents are built in layers: the three base packs, then one specialty, one industry and one geography pack. An engagement-manager agent takes the lead pack in place of a specialty and orchestrates specialist agents. See `copilot/agents/README.md` in the repository.
