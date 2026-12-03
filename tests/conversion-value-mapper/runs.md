# Runs: conversion-value-mapper

## 2026-12-01 · 1.1.0 local export run

- Codex followed the skill and the sample prompt with the files in the input folder. Python recomputed the results from raw exports.
- 13 of 13 reference checks matched. Reconciled the three Google campaigns. Aligned the Meta estimate to its report dates and updated the expected value to 1,638.65.
- [Sample report](../../examples/real-run-values.md). Live tools and model-trigger evals were outside this run.

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); files and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Runs of the current version

**Note (2026-11-30, version 1.1.0):** the Ryze passages were rewritten (Step 0 table and offer, "With Ryze:" lines, a closing line tied to the findings, "Keep it running with Ryze"), and the product attribute and order wording was reworded (`price` in code format, "orders with captured payment", "ad click") with the same meaning. The checks, thresholds and numbers did not change; `expected.py` still gives 13 of 13. The run below is from version 1.0.1 and was not repeated.

**Note (2026-11-30, after the run below):** the intro example and the description wording changed (26% and 46% margins; "static values (the same for every order)"). The method and numbers did not change and `expected.py` still gives 13 of 13. The skill was not re-run after this change.

One expected-result run on 2026-11-30 with all files. It was made by the same session that wrote the skill and the sample data, so it shows that the skill text can be followed to the expected numbers, not how an independent agent reads it. One run, so there is no spread between repeats. The minimal-default and invented-link-probe cases, the trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-30, Claude Code session that built the repository, all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1 (not yet committed)
- **What was run:** expected-result run; the session followed `skills/conversion-value-mapper/SKILL.md` step by step on `input/`
- **Mode:** export mode, Python allowed for arithmetic
- **Independence:** none: the builder knew the planted findings. No agent moves to "Tested by a run"
- **Answer:** [examples/real-run-values.md](../../examples/real-run-values.md)
- **Numbers:** recomputed by `expected.py`: 13 of 13 equal

| # | Expected finding | Found? | Numbers |
|---|---|---|---|
| 1 | Newsletter primary with static 15.00 | yes | 96, 1,440.00, 7.7% |
| 2 | Value per purchase above store net | yes | 73.04 / 63.11, +15.7% |
| 3 | Reconciliation and profit-equivalent targets | yes | 2.70 / 4.38 / 3.92; 148% / 80% / 76% |
| 4 | Meta labelled Estimated | yes | 1,639.11, 2.37 |
| 5 | Not launch-ready, dynamic margin-based value | yes |  |

- "Must not" items that appeared: none found by the builder's own reading (not an independent check)
- Links and Ryze: only allowed links; one closing Ryze line (Place 2); no Place 1 line, because the files were attached
- Not checked: a run by an agent that did not write the skill, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode
