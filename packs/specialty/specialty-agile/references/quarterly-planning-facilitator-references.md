# Bundled reference files from the quarterly-planning-facilitator skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: planning-kit.md | Quarterly planning kit |
| Source file: example-quarterly-planning-facilitator.md | Worked example: planning readiness check |

---

# Source file: planning-kit.md

# Quarterly planning kit

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

## Readiness checklist
**Strategy & priorities**
- [ ] Vision / strategic themes for the quarter agreed by leadership
- [ ] Top 10 features/epics ranked, with business owners
- [ ] Business-context briefing prepared

**Backlogs**
- [ ] Features have benefit hypotheses and acceptance criteria
- [ ] Teams have pre-refined backlogs for the top priorities
- [ ] Known cross-team dependencies listed in advance

**Capacity & people**
- [ ] Team capacity per iteration (holidays, support load) calculated
- [ ] Key people confirmed: business owners, product leads, architects, risk partners, platform teams
- [ ] Facilitators assigned per breakout

**Logistics**
- [ ] Venue or virtual tooling (board templates per team, dependency board, ROAM board)
- [ ] Agenda, timings and break schedule circulated
- [ ] Pre-reads distributed a week ahead

## Two-day in-person agenda (adapt)
**Day 1**
| Time | Block |
|---|---|
| 09:00 | Business context (sponsor) |
| 09:45 | Product vision and top priorities |
| 10:45 | Architecture / platform / risk briefing |
| 11:30 | Planning context and logistics |
| 12:00 | Team breakouts #1 (with lunch) |
| 15:00 | Draft plan review (each team: objectives, risks, dependencies) |
| 16:30 | Management review & problem-solving (leaders only) |

**Day 2**
| Time | Block |
|---|---|
| 09:00 | Planning adjustments from management review |
| 09:30 | Team breakouts #2 |
| 12:00 | Final plan review and business value assignment |
| 13:30 | Risk ROAM |
| 14:15 | Confidence vote; re-plan if needed |
| 15:00 | Event retrospective |

Remote variant: spread over 3–4 days of ≤4 hours; keep the same sequence.

## Team breakout outputs
- Iteration-by-iteration plan with capacity and load
- Quarter objectives (committed / stretch)
- Risks and dependencies posted to shared boards

## ROAM definitions
- **Resolved** — no longer a concern
- **Owned** — someone has taken responsibility to handle it
- **Accepted** — nothing more can be done; consequences understood
- **Mitigated** — a plan reduces impact or likelihood

---

# Source file: example-quarterly-planning-facilitator.md

# Worked example: planning readiness check

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "We have quarterly planning for 9 teams in four weeks. Are we ready?"

## Output

**Overall: Amber.** The event can run, but two gaps would make it fail unless closed in the next two weeks.

| Area | RAG | Evidence | Gap that would make the event fail | Action | Owner | By |
|---|---|---|---|---|---|---|
| Business priorities | Red | 14 "top priorities" from 4 executives | Teams can't plan against 14 equal priorities | Exec session to rank to a top 5 with business value | Portfolio lead | Week 2 |
| Backlogs | Amber | 6 of 9 teams have refined features for the quarter | 3 teams arrive with nothing to plan | Refinement sessions with those POs | RTE | Week 3 |
| Capacity | Green | All teams submitted capacity, including leave | — | — | — | — |
| Key people | Red | Security architect unavailable both days | Most features need security sign-off | Book a 2-hour slot or a named delegate | Head of Architecture | Week 1 |
| Logistics | Green | Room and board booked | — | — | — | — |

**Watch at the event:** the data platform team is a provider for 6 of 9 teams. Expect it to be the bottleneck; record it as input to team design, not just as a coordination task.

## Why this works
- Leads with an honest overall status and names the gaps that would make the event fail, not every imperfection.
- Every action has an owner and a date before the event.
- Flags the structural dependency for the operating model rather than treating it as a planning problem.
