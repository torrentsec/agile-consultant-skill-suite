# Worked example: finding price leakage in discount data

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Where is price leakage in this discount data?" (12 months of invoice lines for an industrial distributor.)

## Output

**Answer:** between invoice and pocket price, 3.8 points of list price leak on large accounts and 6.6 points on small accounts, mostly from rebates and free freight that small accounts get without the volume to justify them. Tightening two policies could recover £1.8–2.6m a year `[ILLUSTRATIVE]`.

**Price waterfall (average, % of list)**

| Step | Large accounts | Small accounts |
|---|---|---|
| List price | 100.0 | 100.0 |
| On-invoice discount | −18.0 | −11.0 |
| Invoice price | 82.0 | 89.0 |
| Volume rebate | −2.5 | −2.0 |
| Free freight | −0.5 | −3.4 |
| Payment terms cost | −0.8 | −1.2 |
| **Pocket price** | **78.2** | **82.4** |

**Insight:** small accounts get rebates designed for volume they don't buy (2.0 points), and free freight costs 3.4 points on small orders.

**Recommendation:** a minimum order value for free freight, and rebate eligibility only above a volume threshold. Expected effect: margin +0.8 to +1.2 points; volume risk −1% to −3% among small accounts. Test in one region for a quarter before rollout.

## Why this works
- The waterfall shows where leakage sits, by segment.
- The recommendation states margin and volume effects as ranges, with the main risk.
- Arithmetic checks: each column adds up to the pocket price.
