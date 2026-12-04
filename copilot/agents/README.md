# Agent recipes

Ready-made skill line-ups for common consulting roles. Each recipe has **8 skills or fewer**, because Agent Builder allows at most 8 skills per agent. Copilot Studio agents allow many more (100), so there you can combine recipes.

| Recipe | For | Skills |
|---|---|---|
| [Agile transformation consultant](agile-transformation-consultant.md) | Diagnostics, operating models and transformation leadership | 8 |
| [Agile coach](agile-coach.md) | Team and team-of-teams coaching | 8 |
| [Strategy consultant](strategy-consultant.md) | Problem solving, analysis and strategy | 8 |
| [Deals and transformation](deals-and-transformation.md) | Due diligence, integration, cost and delivery | 8 |
| [Case interview coach](case-interview-coach.md) | Consulting recruitment prep | 5 |
| [Engagement manager](engagement-manager.md) | Orchestrates the specialist agents above on multi-specialism engagements | 8 |

The engagement manager is different from the others: it frames the engagement, briefs connected specialist agents built from the other recipes, and combines their answers. Its instructions have a block per specialist that you uncomment for the ones in play.

Every recipe includes **knowledge-base-first**, so the agent looks in your firm's own material before using the generic content.

## Setting up an agent from a recipe

1. Create the agent and paste `copilot/instructions-template.md` into **Instructions**, with the brackets filled in.
2. Add your knowledge base under **Knowledge** (for example a SharePoint library of methods, templates and case studies).
3. Zip each skill in the recipe the Microsoft way (see [docs/install.md](../../docs/install.md)) and upload it under **Skills**.
4. Paste the recipe's **guardrails** block at the end of the instructions (specialist recipes) and run its failure-mode tests.
5. Try the recipe's test prompts. In the activity or reasoning view, check that the expected skill was used.
