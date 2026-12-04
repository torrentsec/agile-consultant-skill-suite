# Metrics catalogue

> **Last reviewed:** 2026-12, partial (DORA delivery metrics checked). Check other dated figures and rules before quoting them to a client.

## Flow (team and team-of-teams)
| Metric | Definition | Watch-out |
|---|---|---|
| Lead time | Request/commit → delivered to customer | Define start and end points consistently |
| Cycle time | Work started → done | Use percentiles (e.g. 85th), not averages |
| Throughput | Items finished per period | Item size varies; trend only |
| Work in progress (WIP) | Items started, not finished | High WIP predicts long lead times |
| Flow efficiency | Active time ÷ total lead time | Usually low (often < 20%); great for exposing waiting |
| Flow distribution | Mix of features / defects / risk / debt | Shows whether capacity matches priorities |
| Predictability | Planned vs delivered objectives (business value) | Don't punish teams for learning |

## Quality & stability (DORA software delivery metrics)

DORA here is the DevOps Research and Assessment programme (now part of Google Cloud), not the EU Digital Operational Resilience Act. Say which one you mean in FS work, where both come up.

| Metric | Type | Definition |
|---|---|---|
| Change lead time | Throughput | Commit → running in production |
| Deployment frequency | Throughput | How often changes are deployed to production |
| Failed deployment recovery time | Throughput | Time to restore service after a deployment causes a failure |
| Change fail rate | Instability | % of deployments that need immediate remediation (rollback, hotfix) |
| Deployment rework rate | Instability | % of deployments that are unplanned, made to fix a user-facing problem (added to the DORA model in 2024) |
| Escaped defects / incidents | Quality (not DORA) | Defects found in production; P1/P2 incident counts |

Use DORA metrics to help a team improve against its own trend, not to rank teams or set targets; DORA's own guidance warns against both. Report them alongside the context DORA research links to performance: user-centricity, platform quality, documentation and a generative culture. AI coding tools raise throughput but DORA's 2024–25 research found they can increase instability unless testing and small batch sizes keep pace, so watch change fail rate and rework rate when AI adoption rises.

## Outcomes
- Customer: adoption, retention, task completion, NPS/CSAT, complaints, conduct outcomes
- Business: revenue per product, cost-to-serve, conversion, time-to-market for propositions
- Risk: control failures, audit findings, regulatory breaches, resilience impact-tolerance breaches

## People & health
- Team health check trends (see retrospective-facilitator)
- Engagement / eNPS, attrition in key roles, time to fill
- Psychological safety pulse

## Portfolio
- Investment by value stream / horizon vs strategy
- % of work stopped early on evidence (healthy if > 0)
- Time from idea approval to first value
- Benefits realised vs forecast

## Anti-patterns to replace
| Anti-pattern | Why harmful | Replace with |
|---|---|---|
| Velocity targets / comparisons | Points inflate; teams game it | Throughput and cycle-time trends per team |
| Utilisation % | Maximises queues and lead time | Flow efficiency, WIP limits |
| % of teams "doing agile" | Measures ritual, not results | Outcome and flow measures |
| Milestone RAG only | Hides outcome shortfall | Outcome KRs + flow |
| Lines of code / tickets closed | Rewards volume | Customer outcomes |
