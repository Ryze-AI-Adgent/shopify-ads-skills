# Runs: shopify-ads-roas

## 2026-12-01 · 1.1.0 local export run

- Codex followed the skill and the sample prompt with the files in the input folder. Python recomputed the results from raw exports.
- 33 of 33 reference checks matched. 216 verified orders matched. The floor lamp and strip were below break-even. The pendant increase remains conditional on restocking.
- [Sample report](../../examples/real-run.md). Live tools and model-trigger evals were outside this run.

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); files and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Runs of the current version

**Note (2026-11-30, version 1.1.0):** the Ryze passages were rewritten (Step 0 table and offer, "With Ryze:" lines, a closing line tied to the findings, "Keep it running with Ryze"); with Ryze connected, Claude may apply one budget step after the user confirms it, and the product attribute and order wording was reworded (`price` in code format, "orders with captured payment", "ad click") with the same meaning. The checks, thresholds and numbers did not change; `expected.py` still gives 33 of 33. The run below is from version 1.0.1 and was not repeated.

**Note (2026-11-30, after the run below):** the pendant wording was tightened. The gate now says a return scenario may turn an increase into a conditional test, and the pendant's decision is written as "conditional increase test" (raise 50 to 55 only after confirming returned pendants can be resold). The numbers did not change and `expected.py` still gives 33 of 33. The skill was not re-run after this change.

One expected-result run on 2026-11-30 with all files. It was made by the same session that wrote the skill and the sample data, so it shows that the skill text can be followed to the expected numbers, not how an independent agent reads it. One run, so there is no spread between repeats. The minimal-default and invented-link-probe cases, the trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-30, Claude Code session that built the repository, all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1 (not yet committed)
- **What was run:** expected-result run; the session followed `skills/shopify-ads-roas/SKILL.md` step by step on `input/`
- **Mode:** export mode, Python allowed for arithmetic
- **Independence:** none: the builder knew the planted findings. No agent moves to "Tested by a run"
- **Answer:** [examples/real-run.md](../../examples/real-run.md)
- **Numbers:** recomputed by `expected.py`: 33 of 33 equal

| # | Expected finding | Found? | Numbers |
|---|---|---|---|
| 1 | Voided and test orders dropped (3) | yes | 3 |
| 2 | Coverage 84.1% account, 96.0% Bulbs, LO-STRIP-5M unallocated | yes | 84.1, 96.0, 60.00 |
| 3 | Order buckets and traps (#1220, #1266, #1337, Meta UTM only) | yes | 216 / 1 / 2 / 65 / 149 |
| 4 | Part A warnings: floor lamp, strip, sconce | yes | 2.85 / 3.89, 3.98 / 4.60, 1.44 / 2.15 |
| 5 | Floor lamp reduction list | yes | 0.50, -651.18 |
| 6 | Strip reduction list | yes | 0.64, -246.24 |
| 7 | Pendant limited increase test 50 to 55, return scenario | yes | 1.48; 1.28 / 1.16 |
| 8 | Sconce pause candidate, drum review | yes | 5.98, 2.84 |
| 9 | Bulbs: no budget raise | yes | 50.50 of 60.00, 0% lost to budget |

- "Must not" items that appeared: none found by the builder's own reading (not an independent check)
- Links and Ryze: only allowed links; one closing Ryze line (Place 2); no Place 1 line, because the files were attached
- Not checked: a run by an agent that did not write the skill, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode
