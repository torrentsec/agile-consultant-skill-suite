# Provenance map

Where every file from the original project and the first agile suite lives now. Nothing was deleted: files were moved into the skill that uses them.

`scripts/check_provenance.py` checks that every path in the right-hand column exists; CI runs it on every change.

Archive branches keep the earlier layouts exactly as they were:

- `original-upstream`: the original project as forked (single skill, 138 reference files)
- `agile-suite-v1`: the first version of the agile suite, before the Copilot redraft

Deliberate content changes (everything else is word for word apart from link paths):

- `genai-enterprise-strategy.md`: 2025–26 benchmark update (original issue #5)
- `consulting-operating-model.md` and two reference files: the rule telling the agent to hide where practice material came from was replaced with an honesty rule
- Every reference file: a `> Last reviewed:` line added under the title (`2026-12` for the files checked in the December 2026 currency review, `not yet` for the rest)
- `climate-netzero-implementation.md`: sections 7–10 and the summary moved word for word into `climate-decarbonisation-roadmaps.md` in the same skill, so the agent loads only the half it needs; the original path keeps sections 1–6

## From the original project

| Original | Now |
|---|---|
| `skill/SKILL.md (original instructions, full text)` | `skills/consulting/problem-solving-and-structuring/references/consulting-operating-model.md` |
| `skill/references/ai-ml-analytics.md` | `skills/consulting/ai-and-digital-strategy/references/ai-ml-analytics.md` |
| `skill/references/ai-orchestration.md` | `skills/consulting/ai-and-digital-strategy/references/ai-orchestration.md` |
| `skill/references/behavioral-change-design.md` | `skills/core/client-and-stakeholder-management/references/behavioral-change-design.md` |
| `skill/references/behavioral-fit-interview.md` | `skills/consulting/case-interview-prep/references/behavioral-fit-interview.md` |
| `skill/references/benefits-realization-tracking.md` | `skills/consulting/transformation-delivery/references/benefits-realization-tracking.md` |
| `skill/references/board-communication-and-decision-support.md` | `skills/core/executive-communication/references/board-communication-and-decision-support.md` |
| `skill/references/board-governance-future.md` | `skills/consulting/strategy-and-corporate-agenda/references/board-governance-future.md` |
| `skill/references/business-development.md` | `skills/core/proposals-and-commercials/references/business-development.md` |
| `skill/references/capability-assessment-talent.md` | `skills/consulting/cost-operations-and-org-design/references/capability-assessment-talent.md` |
| `skill/references/case-bank-interview-classics.md` | `skills/consulting/case-interview-prep/references/case-bank-interview-classics.md` |
| `skill/references/case-bank-unconventional.md` | `skills/consulting/case-interview-prep/references/case-bank-unconventional.md` |
| `skill/references/case-bank-worked.md` | `skills/consulting/case-interview-prep/references/case-bank-worked.md` |
| `skill/references/case-cracking-drills.md` | `skills/consulting/case-interview-prep/references/case-cracking-drills.md` |
| `skill/references/case-facilitation-and-scoring.md` | `skills/consulting/case-interview-prep/references/case-facilitation-and-scoring.md` |
| `skill/references/case-interview.md` | `skills/consulting/case-interview-prep/references/case-interview.md` |
| `skill/references/case-pattern-library.md` | `skills/consulting/case-interview-prep/references/case-pattern-library.md` |
| `skill/references/case-practice-index.md` | `skills/consulting/case-interview-prep/references/case-practice-index.md` |
| `skill/references/case-type-cheat-sheets.md` | `skills/consulting/case-interview-prep/references/case-type-cheat-sheets.md` |
| `skill/references/case-types.md` | `skills/consulting/case-interview-prep/references/case-types.md` |
| `skill/references/ceo-board-agenda.md` | `skills/consulting/strategy-and-corporate-agenda/references/ceo-board-agenda.md` |
| `skill/references/change-management.md` | `skills/core/client-and-stakeholder-management/references/change-management.md` |
| `skill/references/client-management.md` | `skills/core/client-and-stakeholder-management/references/client-management.md` |
| `skill/references/client-political-mapping.md` | `skills/core/client-and-stakeholder-management/references/client-political-mapping.md` |
| `skill/references/climate-netzero-implementation.md` | `skills/consulting/strategy-and-corporate-agenda/references/climate-netzero-implementation.md` |
| `skill/references/commercial-contracting.md` | `skills/core/proposals-and-commercials/references/commercial-contracting.md` |
| `skill/references/commercial-dd-market-sizing-shortcuts.md` | `skills/consulting/quantitative-analysis/references/commercial-dd-market-sizing-shortcuts.md` |
| `skill/references/communication-under-pressure.md` | `skills/core/executive-communication/references/communication-under-pressure.md` |
| `skill/references/competitive-intelligence.md` | `skills/consulting/strategy-and-corporate-agenda/references/competitive-intelligence.md` |
| `skill/references/consulting-career.md` | `skills/consulting/consulting-career-and-craft/references/consulting-career.md` |
| `skill/references/consulting-negotiation-fee-anchoring.md` | `skills/core/proposals-and-commercials/references/consulting-negotiation-fee-anchoring.md` |
| `skill/references/consumer-retail-cpg.md` | `skills/consulting/industry-intelligence/references/consumer-retail-cpg.md` |
| `skill/references/context-adaptation.md` | `skills/consulting/strategy-and-corporate-agenda/references/context-adaptation.md` |
| `skill/references/corporate-restructuring-financial-distress.md` | `skills/consulting/deals-and-due-diligence/references/corporate-restructuring-financial-distress.md` |
| `skill/references/corporate-strategy.md` | `skills/consulting/strategy-and-corporate-agenda/references/corporate-strategy.md` |
| `skill/references/cost-restructuring-anatomy.md` | `skills/consulting/cost-operations-and-org-design/references/cost-restructuring-anatomy.md` |
| `skill/references/cross-border-ma-execution.md` | `skills/consulting/deals-and-due-diligence/references/cross-border-ma-execution.md` |
| `skill/references/cross-industry-pattern-recognition.md` | `skills/consulting/problem-solving-and-structuring/references/cross-industry-pattern-recognition.md` |
| `skill/references/data-room-speed-reading.md` | `skills/consulting/deals-and-due-diligence/references/data-room-speed-reading.md` |
| `skill/references/data-visualization.md` | `skills/core/executive-communication/references/data-visualization.md` |
| `skill/references/decision-making-under-uncertainty.md` | `skills/consulting/problem-solving-and-structuring/references/decision-making-under-uncertainty.md` |
| `skill/references/decision-rights-architecture.md` | `skills/consulting/cost-operations-and-org-design/references/decision-rights-architecture.md` |
| `skill/references/deliverables.md` | `skills/core/executive-communication/references/deliverables.md` |
| `skill/references/due-diligence-deep-dive.md` | `skills/consulting/deals-and-due-diligence/references/due-diligence-deep-dive.md` |
| `skill/references/ecosystem-alliance-strategy.md` | `skills/consulting/strategy-and-corporate-agenda/references/ecosystem-alliance-strategy.md` |
| `skill/references/email-written-communication.md` | `skills/core/executive-communication/references/email-written-communication.md` |
| `skill/references/emerging-demand-archetypes.md` | `skills/consulting/strategy-and-corporate-agenda/references/emerging-demand-archetypes.md` |
| `skill/references/emerging-markets.md` | `skills/consulting/strategy-and-corporate-agenda/references/emerging-markets.md` |
| `skill/references/energy-resources-utilities.md` | `skills/consulting/industry-intelligence/references/energy-resources-utilities.md` |
| `skill/references/engagement-management.md` | `skills/core/proposals-and-commercials/references/engagement-management.md` |
| `skill/references/erm-quantitative-risk.md` | `skills/consulting/quantitative-analysis/references/erm-quantitative-risk.md` |
| `skill/references/esg-sustainability.md` | `skills/consulting/strategy-and-corporate-agenda/references/esg-sustainability.md` |
| `skill/references/executive-presence-senior-room.md` | `skills/core/executive-communication/references/executive-presence-senior-room.md` |
| `skill/references/executive-presence.md` | `skills/core/executive-communication/references/executive-presence.md` |
| `skill/references/expert-networks-primary-research.md` | `skills/core/client-and-stakeholder-management/references/expert-networks-primary-research.md` |
| `skill/references/financial-services.md` | `skills/consulting/industry-intelligence/references/financial-services.md` |
| `skill/references/first-principles-thinking.md` | `skills/consulting/problem-solving-and-structuring/references/first-principles-thinking.md` |
| `skill/references/fit-pei-drill-bank.md` | `skills/consulting/case-interview-prep/references/fit-pei-drill-bank.md` |
| `skill/references/frameworks.md` | `skills/consulting/problem-solving-and-structuring/references/frameworks.md` |
| `skill/references/functional-deep-dives.md` | `skills/consulting/cost-operations-and-org-design/references/functional-deep-dives.md` |
| `skill/references/genai-enterprise-strategy.md` | `skills/consulting/ai-and-digital-strategy/references/genai-enterprise-strategy.md` |
| `skill/references/guesstimate-drill-bank.md` | `skills/consulting/case-interview-prep/references/guesstimate-drill-bank.md` |
| `skill/references/guesstimates-and-frameworks-quantified.md` | `skills/consulting/case-interview-prep/references/guesstimates-and-frameworks-quantified.md` |
| `skill/references/guesstimation.md` | `skills/consulting/quantitative-analysis/references/guesstimation.md` |
| `skill/references/healthcare-life-sciences.md` | `skills/consulting/industry-intelligence/references/healthcare-life-sciences.md` |
| `skill/references/hospitality-travel-leisure.md` | `skills/consulting/industry-intelligence/references/hospitality-travel-leisure.md` |
| `skill/references/hypothesis-invalidation-discipline.md` | `skills/consulting/problem-solving-and-structuring/references/hypothesis-invalidation-discipline.md` |
| `skill/references/implementation-pmo.md` | `skills/consulting/transformation-delivery/references/implementation-pmo.md` |
| `skill/references/implementation-practitioner.md` | `skills/consulting/transformation-delivery/references/implementation-practitioner.md` |
| `skill/references/india-corporate-houses.md` | `skills/consulting/industry-intelligence/references/india-corporate-houses.md` |
| `skill/references/india-guesstimates-and-cases.md` | `skills/consulting/case-interview-prep/references/india-guesstimates-and-cases.md` |
| `skill/references/india-pm-cases.md` | `skills/consulting/case-interview-prep/references/india-pm-cases.md` |
| `skill/references/india-sector-primers.md` | `skills/consulting/industry-intelligence/references/india-sector-primers.md` |
| `skill/references/industrial-manufacturing.md` | `skills/consulting/industry-intelligence/references/industrial-manufacturing.md` |
| `skill/references/industry-heuristics.md` | `skills/consulting/industry-intelligence/references/industry-heuristics.md` |
| `skill/references/industry-intelligence.md` | `skills/consulting/industry-intelligence/references/industry-intelligence.md` |
| `skill/references/insight-to-action-translation.md` | `skills/consulting/problem-solving-and-structuring/references/insight-to-action-translation.md` |
| `skill/references/issue-hypothesis-trees.md` | `skills/consulting/problem-solving-and-structuring/references/issue-hypothesis-trees.md` |
| `skill/references/knowledge-management-pkm.md` | `skills/consulting/consulting-career-and-craft/references/knowledge-management-pkm.md` |
| `skill/references/learning-flywheel.md` | `skills/consulting/consulting-career-and-craft/references/learning-flywheel.md` |
| `skill/references/logic-and-synthesis.md` | `skills/consulting/problem-solving-and-structuring/references/logic-and-synthesis.md` |
| `skill/references/managing-analysts.md` | `skills/consulting/consulting-career-and-craft/references/managing-analysts.md` |
| `skill/references/managing-up.md` | `skills/core/client-and-stakeholder-management/references/managing-up.md` |
| `skill/references/mckinsey-style-problem-solving.md` | `skills/consulting/problem-solving-and-structuring/references/mckinsey-style-problem-solving.md` |
| `skill/references/mental-models.md` | `skills/consulting/problem-solving-and-structuring/references/mental-models.md` |
| `skill/references/mergers-acquisitions-fundamentals.md` | `skills/consulting/deals-and-due-diligence/references/mergers-acquisitions-fundamentals.md` |
| `skill/references/micro-skills-executive-presence.md` | `skills/core/executive-communication/references/micro-skills-executive-presence.md` |
| `skill/references/negotiation-practitioner.md` | `skills/core/proposals-and-commercials/references/negotiation-practitioner.md` |
| `skill/references/negotiations.md` | `skills/core/proposals-and-commercials/references/negotiations.md` |
| `skill/references/operating-model-translation.md` | `skills/consulting/cost-operations-and-org-design/references/operating-model-translation.md` |
| `skill/references/org-design-workforce.md` | `skills/consulting/cost-operations-and-org-design/references/org-design-workforce.md` |
| `skill/references/output-craft.md` | `skills/core/executive-communication/references/output-craft.md` |
| `skill/references/pe-context.md` | `skills/consulting/deals-and-due-diligence/references/pe-context.md` |
| `skill/references/post-merger-integration.md` | `skills/consulting/deals-and-due-diligence/references/post-merger-integration.md` |
| `skill/references/practice-cases-quantified.md` | `skills/consulting/case-interview-prep/references/practice-cases-quantified.md` |
| `skill/references/pricing-architecture-consulting.md` | `skills/consulting/pricing-growth-and-product/references/pricing-architecture-consulting.md` |
| `skill/references/pricing-revenue-management.md` | `skills/consulting/pricing-growth-and-product/references/pricing-revenue-management.md` |
| `skill/references/pricing-strategy.md` | `skills/consulting/pricing-growth-and-product/references/pricing-strategy.md` |
| `skill/references/problem-playbooks.md` | `skills/consulting/cost-operations-and-org-design/references/problem-playbooks.md` |
| `skill/references/problem-solving.md` | `skills/consulting/problem-solving-and-structuring/references/problem-solving.md` |
| `skill/references/process-mining-operational-intelligence.md` | `skills/consulting/quantitative-analysis/references/process-mining-operational-intelligence.md` |
| `skill/references/product-management-toolkit.md` | `skills/consulting/pricing-growth-and-product/references/product-management-toolkit.md` |
| `skill/references/product-rca-casebank.md` | `skills/consulting/pricing-growth-and-product/references/product-rca-casebank.md` |
| `skill/references/product-sense-casebank.md` | `skills/consulting/pricing-growth-and-product/references/product-sense-casebank.md` |
| `skill/references/product-thinking-digital.md` | `skills/consulting/ai-and-digital-strategy/references/product-thinking-digital.md` |
| `skill/references/proposal-writing.md` | `skills/core/proposals-and-commercials/references/proposal-writing.md` |
| `skill/references/public-sector-government-defense.md` | `skills/consulting/industry-intelligence/references/public-sector-government-defense.md` |
| `skill/references/pyramid-principle-and-scqa.md` | `skills/core/executive-communication/references/pyramid-principle-and-scqa.md` |
| `skill/references/pyramid-to-diamond.md` | `skills/consulting/consulting-career-and-craft/references/pyramid-to-diamond.md` |
| `skill/references/qualitative-analysis.md` | `skills/consulting/quantitative-analysis/references/qualitative-analysis.md` |
| `skill/references/quantitative-analysis.md` | `skills/consulting/quantitative-analysis/references/quantitative-analysis.md` |
| `skill/references/quantitative-toolkit.md` | `skills/consulting/quantitative-analysis/references/quantitative-toolkit.md` |
| `skill/references/real-estate-infrastructure.md` | `skills/consulting/industry-intelligence/references/real-estate-infrastructure.md` |
| `skill/references/regulatory-intelligence-horizon-scanning.md` | `skills/consulting/strategy-and-corporate-agenda/references/regulatory-intelligence-horizon-scanning.md` |
| `skill/references/research-and-interviewing.md` | `skills/core/client-and-stakeholder-management/references/research-and-interviewing.md` |
| `skill/references/sales-force-effectiveness.md` | `skills/consulting/pricing-growth-and-product/references/sales-force-effectiveness.md` |
| `skill/references/scenario-planning.md` | `skills/consulting/strategy-and-corporate-agenda/references/scenario-planning.md` |
| `skill/references/scope-creep-advanced-governance.md` | `skills/core/proposals-and-commercials/references/scope-creep-advanced-governance.md` |
| `skill/references/situation-room-facilitation.md` | `skills/core/workshop-designer/references/situation-room-facilitation.md` |
| `skill/references/spa-deal-terms-benchmarking.md` | `skills/consulting/deals-and-due-diligence/references/spa-deal-terms-benchmarking.md` |
| `skill/references/sql-for-pm-analysts.md` | `skills/consulting/quantitative-analysis/references/sql-for-pm-analysts.md` |
| `skill/references/stakeholder-interviewing.md` | `skills/core/client-and-stakeholder-management/references/stakeholder-interviewing.md` |
| `skill/references/stakeholder-mapping.md` | `skills/core/client-and-stakeholder-management/references/stakeholder-mapping.md` |
| `skill/references/stats-and-capital-budgeting-primer.md` | `skills/consulting/quantitative-analysis/references/stats-and-capital-budgeting-primer.md` |
| `skill/references/storylining.md` | `skills/core/executive-communication/references/storylining.md` |
| `skill/references/strategy-operating-system.md` | `skills/consulting/problem-solving-and-structuring/references/strategy-operating-system.md` |
| `skill/references/structured-case-approach.md` | `skills/consulting/case-interview-prep/references/structured-case-approach.md` |
| `skill/references/structured-verbal-communication.md` | `skills/core/executive-communication/references/structured-verbal-communication.md` |
| `skill/references/synergy-modeling-validation.md` | `skills/consulting/deals-and-due-diligence/references/synergy-modeling-validation.md` |
| `skill/references/tactical-empathy-trust.md` | `skills/core/client-and-stakeholder-management/references/tactical-empathy-trust.md` |
| `skill/references/technology-media-telecommunications.md` | `skills/consulting/industry-intelligence/references/technology-media-telecommunications.md` |
| `skill/references/technology-vendor-selection.md` | `skills/consulting/ai-and-digital-strategy/references/technology-vendor-selection.md` |
| `skill/references/tools-and-analysis.md` | `skills/consulting/quantitative-analysis/references/tools-and-analysis.md` |
| `skill/references/transformation-program-architecture.md` | `skills/consulting/transformation-delivery/references/transformation-program-architecture.md` |
| `skill/references/universal-business-analysis.md` | `skills/consulting/problem-solving-and-structuring/references/universal-business-analysis.md` |
| `skill/references/value-creation-measurement.md` | `skills/core/proposals-and-commercials/references/value-creation-measurement.md` |
| `skill/references/wellness-resilience.md` | `skills/consulting/consulting-career-and-craft/references/wellness-resilience.md` |
| `skill/references/workshop-facilitation.md` | `skills/core/workshop-designer/references/workshop-facilitation.md` |
| `skill/references/zero-based-org-design.md` | `skills/consulting/cost-operations-and-org-design/references/zero-based-org-design.md` |
| `skill/case-studies/gov-harshad-mehta-market-manipulation.md` | `skills/consulting/corporate-case-library/references/gov-harshad-mehta-market-manipulation.md` |
| `skill/case-studies/gov-ilfs-shadow-bank-collapse.md` | `skills/consulting/corporate-case-library/references/gov-ilfs-shadow-bank-collapse.md` |
| `skill/case-studies/gov-insider-trading-and-front-running-india.md` | `skills/consulting/corporate-case-library/references/gov-insider-trading-and-front-running-india.md` |
| `skill/case-studies/gov-kingfisher-willful-default.md` | `skills/consulting/corporate-case-library/references/gov-kingfisher-willful-default.md` |
| `skill/case-studies/gov-satyam-accounting-fraud.md` | `skills/consulting/corporate-case-library/references/gov-satyam-accounting-fraud.md` |
| `skill/case-studies/ma-apollo-athene-merger.md` | `skills/consulting/corporate-case-library/references/ma-apollo-athene-merger.md` |
| `skill/case-studies/ma-bofa-merrill-lynch.md` | `skills/consulting/corporate-case-library/references/ma-bofa-merrill-lynch.md` |
| `skill/case-studies/ma-broadcom-qualcomm-national-security-block.md` | `skills/consulting/corporate-case-library/references/ma-broadcom-qualcomm-national-security-block.md` |
| `skill/case-studies/ma-inbev-anheuser-busch-hostile-takeover.md` | `skills/consulting/corporate-case-library/references/ma-inbev-anheuser-busch-hostile-takeover.md` |
| `skill/case-studies/ma-kraft-heinz-merger.md` | `skills/consulting/corporate-case-library/references/ma-kraft-heinz-merger.md` |
| `skill/case-studies/ma-mars-kellanova.md` | `skills/consulting/corporate-case-library/references/ma-mars-kellanova.md` |
| `skill/case-studies/ma-microsoft-activision-blizzard.md` | `skills/consulting/corporate-case-library/references/ma-microsoft-activision-blizzard.md` |
| `skill/case-studies/ma-salesforce-slack.md` | `skills/consulting/corporate-case-library/references/ma-salesforce-slack.md` |
| `skill/case-studies/ma-takeda-shire.md` | `skills/consulting/corporate-case-library/references/ma-takeda-shire.md` |
| `skill/case-studies/ma-valeant-allergan-hostile-takeover.md` | `skills/consulting/corporate-case-library/references/ma-valeant-allergan-hostile-takeover.md` |
| `skill/case-studies/ma-vodafone-mannesmann-hostile-takeover.md` | `skills/consulting/corporate-case-library/references/ma-vodafone-mannesmann-hostile-takeover.md` |

## From the first agile suite

| Original | Now |
|---|---|
| `skills/pyramid-executive-writing/SKILL.md (first agile suite)` | `skills/core/executive-communication/references/pyramid-writing-quick-guide.md` |
| `skills/stakeholder-engagement-planner/SKILL.md (first agile suite)` | `skills/core/client-and-stakeholder-management/references/agile-transformation-stakeholders.md` |
| `skills/agile-proposal-builder/SKILL.md (first agile suite)` | `skills/core/proposals-and-commercials/references/agile-transformation-proposals.md` |
| `skills/agile-proposal-builder/references/proposal-structure.md (first agile suite)` | `skills/core/proposals-and-commercials/references/proposal-structure-and-phasing.md` |

## Other original files

| Original | Now |
|---|---|
| `FRAMEWORKS.md` | `docs/frameworks.md` |
| `CASE-STUDIES.md` | `docs/case-studies.md` |
| `case-studies/ (PDF, Excel, HTML demos)` | `examples/case-studies/` |

Replaced (rewritten for Copilot): `README.md`, `INSTALL.md` (now `docs/install.md`), `EVALS.md` (now `docs/evals.md`), `CONTRIBUTING.md`, `AGENTS.md`, `llms.txt`, `CITATION.cff`. Removed Claude-only packaging: `.claude-plugin/`, `CLAUDE.md`, `GEMINI.md`, `Modelfile`. All are still in the `original-upstream` branch.
