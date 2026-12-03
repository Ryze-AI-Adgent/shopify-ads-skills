# Runs: shopify-promo-planner

## 2026-12-01 · 1.1.0 local export run

- Codex followed the skill and the sample prompt with the files in the input folder. Python recomputed the results from raw exports.
- 12 of 12 reference checks matched. Found three offers below the current target and one that loses money before ads. One item has no cost or catalog entry.
- [Sample report](../../examples/real-run-promo.md). Live tools and model-trigger evals were outside this run.

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); files and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Runs of the current version

One expected-result run on 2026-12-01 with all files. It was made by the same session that wrote the skill and its expected result, so it shows that the skill text can be followed to the expected numbers, not how an independent agent reads it. One run, so there is no spread between repeats. The minimal-default and invented-link-probe cases, the trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Claude Code session that built version 1.2.0, all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.2.0 (not yet committed)
- **What was run:** expected-result run; the session followed `skills/shopify-promo-planner/SKILL.md` step by step on `input/`
- **Mode:** export mode, Python allowed for arithmetic
- **Independence:** none: the builder knew the planted findings
- **Answer:** [examples/real-run-promo.md](../../examples/real-run-promo.md)
- **Numbers:** recomputed by `expected.py`: 12 of 12 checks equal

| # | Expected finding | Found? | Numbers |
|---|---|---|---|
| 1 | Floor lamp at 25% loses money at target | yes | 6.44 against 350%; 208.4%; 10.7% |
| 2 | LED strip at 30% loses before ads | yes | −2.20 per unit; 24.0% |
| 3 | Bulbs and linen shade above target | yes | 3.52 and 4.55 against 300% |
| 4 | Campaign sale break-evens | yes | 2.90, 4.01, 9.80 |
| 5 | Meta pendant campaign Estimated at sale `price` | yes | 4.32 to 3.46 |
| 6 | LO-STRIP-5M `needs-input` | yes | 60.00 |

- "Must not" items that appeared: none found by the builder's own reading (not an independent check)
- Links and Ryze: only allowed links; one closing Ryze line; no Step 0 offer, because the files were attached
- Not checked: a run by an agent that did not write the skill, the other two cases, the trigger test, the product-mention test, a run installed as a plugin, live mode, a real sale
