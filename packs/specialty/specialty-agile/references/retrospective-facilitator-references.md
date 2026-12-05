# Bundled reference files from the retrospective-facilitator skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: formats.md | Retrospective formats and health check |
| Source file: example-retrospective-facilitator.md | Worked example: retro write-up after a missed sprint goal |

---

# Source file: formats.md

# Retrospective formats and health check

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

| Situation | Format | How it works |
|---|---|---|
| Default / new team | Start, Stop, Continue | Three columns; quick and familiar |
| Low morale | Mad, Sad, Glad | Emotions first; facilitate gently |
| Need forward focus | Sailboat / Speedboat | Wind (helps), anchors (slows), rocks (risks), island (goal) |
| Long period / release | Timeline | Plot events and energy level over time, then discuss peaks and troughs |
| Recurring problem | 5 Whys / fishbone | Deep dive on one issue |
| Learning focus | 4Ls | Liked, Learned, Lacked, Longed for |
| Experimentation | Hypothesis review | Revisit last experiments: hypothesis, result, keep/kill |
| Team of teams | Inspect & adapt problem-solving | Agree one systemic problem, root-cause it, vote on improvement backlog items |
| Stale retros | Futurespective | "It's 6 months on and we're the best team in the org — what did we do?" |
| Low trust | Anonymous survey + themes | Collect input anonymously first, discuss themes not authors |
| Short on time | One-word + one action | 15 minutes total |

## Team health check (traffic-light per dimension, plus trend arrow)

1. Delivering value — we ship things customers/users care about
2. Easy to release — releasing is simple, safe and frequent
3. Clear mission — we know why we're here and what good looks like
4. Health of codebase / tools — we're proud of our technical quality
5. Learning — we're learning and improving all the time
6. Speed — we get things done quickly without waiting
7. Support — we get help when we ask for it
8. Autonomy — we decide how we work
9. Fun / safety — we enjoy working together and can speak up
10. Pawns or players — we influence what we work on

Interpretation: discuss trends, not absolute scores; never compare teams publicly or use the results for performance evaluation.

---

# Source file: example-retrospective-facilitator.md

# Worked example: retro write-up after a missed sprint goal

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Here are our sticky notes from the retro. We missed the sprint goal. Write it up."

## Output

**Previous actions:** test-data refresh automated: done. Pairing on support tickets: dropped (support load fell; agreed).

**What went well:** the team swarmed the production incident on day 3 and restored service within an hour. Celebrate it.

**Themes (team's language)**

| Theme | Votes | Root-cause hypothesis |
|---|---|---|
| "Stories weren't ready" | 9 | Refinement happened the day before planning, so unknowns surfaced mid-sprint |
| "Waiting on the API team" | 7 | Two stories depended on an unscheduled change in another team; dependency not raised at planning |
| "Too many meetings" | 3 | Lower energy; park for now |

**Actions (max three)**

| Action | Owner | Due | How we'll know it worked |
|---|---|---|---|
| Move refinement to mid-sprint and refine only the next sprint's top items | PO | Next sprint | No story pulled back for unknowns |
| At planning, check every story for external dependencies and raise them at the cross-team sync | Scrum master | Next planning | Dependencies visible before the sprint starts |

**Systemic flag:** "Waiting on the API team" has appeared in three retros in a row. Escalate to the team-of-teams sync as a systemic impediment.

## Why this works
- Blameless: talks about the process, not who was late.
- Two specific actions with owners and success signals, instead of "communicate better".
- Spots the repeated issue and escalates it beyond the team.
