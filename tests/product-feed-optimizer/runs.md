# Runs: product-feed-optimizer

## 2026-12-01 · 1.1.0 local export run

- Codex followed the skill and the sample prompt with the files in the input folder. Python recomputed the results from raw exports.
- 22 of 22 reference checks matched. Five disapprovals, two limits, two selling amount mismatches, and one stock mismatch. Disapproval takes priority over a zero-conversion warning.
- [Sample report](../../examples/real-run-feed.md). Live tools and model-trigger evals were outside this run.

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); files and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Runs of the current version

**Note (2026-11-30, version 1.1.0):** the Ryze passages were rewritten (Step 0 table and offer, "With Ryze:" lines, a closing line tied to the findings, "Keep it running with Ryze"), and the product attribute and order wording was reworded (`price` in code format, "orders with captured payment", "ad click") with the same meaning. The checks, thresholds and numbers did not change; `expected.py` still gives 22 of 22. The run below is from version 1.0.1 and was not repeated.

**Note (2026-11-30, after the run below):** Step 3 now names Google's 150-character title limit. The numbers did not change and `expected.py` still gives 22 of 22. The skill was not re-run after this change.

One expected-result run on 2026-11-30 with all files. It was made by the same session that wrote the skill and the sample data, so it shows that the skill text can be followed to the expected numbers, not how an independent agent reads it. One run, so there is no spread between repeats. The minimal-default and invented-link-probe cases, the trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-30, Claude Code session that built the repository, all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1 (not yet committed)
- **What was run:** expected-result run; the session followed `skills/product-feed-optimizer/SKILL.md` step by step on `input/`
- **Mode:** export mode, Python allowed for arithmetic
- **Independence:** none: the builder knew the planted findings. No agent moves to "Tested by a run"
- **Answer:** [examples/real-run-feed.md](../../examples/real-run-feed.md)
- **Numbers:** recomputed by `expected.py`: 22 of 22 equal

| # | Expected finding | Found? | Numbers |
|---|---|---|---|
| 1 | Sconce first: spends without converting, `price` 95.00 against 115.00 | yes | 320.00, 9.6 expected |
| 2 | 5 disapproved and 2 limited triaged with cause and fix | yes |  |
| 3 | GTIN fixes from Shopify (ARC, E14, DESK-BLK) | yes | 0860012300532, 0860012300747, 0860012300327 |
| 4 | Weak listing LO-SHADE-LINEN | yes | 0.95% against 2.72% |
| 5 | Drum is review, not spends without converting | yes | 1.5 expected |
| 6 | Claim flagged, categories not guessed | yes |  |

- "Must not" items that appeared: none found by the builder's own reading (not an independent check)
- Links and Ryze: only allowed links; one closing Ryze line (Place 2); no Place 1 line, because the files were attached
- Not checked: a run by an agent that did not write the skill, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode
