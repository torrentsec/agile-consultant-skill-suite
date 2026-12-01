---
name: quantitative-analysis
description: Quantitative and qualitative analysis for consulting work: market sizing and guesstimates, unit economics, financial diagnostics, business statistics, NPV and capital budgeting, interview coding and theme analysis, SQL for analysts, process mining and quantitative risk. Use when the user needs numbers worked out, a market sized, a model or analysis designed, survey or interview data analysed, or an estimate sanity-checked. Not for chart design (use executive-communication).
---

# Quantitative analysis

Get to a defensible number fast, show the working, and sanity-check everything.

First run **knowledge-base-first** to pull your firm's own methods, templates and prior work on this topic; use the material in this skill to fill gaps. If the user has supplied data, analyse that data rather than estimating.

## Workflow
1. **Restate the question as a number**: what exactly is being estimated or tested, for what decision, at what precision.
2. **Choose the method**: top-down, bottom-up, supply-side, or two methods reconciled (`references/guesstimation.md`, `references/commercial-dd-market-sizing-shortcuts.md`).
3. **Lay out the equation spine** before plugging in numbers; state every assumption with its source or label it `[ILLUSTRATIVE]`.
4. **Calculate**: unit economics, price waterfalls and break-even in `references/quantitative-toolkit.md`; data QA and financial diagnostics in `references/quantitative-analysis.md`; statistics and NPV/IRR in `references/stats-and-capital-budgeting-primer.md`.
5. **Sanity-check**: compare against a benchmark or a second method; show the range and the sensitivities that matter most.
6. **Qualitative data**: code transcripts, validate themes, count frequency vs intensity (`references/qualitative-analysis.md`).
7. **Answer the "so what"**: what the number means for the decision.

## Rules
- Label invented or example figures `[ILLUSTRATIVE]`; never present them as data. Mark unverified facts `[TO VERIFY]`.
- Name the source of any benchmark, statistic or case you use. If you can't name one, say so rather than implying a source.
- Sanity-check arithmetic before presenting it.
- Lead with the answer (see **executive-communication**).

## Reference files

Open a file only when the task needs it.

| When | Read |
|---|---|
| Financial modeling, data analysis, quantitative work | `references/tools-and-analysis.md` |
| Back-of-envelope sizing, unit economics, price waterfall | `references/quantitative-toolkit.md` |
| Data QA protocol, Excel tools, financial diagnostics | `references/quantitative-analysis.md` |
| Coding transcripts, theme validation, affinity mapping | `references/qualitative-analysis.md` |
| Business statistics (central tendency, dispersion, distributions, hypothesis tests, z/t/χ²), reading an A/B test readout, sample size; capital budgeting (TVM, NPV, IRR, PI, payback, when they conflict), balance-sheet/cash-flow quick read | `references/stats-and-capital-budgeting-primer.md` |
| Market sizing, Fermi estimation, guesstimate | `references/guesstimation.md` |
| Commercial DD Market Sizing Shortcuts — Three-source triangulation (top-down adaptation, bottom-up unit economics, public comparables revenue proxy); 10-day timeline; 5 sanity checks; uncertainty disclosure language standard | `references/commercial-dd-market-sizing-shortcuts.md` |
| SQL for product/analyst questions — joins, GROUP BY/HAVING, PM-lens queries | `references/sql-for-pm-analysts.md` |
| Process Mining & Operational Intelligence — Celonis/UiPath Process Mining/SAP Signavio, event log extraction, conformance checking, digital twin methodology, RPA integration, financial impact quantification | `references/process-mining-operational-intelligence.md` |
| ERM & Quantitative Risk — ISO 31000/COSO ERM, risk taxonomy, three lines of defense, Monte Carlo simulation (P10/P50/P90), VaR/CVaR, CCAR/DFAST stress testing, Riskonnect/MetricStream platforms | `references/erm-quantitative-risk.md` |
