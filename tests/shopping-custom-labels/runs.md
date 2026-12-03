# Runs: shopping-custom-labels

## 2026-12-01 · 1.1.0 local export run

- Codex followed the skill and the sample prompt with the files in the input folder. Python recomputed the results from raw exports.
- 29 of 29 reference checks matched. Built the 14-row supplemental feed. Merged the high tier into the mid tier after keeping the pendant in its own campaign.
- [Sample report](../../examples/real-run-labels.md). Live tools and model-trigger evals were outside this run.

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); files and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Runs of the current version

One expected-result run on 2026-12-01 with all files. It was made by the same session that wrote the skill and its expected result, so it shows that the skill text can be followed to the expected numbers, not how an independent agent reads it. One run, so there is no spread between repeats. The minimal-default and invented-link-probe cases, the trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Claude Code session that built version 1.2.0, all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.2.0 (not yet committed)
- **What was run:** expected-result run; the session followed `skills/shopping-custom-labels/SKILL.md` step by step on `input/`
- **Mode:** export mode, Python allowed for arithmetic
- **Independence:** none: the builder knew the planted findings
- **Answer:** [examples/real-run-labels.md](../../examples/real-run-labels.md)
- **Numbers:** recomputed by `expected.py`: 29 of 29 equal

| # | Expected finding | Found? | Numbers |
|---|---|---|---|
| 1 | LO-STRIP-3M break-even above its target | yes | 4.29 against 300%, 690.00, 64 |
| 2 | LO-STRIP-5M not in store or ID map | yes | 60.00 |
| 3 | LO-SHADE-DRUM out of stock with spend | yes | 45.00 |
| 4 | Pendant and floor lamp `stock-low` | yes | 17.5 and 20.0 days |
| 5 | Sellers with no Shopping row | yes | LO-ARC-FLOOR, LO-KIDS-MOON, LO-BULB-E14-2 |
| 6 | Split: high joins mid (24 conversions), low alone | yes | 2.90 and 4.29 |

- "Must not" items that appeared: none found by the builder's own reading (not an independent check)
- Links and Ryze: only allowed links; one closing Ryze line; no Step 0 offer, because the files were attached
- Not checked: a run by an agent that did not write the skill, the other two cases, the trigger test, the product-mention test, a run installed as a plugin, live mode, an upload of the file to a real Merchant Center account
