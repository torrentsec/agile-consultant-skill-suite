# Bundled reference files from the problem-solving-and-structuring skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: example-problem-solving-and-structuring.md | A worked example of good output |

---

# Source file: example-problem-solving-and-structuring.md

# Worked example: issue tree for falling margins

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Build an issue tree for falling margins." Context: a regional grocery chain; EBIT margin down from 4.0% to 2.6% in two years.

## Output

**Question:** why has EBIT margin fallen 1.4 points in two years, and which levers would recover at least 1 point within 18 months?

**Day 1 answer:** most of the fall comes from gross margin (promotional depth and mix shift to discounters' price points), not from operating cost. To be tested first, because it would change where we look.

```
Why has EBIT margin fallen 1.4 pts?
├── Gross margin fell?
│   ├── Price: deeper or more frequent promotions?      ← priority (hypothesis: yes)
│   ├── Mix: shift to lower-margin categories or own-label?
│   └── Cost of goods: supplier terms or shrinkage worse?
├── Operating cost rose as % of sales?
│   ├── Labour: wage rises not offset by productivity?  ← priority
│   ├── Energy and occupancy?
│   └── Central overheads?
└── Sales fell, so fixed costs weigh more?
    ├── Like-for-like volume per store?
    └── Store openings or closures?
```

**How we'll try to kill the Day 1 answer:** if gross margin fell less than 0.7 points, the hypothesis is wrong and labour becomes the lead branch.

| Branch | Analysis | Data | Owner | Days |
|---|---|---|---|---|
| Promotions | Promo share of sales and average depth by quarter | EPOS, promo calendar | Analyst A | 3 |
| Labour | Hours per £1k sales vs. wage rate | Rota system, payroll | Analyst B | 4 |

## Why this works
- The tree is MECE (gross margin, operating cost, volume) and goes one level deeper on each branch.
- A Day 1 answer focuses the work, and a test is defined that would disprove it.
- Priority branches have specific analyses, data sources and owners.
