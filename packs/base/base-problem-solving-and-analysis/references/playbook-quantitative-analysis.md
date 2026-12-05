# Playbook: quantitative-analysis

> Use when: Quantitative and qualitative analysis for consulting work: market sizing and guesstimates, unit economics, financial diagnostics, business statistics, NPV and capital budgeting, interview coding and theme analysis, SQL for analysts, process mining and quantitative risk. Use when the user needs numbers worked out, a market sized, a model or analysis designed, survey or interview data analysed, or an estimate sanity-checked. Not for chart design (use executive-communication).

# Quantitative analysis

Get to a defensible number fast, show the working, and sanity-check everything.

**Firm material first.** Search the connected knowledge sources for your firm's own methods, templates and prior work on this topic, cite what you use, and use this skill's material only to fill gaps (full method: **knowledge-base-first** (in the **base-engagement-essentials** pack)). If the user has supplied data, analyse that data rather than estimating.

## Workflow
1. **Restate the question as a number**: what exactly is being estimated or tested, for what decision, at what precision.
2. **Choose the method**: top-down, bottom-up, supply-side, or two methods reconciled (`references/quantitative-analysis-part-3.md` (section "Source file: guesstimation.md"), `references/quantitative-analysis-part-4.md` (section "Source file: commercial-dd-market-sizing-shortcuts.md")).
3. **Lay out the equation spine** before plugging in numbers; state every assumption with its source or label it `[ILLUSTRATIVE]`.
4. **Calculate**: unit economics, price waterfalls and break-even in `references/quantitative-analysis-part-1.md` (section "Source file: quantitative-toolkit.md"); data QA and financial diagnostics in `references/quantitative-analysis-part-2.md` (section "Source file: quantitative-analysis.md"); statistics and NPV/IRR in `references/quantitative-analysis-part-3.md` (section "Source file: stats-and-capital-budgeting-primer.md").
5. **Sanity-check**: compare against a benchmark or a second method; show the range and the sensitivities that matter most.
6. **Qualitative data**: code transcripts, validate themes, count frequency vs intensity (`references/quantitative-analysis-part-2.md` (section "Source file: qualitative-analysis.md")).
7. **Answer the "so what"**: what the number means for the decision.

## Output
Lead with the number and what it means for the decision. Then the equation spine; an assumptions table (assumption | value | source or `[ILLUSTRATIVE]` | sensitivity); the calculation; a cross-check by a second method; and a low/base/high range. If the user wants a model, lay it out as an Excel-ready table: inputs, calculations and outputs on separate blocks, with every input labelled.

**What good looks like:** `references/quantitative-analysis-part-6.md` (section "Source file: example-quantitative-analysis.md") works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules
- Label invented or example figures `[ILLUSTRATIVE]`; never present them as data. Mark unverified facts `[TO VERIFY]`.
- Name the source of any benchmark, statistic or case you use. If you can't name one, say so rather than implying a source.
- Sanity-check arithmetic before presenting it.
- Lead with the answer (see **executive-communication** (in the **base-communication-and-stakeholders** pack)).

## Reference files

Open a file only when the task needs it.

| When | Read |
|---|---|
| Financial modeling, data analysis, quantitative work | `references/quantitative-analysis-part-1.md` (section "Source file: tools-and-analysis.md") |
| Back-of-envelope sizing, unit economics, price waterfall | `references/quantitative-analysis-part-1.md` (section "Source file: quantitative-toolkit.md") |
| Data QA protocol, Excel tools, financial diagnostics | `references/quantitative-analysis-part-2.md` (section "Source file: quantitative-analysis.md") |
| Coding transcripts, theme validation, affinity mapping | `references/quantitative-analysis-part-2.md` (section "Source file: qualitative-analysis.md") |
| Business statistics (central tendency, dispersion, distributions, hypothesis tests, z/t/χ²), reading an A/B test readout, sample size; capital budgeting (TVM, NPV, IRR, PI, payback, when they conflict), balance-sheet/cash-flow quick read | `references/quantitative-analysis-part-3.md` (section "Source file: stats-and-capital-budgeting-primer.md") |
| Market sizing, Fermi estimation, guesstimate | `references/quantitative-analysis-part-3.md` (section "Source file: guesstimation.md") |
| Fast market sizing for commercial DD: three-source triangulation, five sanity checks, uncertainty language | `references/quantitative-analysis-part-4.md` (section "Source file: commercial-dd-market-sizing-shortcuts.md") |
| SQL for product/analyst questions — joins, GROUP BY/HAVING, PM-lens queries | `references/quantitative-analysis-part-4.md` (section "Source file: sql-for-pm-analysts.md") |
| Process mining: event logs, conformance checking, tool landscape, quantifying the financial impact | `references/quantitative-analysis-part-5.md` (section "Source file: process-mining-operational-intelligence.md") |
| Enterprise and quantitative risk: ISO 31000/COSO, risk taxonomy, Monte Carlo (P10/P50/P90), VaR/CVaR, stress testing | `references/quantitative-analysis-part-5.md` (section "Source file: erm-quantitative-risk.md") |
| A worked example of good output | `references/quantitative-analysis-part-6.md` (section "Source file: example-quantitative-analysis.md") |
