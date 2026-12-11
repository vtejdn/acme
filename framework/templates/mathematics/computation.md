# Computation

Apply the [content decision](../../rules/records.md#substantive-material-retention) and [Computation rules](../../rules/computations.md).
Replace example facts and links with actual values.

## Computation Directory README

```markdown
---
author: Alice
---
# Mathematical computation title

Context: precise links to the responsible Task, Claim, exploration or source audit.

## Question and scope
Question, tested range, assumptions and arithmetic mode.

## Files
| File | Role |
| --- | --- |
| [main.py](main.py) | Actual program role. |
| [input.json](inputs/input.json) | Required original input and scope. |

## Reproduction
Working directory, command, required inputs and dependency order.
Replaceable result: `mathematics/computations/outputs/Alice_J_W0001/result.json`.
Give the retained prerequisites and commands in the order needed to generate and verify the result from empty outputs.
Describe the selected data or generation materials and any reconstruction checks or cost that affect the choice.
State precision, tolerance, seed and software dependencies when relevant to reproduction.
Identify verification-only commands and their required existing evidence.

## Results and limits
Observed outcome and finite coverage, or not run / incomplete / unknown generator.
Links to responsible mathematics, meaningful failures and actual reviews.
What is established and what remains outside the computation.
```
