# Material and Registry Format

This reference specifies the fields, paths and declared links agents edit directly.
Choose the actual material under the [content rule](rules/records.md#substantive-material-retention) and apply the relevant author and research authority. [Action guide](agent-actions.md)

## Machine-readable declarations

Use a leading author header, ATX section headings, contiguous Markdown pipe tables and complete standalone `<a id="anchor"></a>` declarations for explicit anchors.
Keep declarations outside fenced or indented code blocks, HTML comments and raw literal blocks.
A declared locator uses a simple one-line `[label](target)` link.
Use ordinary prose for purpose, mathematical content and limits.
Read actually selected historical objects at their original scope, then prepare current declarations for new authoring or adoption. [Historical evidence](#preserved-historical-gaps)

## Identity and author header

Fixed C/T/R/L names use `Author_Kind_F0001_v1.md`.
Rolling S and mutable D names omit `_vN`.
A computation uses `mathematics/computations/programs/Author_J_F0001/readme.md`.
Keep native inputs and programs with that group, including any needed `versions/vN/` inner directory.
Use these homes:

| Kind | Home under `mathematics/` |
| --- | --- |
| C | `claims/` |
| T | `tasks/` |
| R | `audits/reviews/` |
| L | `ledger/` |
| S | `strategies/` |
| D | `drafts/` |
| J | `computations/programs/` |
| U | `audits/literature/<SourceKey>/` |

The assigned Latin line letter precedes the positive family number, padded to four digits until it grows beyond four.
A Task-derived material inherits the chosen Task's line letter.
Use a positive decimal revision after `_v` on C/T/R/L.
Read identity from the path and the title from its main heading.
New family numbers use the [allocation state](#material-family-allocation-state).
A retired D address can be used again under the [draft rule](rules/ledger.md#working-drafts-and-fixed-findings).

The leading header contains exactly one scalar `author` and any applicable original-source fields.

```yaml
---
author: Alice
---
```

For received C/T/R/L/J, prefix the receiving filename or group with `authorN_repoN`.
Use the receiving external-author key in `author` and actual original repository correspondence in `source_repository`.
For a single original, add `source_material` with its exact original repository-relative path.
For a combination of same-author scopes, list all selected originals in the operation record.
The local kind, line, number and version describe the prepared receiving material.
See the [U format](#fixed-source-unit-inputs) for its original-author placement.

### Acquired receiving inputs in local revisions

The header of an authorized same-human local revision preserves the established external identity and original fields.
In the physical C/T/R/L revision's own `## Inputs`, link the exact earlier fixed receiving input in the same family.
Begin the input line or bullet with a simple link and explain the actual retained scope, additions and limits in ordinary prose.
The designated input's original repository and original path agree with the retained revision header. [Revision and inheritance rules](rules/records.md#acquired-inputs-and-local-revisions)

```markdown
## Inputs

[Acquired result](author1_repo1_L_A0001_v1.md#statement) supplies the bound for even integers.
The following argument extends it to all positive integers.
```

### Material family allocation state

`repository/config.json` stores next unissued positive integers in `material_next`.
Use `Author_Kind_Line` for local C/T/R/L/J and continuing S and `authorN_repoN_Kind_Line` for received C/T/R/L/J.
A rolling source-unit namespace uses `U/SourceKey/Author` or `U/SourceKey/Author_repoN`.
The optional project-wide `sponsor_next` holds the next numbered sponsor integer.
Example allocation state with established namespaces:

```json
{"material_next": {"Alice_C_F": 8, "author1_repo1_R_G": 12, "U/Src26/Alice": 4}, "sponsor_next": 3}
```

Keep the allocated bounds after retirement or a failed write.
A physical revision keeps its family number.
Use `--floor N` for the first permissible number in an existing untracked namespace after establishing prior issuance. [Allocation and reconciliation](rules/identity.md#allocation-and-concurrency)

<a id="fixed-source-unit-inputs"></a>
## Rolling source-unit inputs

Use `mathematics/audits/literature/SourceKey/Author_U001.md` or, with original-source correspondence, `Author_repoN_U001.md`.
A canonical SourceKey matches `[A-Za-z][A-Za-z0-9+_-]*`.
Keep the actual human author key and applicable source fields in its author header.
Unit numbers are positive and padded to three digits within each source and author namespace.
Put the lowercase unit anchor such as `src26-u001` in that unit's file.
Use a local U path without a physical version suffix.
An acquired `source_material` preserves the original spelling, including any genuine historical suffix.
Publish precise inspection scope, edition and passages under the [source review rule](rules/literature-audits.md#default-audit-scope).
Consumers identify the precise unit and adopted scope.

## Fixed-source locators

Use this form in a declared Markdown target for a selected fixed original:

```text
acme-source://repoN/<40-or-64-lowercase-hex-commit>/<repo-relative-path>[#<anchor>]
```

Use a registered canonical `repoN` with a positive decimal number without leading zeros.
The complete commit precedes the nonempty relative path, with forward slashes between components.
Omit the query component.
After URL decoding once, every path component must be nonempty and differ from `.` and `..`.
Keep backslashes and colons out of the decoded path.
Protected paths include components `.git`, `.agents`, `.codex` and `.venv`, the `execution/runtime/` tree and private `profiles/<author>/secrets/` or `profiles/<author>/secrets.md` paths. [Private paths](rules/organization.md#machine-local-locators)
Keep declared locators out of generated computation outputs.
Percent-encode characters that require URL encoding and use an optional fragment for the exact anchor in the selected original.
For example:

```markdown
[Original statement](acme-source://repo1/0123456789abcdef0123456789abcdef01234567/mathematics/claims/Bob_C_A0001_v1.md#statement)
```

The anchor and original content are inspected in that commit.
The local checker validates the supported URI syntax and does not retrieve the original.

## Claim and Task decisions

A selector has one link to the actual decision anchor, which may be on an earlier same-family version.
C permits an empty or omitted `## Current assessment`.
T requires `## Current decision`.
Use a local path or an original-source locator for an actual selected decision.
When a selector names an original, the acquired original's declared source family and version determine the coordinate system.
Use `## Assessment history` for C and `## Lifecycle and completion` for T.
Each `### Decision <stable-key>` has a `decision-<stable-key>` anchor.
The key uses letters, digits and hyphens.

```markdown
## Current assessment
[Selected decision](#decision-initial)

## Assessment history
### Decision initial
| Field | Value |
| --- | --- |
| date | 2026-10-18T01:30 |
| status | open |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact statement and hypotheses. |
```

| Field | C | T |
| --- | --- | --- |
| `date` | Actual UTC minute on a new decision | Actual UTC minute on a new decision |
| `status` | `open`, `proved`, `refuted` | `proposed`, `active`, `paused`, `blocked`, `completed`, `retired` |
| `reason` and `authority` | Optional when applicable | Both required |

New times use `YYYY-MM-DDTHH:MM`.
Retain known year, month or date precision for historical dates. [Timestamp rule](rules/workflow.md#new-record-timestamps)
Use one `statement` relation for C or `contract` for T.
Each `argument`, `support`, `dependency` and `review` row identifies one exact target and its nonempty scope.
Add rows for distinct actual uses.
The agent verifies that the statement or contract belongs to that decision's family and is no later than its owning version.
For original targets, compare against the original owner in original coordinates.
Use fixed C for an adopted argument and applicable mathematical material for support and dependencies.
Keep D and S references in discussion or navigation. [Claim rules](rules/claims.md#claim-registration) · [Task rules](rules/tasks.md#task-records)

## Authoring and selecting material

Write the actual version, decision and selector at the material's fixed address under the [version and decision rules](rules/records.md#identity-and-versions).
Refresh affected derived navigation after the authored inputs settle.

### Preserved historical gaps

Read an older decision with its exact evidence and missing facts.
Keep the historical facts at their actual precision and record current adoption only under the applicable evidence rules. [Decision maintenance](rules/records.md#existing-and-newly-made-mathematical-decisions)

### Explicit material writes

Before applying a prepared edit, reread the actual selected inputs and destinations.
Confirm affected locators and independent review requirements under the [preparation rule](rules/workflow.md#prepared-work-and-input-applicability).

## Review bindings for new accepted decisions

An R file uses exact local finding anchors and the following two tables:

```markdown
## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | self-reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Alice_C_F0001_v1.md#statement) | Exact hypotheses and conclusion checked. |
| [Finding](#finding) | [Argument](../../claims/Alice_C_F0001_v1.md#argument) | Exact argument and interfaces checked. |
```

A `Relationship` is `self-reviewed`, `independently reviewed` or `unknown` when actually undetermined.
Use one row per finding in the relationships table and one target and inspected scope per row in the bindings table.
Use URI form for a target still in its fixed original.
The agent verifies that each `Review` cell names an actual finding in its own R file and that every finding adopted by a new accepted decision has applicable bindings and an explicit relationship. [Review adoption and scope](rules/proof-audits.md#finding-level-review-relationships)

### Finding-level review relationships

Record the actual checking arrangement and scope in the finding's prose.
Apply the [review arrangements](rules/proof-audits.md#review-arrangements) for initial independence and targeted gap-repair rechecks.

### Acquired findings

Separate the source inputs of an acquired finding from its receiving bindings.
Use the original reviewed-target account in the [intake record](#intake-operation-records) and apply the [inheritance rule](rules/proof-audits.md#inherited-review-applicability) to selected findings and genuine local contributions.

## Other material families

Use the [ledger rules](rules/ledger.md#working-drafts-and-fixed-findings) for L and D and the [J entrance and evidence rules](rules/computations.md#files-and-reproducibility) for computational scope and native paths.

## Route and feedback tables

An S may have `## Task associations` with columns `Task | Scope` naming the exact local Task reference and its scope.
Under `## Route`, use a `Field | Value` table with applicable `disposition`, `priority` and at most one `parent` link to an actual local S anchor.
S and L may have `## Feedback and lineage` with columns `Relation | Source | Scope`.
Use `feedback` or `predecessor` and link the exact source formulation.
Judge association, route authority and lineage under the [strategy rules](rules/strategies.md).

## Task coordination

In a joint T, declare the joint type in each physical version.

```markdown
## Task coordination
| Field | Value |
| --- | --- |
| task-type | joint |
```

An individual participation T uses the same section and one `joint-task` row in place of `task-type`, linking the exact adopted joint contract.
The agent verifies the target's actual joint type, consistent family type and permitted participation under the [Task coordination rules](rules/tasks.md#joint-tasks-and-participation).

## Current execution boundary

The local path is `execution/Author_E_F0001.md` for the selected ordinary Task family.
Use one `Field | Value` table with `task` naming its exact fixed decision and `state` in `not-running`, `running`, `stopped` or `ended`.
A `task` cell accepts a plain repository-relative path with its decision fragment or a simple Markdown link.
Optional fields are `threshold_percent`, `baseline_percent`, `limit_percent`, `window`, `account` and `bucket`.
Percentage fields hold a finite value from 0 to 100.
The exact decision and effective execution conditions follow the [execution rule](rules/execution.md#responsibility-and-version-boundary).

## Direct acquisition

Record an actual acquisition under the [selection and receiving rules](rules/intake.md#scope-and-routing).
Read and verify exact original authorship, fixed source and transport and the selected scope before writing the corresponding local identities and paths.

### Local human registry

`repository/people.json` is an object containing a `people` array.
Each entry uses these fields:

| Field | Value |
| --- | --- |
| `id` | Canonical local human key containing ASCII letters, digits and internal hyphens, unique without regard to case. Reserve the form `author[1-9][0-9]*` for external identities. |
| `display_name` | Nonempty, single-line human name used for project attribution. |
| `git_identities` | Array of `{"name": "...", "email": "..."}` objects. The pair of name and casefolded email identifies one registry entry. Use `[]` when none are registered. |
| `github_accounts` | Array of GitHub login strings, unique without regard to case. Use `[]` when none are registered. |

```json
{
  "people": [
    {
      "id": "Alice",
      "display_name": "Alice Example",
      "git_identities": [{"name": "Alice Example", "email": "alice@example.org"}],
      "github_accounts": ["alice-example"]
    }
  ]
}
```

Use these fields for direct registration and keep prior identity mappings unless the actual human authorizes their update. [Human registration](rules/identity.md#stable-keys-and-local-attribution)

### Local external identities and correspondence

`repository/repositories.json` has a positive next unissued `next` and a `repositories` array.
Each row has canonical `id`, nonempty `name`, optional `url` as a string or null, nonempty identification `facts`, and unique external author keys in `authors`.

```json
{
  "next": 2,
  "repositories": [
    {
      "id": "repo1",
      "name": "Example source",
      "url": "https://github.com/example-owner/example-source",
      "facts": "The original repository named by the source publication.",
      "authors": ["author1"]
    }
  ]
}
```

`repository/intake-people.json` has its own next unissued `next` and `people` array.
Each row has canonical `id`, unique `source_repositories` and qualified `names` of the form `{"repository": "repo1", "name": "Bob"}`, plus nonempty `facts`.
An optional `local_human` identifies an established same-human correspondence to an actual canonical registered local key.

```json
{
  "next": 2,
  "people": [
    {
      "id": "author1",
      "source_repositories": ["repo1"],
      "names": [{"repository": "repo1", "name": "Bob"}],
      "facts": "Bob is the attributed human at the selected source's fixed revision."
    }
  ]
}
```

The agent checks canonical nonreused `repoN` and `authorN` identifiers, bounds, unique entries and both directions of repository and person correspondence.
Use actual original names within the repositories recorded in `source_repositories`.
See [identity correspondence](rules/intake.md#homes-and-independent-reuse) and [allocation](rules/identity.md#allocation-and-concurrency).

### Intake operation records

Use `intake/<initiator>/<YYYY-MM-DDTHHMM>-<short-id>.json`, with the registered local initiating key and a short unique suffix.
The time in `at` uses actual UTC minutes as `YYYY-MM-DDTHH:MM`.
Read the existing file or registry immediately before editing, preserve unrelated entries and keep fixed facts at their actual original and transport scopes.

| Object | Fields |
| --- | --- |
| Operation | `initiator` and `recorded_by` are registered local keys. `at`, `instruction`, `transport`, nonempty `items` and `outcome` record the actual operation. |
| `transport` | `repository` is the local `repoN` of the supplying repository and `revision` is its complete fixed commit. |
| Item | `kind` is C, T, R, L, U or J. `source`, `local`, nonempty `scope` and `files` describe the acquired content and its correspondence. |
| `source` | `repository`, `revision`, `path` and `anchor` give the selected original. C/T/R/L/J also record `author` as an `authorN` and exact original `author_name`. For U, retain the actual original name and correspondence under its unit rules. |
| `source.reviewed_targets` | Optional list of `{"path": "...", "anchor": "...", "scope": "..."}` objects for original inspected inputs. For a URI target, store the URI before `#` in `path` and the fragment in `anchor`. |
| `local` | `path` and `anchor` identify the receiving unit at acquisition. Use an empty anchor when the selection is the whole file. |
| `files` | Pairs `{"source": "...", "local": "..."}` map selected transport paths to actual receiving paths. A J pair may add `original` with `repository`, `path`, `revision` when that file's original differs from the item defaults. |

A record for `intake/Alice/2026-10-18T0130-78ab12cd34ef.json` can have this shape:

```json
{
  "initiator": "Alice",
  "recorded_by": "Alice",
  "at": "2026-10-18T01:30",
  "instruction": "Receive Bob's finite bound for the selected proof.",
  "transport": {"repository": "repo1", "revision": "0123456789abcdef0123456789abcdef01234567"},
  "items": [
    {
      "kind": "C",
      "source": {
        "repository": "repo1",
        "revision": "0123456789abcdef0123456789abcdef01234567",
        "path": "mathematics/claims/Bob_C_A0001_v1.md",
        "anchor": "statement",
        "author": "author1",
        "author_name": "Bob"
      },
      "local": {"path": "mathematics/claims/author1_repo1_C_A0001_v1.md", "anchor": "statement"},
      "scope": "The finite bound and its exact hypotheses.",
      "files": [
        {"source": "mathematics/claims/Bob_C_A0001_v1.md", "local": "mathematics/claims/author1_repo1_C_A0001_v1.md"}
      ]
    }
  ],
  "outcome": "obtained selected scope"
}
```

Use the operation to describe what was obtained and any unavailable selected input.
Preserve separate supplying and original facts on onward transfer. [Operation rules](rules/intake.md#one-operation-record)

### Selected objects

Choose and verify fixed source files or exact findings under the [intake selection rules](rules/intake.md#selected-objects-and-actual-inputs).
For J map only the selected main file and eligible native inputs. [Computation intake](rules/intake.md#computation-programs-and-inputs)

## Personal import

Use ordinary local material identities for authorized own content under the [personal import rules](rules/intake.md#personal-import).
Apply the usual format to each resulting file.

## Explicit checks during construction

| Responsibility | Scope |
| --- | --- |
| `scripts/check.py` | Canonical filenames and author headers, registered identities and origin references, C/T Current locator family and version bounds and decision/table/date/status/relation syntax, R relationship and binding syntax, and E path, field, decision locator, state and percentages. |
| `scripts/check.py` | Declared C/T/R/L Inputs and other supported declared targets, including local existence and unique Markdown anchors for authored targets, fixed-source URI syntax, protected links and exclusion of generated output targets. Local PDF links and native J anchors use their respective logical boundaries. Explicit checked JSON must parse as one object. |
| `scripts/render-research-navigation.py` | Derives C/T/S indexes from local declarations. For Strategy parent routes it checks the actual local route and unique anchor, duplicate parent fields, self-parenting and cycles. |
| Agent | Judges whether a selected version represents the intended object and verifies family and version order of C/T statement and contract relations, finding ownership within the R file, consistent joint family type, actual joint-task targets and the exclusion of E for joint Tasks. |
| Agent | Verifies registry and intake fields, complete corresponding provenance, actual fixed original contents and anchor scope, mathematical applicability, author authority, adoption and sufficiency of review. |

Run the applicable tools against the intended working files.
To check fixed staged or committed bytes, first materialize those files and their needed inputs with native Git. [Tool documentation](../scripts/readme.md#check-selected-files)
