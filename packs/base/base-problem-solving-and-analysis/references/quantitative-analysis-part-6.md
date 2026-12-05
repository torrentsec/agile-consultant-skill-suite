# Bundled reference files from the quantitative-analysis skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: example-quantitative-analysis.md | A worked example of good output |

---

# Source file: example-quantitative-analysis.md

# Worked example: sizing a market two ways

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Size the market for pet insurance in Germany."

## Output

**Answer:** about €0.9–1.6bn of gross written premium a year `[ILLUSTRATIVE]`, with a base case of €1.2bn. That is large enough for an entrant to reach €50m within five years with a 4–5% share.

**Equation spine (top-down):** households × share owning a dog or cat × share insured × average annual premium.

| Assumption | Value | Source | Sensitivity |
|---|---|---|---|
| Households | 41m | Federal statistics office `[TO VERIFY]` | Low |
| Share owning a dog or cat | 35% | `[ILLUSTRATIVE]` | Medium |
| Share of those insured (health or surgery cover) | 25% | `[ILLUSTRATIVE]` | High |
| Average annual premium | €330 | `[ILLUSTRATIVE]` | High |

Calculation: 41m × 35% × 25% × €330 ≈ €1.18bn.

**Cross-check (supply side):** if the top five insurers write €0.8bn and hold 65% of the market `[ILLUSTRATIVE]`, the total is about €1.23bn. The two methods agree within 5%.

| Case | Insured share | Premium | Market |
|---|---|---|---|
| Low | 20% | €300 | €0.86bn |
| Base | 25% | €330 | €1.18bn |
| High | 30% | €360 | €1.55bn |

**So what:** the market's size depends mostly on the insured share. Confirm it with the insurance association's statistics before using the number.

## Why this works
- Leads with the number and what it means for the decision.
- Every input is sourced or labelled; the most sensitive ones are named.
- A second method checks the first, and the range is shown.
