# UK / EU financial services — implications for agile operating models

> **Last reviewed:** 2026-12. Check dated figures, rules and deadlines before quoting them to a client.

> Last reviewed: December 2026. Summary for consultants, not legal advice. Verify current requirements with the client's Compliance function and primary sources before relying on them.

| Regime | Who | What it expects (in brief) | Implications for agile design |
|---|---|---|---|
| **Senior Managers & Certification Regime (SM&CR)** — UK, FCA/PRA | UK banks, insurers, most FCA-regulated firms | Named senior managers with prescribed responsibilities and statements of responsibilities; duty of responsibility; certification of key staff; conduct rules | Map product/train/platform leads to SMF responsibilities; ensure decision rights in the TOM don't blur accountability; update responsibilities maps when the org changes. (UK authorities have been consulting on reforms to SM&CR — check current state.) |
| **Consumer Duty** — UK, FCA (in force from July 2023; closed products from July 2024) | Firms dealing with retail customers | Deliver good outcomes across products & services, price & value, consumer understanding and consumer support; evidence outcomes with MI; annual board report | Product teams should own customer-outcome measures; build outcome testing and MI into the definition of done; embed vulnerable-customer considerations in discovery |
| **Operational resilience** — UK, PRA SS1/21 & FCA PS21/3 (full compliance expected by March 2025) | Banks, insurers, larger FCA firms | Identify important business services, set impact tolerances, map and scenario-test, remediate vulnerabilities, self-assessment | Align value streams/teams to important business services where possible; make resilience mapping and testing part of the backlog; teams must understand the impact tolerances of services they change |
| **DORA (Digital Operational Resilience Act)** — EU, applies from 17 January 2025 | EU financial entities and critical ICT third-party providers | ICT risk management framework, incident reporting, resilience testing (incl. TLPT for some), ICT third-party risk and register of information | ICT change and incident processes must remain DORA-compliant within agile delivery; automate change evidence; include third-party/register obligations in platform team responsibilities |
| **Outsourcing & third-party risk** — UK, PRA SS2/21; UK critical third parties regime; EBA outsourcing guidelines in the EU | Banks, insurers | Due diligence, contractual rights, exit plans, concentration risk | Using external squads or cloud platforms needs outsourcing assessment; consultant-staffed teams may trigger it |
| **Model risk management** — UK, PRA SS1/23 (effective May 2024) | Banks with internal model approval (principles relevant more widely) | Model inventory, tiering, validation, governance — scope includes AI/ML models | Teams building or changing models (incl. AI) need model-risk steps in the workflow; don't let iteration bypass independent validation |
| **EU AI Act** — EU, phased application from February 2025; high-risk duties from 2 December 2027 (stand-alone) and 2 August 2028 (embedded in products) after the 2026 Digital Omnibus | Providers/deployers of AI systems in the EU | Risk-based obligations; creditworthiness assessment and life/health insurance pricing classed as high-risk, with a fundamental-rights impact assessment for deployers | Product teams using AI need classification and governance steps in discovery; use the extra time to build controls into the pipeline, not to defer the work |
| **Data protection** — UK GDPR / EU GDPR | All | Lawful basis, DPIAs, privacy by design | DPIA triggers in discovery; privacy acceptance criteria |
| **Three lines of defence** (industry model) | Most FS firms | 1st line owns risk, 2nd line oversees/challenges, 3rd line (Internal Audit) assures | Embed 1st-line risk roles in teams-of-teams; give 2nd line a cadence-based engagement model; involve Internal Audit early in new governance |

## Common Risk & Compliance concerns and design responses
| Concern | Design response |
|---|---|
| "Who is accountable now?" | Decision-rights matrix mapped to SMF responsibilities; one owner per risk |
| "Change is less controlled" | Automated controls in CI/CD (peer review, segregation of duties, test evidence, change records) — often stronger than manual boards |
| "We lose the audit trail" | Tooling generates evidence automatically; cadence reviews minuted |
| "Teams don't understand regulatory obligations" | Obligations translated into acceptance criteria / definition of done; risk partners embedded |
| "Too much change at once for resilience" | Smaller, more frequent releases reduce change risk; tie to impact tolerances |
