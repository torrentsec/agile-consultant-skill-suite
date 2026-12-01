# Metrics catalogue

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

## Quality & stability (DORA metrics)
| Metric | Definition |
|---|---|
| Deployment frequency | How often code is deployed to production |
| Change lead time | Commit → running in production |
| Change failure rate | % of deployments causing a failure needing remediation |
| Failed deployment recovery time | Time to restore after a failed deployment |
| Escaped defects / incidents | Defects found in production; P1/P2 incident counts |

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
