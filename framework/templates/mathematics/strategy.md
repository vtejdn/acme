# Strategy

Apply the [content decision](../../rules/records.md#substantive-material-retention) and [Strategy rules](../../rules/strategies.md).
Replace example facts and links with actual values.

## Route Record Template

```markdown
---
author: Author
---
# Short route title

## Task associations
| Task | Scope |
| --- | --- |
| [Task contract](../tasks/Author_T_F0001_v1.md#contract) | State the authorized scope served. |

## Route
| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | State the priority and allocation. |

## Feedback and lineage
| Relation | Source | Scope |
| --- | --- | --- |

## Breakthrough Target and Mechanism
State the advance sought and the mechanism that could achieve it.

## Central Obstruction and Key Open Points
State the decisive barrier and main unresolved premises.

## Next Discriminating Step and Decision Conditions
State the next test and how its outcomes would change the route.

## Evidence Pointers
Link the exact L, C, J or R evidence that supports the current strategy.
```

### Substrategy parent row

Add this row to the `## Route` table only for a child route, using the actual parent and stable anchor.

```markdown
| parent | [Parent route](Author_S_F0001.md#route) |
```
