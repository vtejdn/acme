# Task

Apply the [content decision](../../rules/records.md#substantive-material-retention) and [Task rules](../../rules/tasks.md) and [proof completion review](../../rules/proof-audits.md#independent-review-obligations).
Replace example facts and links with actual values.
Use one of the optional coordination examples only when it describes the actual Task.

## Task Material Template

```markdown
---
author: Author
---
# Mathematical task title

## Contract
### Original question
Precise mathematical question, hypotheses, quantifiers and intended conclusion.

### Scope and exclusions
Objects and parameter ranges; separate questions outside this Task.

### Completion criteria
The proof, rigorous counterexample, classification or other mathematical result that resolves this exact question, and its required review.

## Current decision
[Selected decision](#decision-initial)

## Lifecycle and completion
### Decision initial
| Field | Value |
| --- | --- |
| date | 2026-10-18T01:30 |
| status | proposed |
| authority | Actual human instruction or attributed proposal, with its scope. |
| reason | Actual reason for proposing this mathematical question. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Exact question, hypotheses and completion criteria above. |
```

### Joint contract

```markdown
## Task coordination

| Field | Value |
| --- | --- |
| task-type | joint |
```

### Individual participation

```markdown
## Task coordination

| Field | Value |
| --- | --- |
| joint-task | [Adopted common contract](Author_T_A0001_v1.md#contract) |
```
