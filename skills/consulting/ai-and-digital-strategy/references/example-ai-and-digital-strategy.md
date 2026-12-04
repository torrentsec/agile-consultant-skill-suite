# Worked example: prioritising GenAI use cases

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Prioritise these GenAI use cases for a UK insurer: claims summarisation, a customer chatbot, underwriting pricing assistant, internal policy search."

## Output

**Answer:** start with claims summarisation and internal policy search in wave 1. They change a workflow, use data the insurer controls, and carry lower regulatory exposure. Hold the pricing assistant until model-risk governance for AI is in place.

| Use case | Workflow changed | Value (range, basis) | Feasibility | Risk tier | Evaluation measure | Owner | Wave |
|---|---|---|---|---|---|---|---|
| Claims summarisation | Handler reads AI summary, then decides | £1.5–3m/yr: 10–20% handler time on 400 FTE at £37k loaded `[ILLUSTRATIVE]` | H: documents already digital | Limited; human decides | Summary accuracy on 200 real claims; minutes per claim | Claims ops director | 1 |
| Internal policy search | Staff ask instead of browsing the intranet | £0.3–0.6m/yr `[ILLUSTRATIVE]` | H | Minimal | Answer correctness on a 100-question test set | COO | 1 |
| Customer chatbot | First-line servicing | £1–2m/yr `[ILLUSTRATIVE]` | M: integration with policy admin | Consumer-outcome risk | Containment and complaint rate | Customer director | 2 |
| Pricing assistant | Underwriter pricing support | Unclear until tested | M | Higher: could fall under AI Act high-risk rules for life and health pricing `[TO VERIFY]`; model-risk scope | Pricing accuracy vs. control group | Chief underwriter | 3 |

**Before any use case scales:** a test set of real tasks, quality and cost per task, and the business metric it should move. Value is shown net of run cost; capacity released becomes cash only if hiring plans change.

## Why this works
- Prefers use cases that redesign a workflow over adding an assistant.
- Values are ranges with their basis and labels, net of run cost.
- Regulatory exposure is classified per use case, with dates and scope marked to verify.
