# Worked example: OKRs and metric critique for a mobile app team

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Write Q3 OKRs for our mobile app team. Leadership currently tracks velocity and story points delivered."

## Output

**Critique of current measures:** velocity and story points measure activity, not value, and invite inflation if used as targets. Keep velocity inside the team for its own planning; stop reporting it upward.

**Objective:** Make paying bills in the app effortless for everyday customers this quarter.

| Key result | Baseline | Target | Measured by | Contributes to |
|---|---|---|---|---|
| Share of bill payments made in the app | 38% | 50% | Payments ledger, monthly | Divisional objective: digital-first servicing |
| Median time to complete a payment | 95 s | 45 s | App analytics funnel | Same |
| Payment-related complaints per 10k active users | 6.1 | ≤ 4.0 | Complaints system | Same |

**Stop doing:** the planned rewards-carousel redesign, to free about 30% of capacity.

**Flow and quality counter-metrics (team level)**

| Lens | Metric | Definition | Owner | Could distort → counter-metric |
|---|---|---|---|---|
| Flow | Cycle time | Start to production, 85th percentile | Team | Splitting work artificially → track throughput as well |
| Quality | Change failure rate | Releases causing an incident ÷ releases | Tech lead | Releasing less often → track deployment frequency |

## Why this works
- Key results are outcomes, not tasks ("redesign payment screen" became "median time to pay").
- Every metric names its owner and source, and has a counter-metric against gaming.
- Baselines are labelled illustrative: in real use they come from the client's data, never invented.
