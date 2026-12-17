# Local ACME tools

The five optional scripts run with Python 3.12 or newer using the standard library.
Run them from the project checkout or pass `--root ROOT`.
With an installed copy, the default is the repository that contains the script.
Use ordinary editing and native Git for authored material, intake, bibliography and setup.
Read the [material format](../framework/material-format.md) for the actual declarations.

## Allocate a number

```text
python scripts/allocate.py --kind C --author Alice --line F
python scripts/allocate.py --kind R --author author3 --source-repository repo2 --line G
python scripts/allocate.py --kind U --source-key Src26 --author Alice
python scripts/allocate.py --sponsor
```

Choose the actual author, kind and line before reserving.
Local permanent families use C, T, S, R, L or J.
Received C/T/R/L/J use their registered receiving authorN and repoN.
A U uses its source key and readable author and can include its registered source repository.
A Task-derived material uses the explicitly selected Task's line letter.
The result gives `namespace`, `id`, `number`, `path` and `next`.
The tool updates the appropriate counter in `repository/config.json`.
Write the material separately.
J returns the program group's README path, and sponsor allocation returns the shared sponsor record path.
Use `--floor N` for an agent-confirmed first permissible number when initializing an existing untracked namespace.
Surviving filenames and sponsor entries are an occupancy floor.
Each reservation advances its stored bound, and a failed subsequent write leaves a gap.
The short `repository/.lock` serializes reservations and `--wait 0` refuses contention immediately.
The default wait is 30 seconds.
Use the [allocation and concurrency rule](../framework/rules/identity.md#allocation-and-concurrency) when integrating changes across checkouts.
Ordinary revisions keep their established family address.
Mutable D addresses follow the reusable [draft rule](../framework/rules/ledger.md#working-drafts-and-fixed-findings).
Reuse of a deleted S address follows the [strategy rule](../framework/rules/strategies.md#retiring-and-reusing-a-strategy-address).

## Render research navigation

```text
python scripts/render-research-navigation.py
```

Regenerate `mathematics/claims/index.md`, `mathematics/tasks/index.md` and `mathematics/strategies/index.md` from the eligible local declarations.
The script reads C/T entrances and fixed history, Task participation and S routes, selected review declarations and applicable S/L feedback.
When rendering strategies it checks the actual declared parent route and unique anchor, duplicate parent fields, self-parenting and cycles.
An unselected Claim, an unacquired original decision and a missing review declaration retain their own visible states.
Navigation preserves exact declared roles, physical inputs, scopes and native J locators without reading J payloads.
Run after source edits settle.
The renderer writes only changed indexes under the short repository lock and reports the paths updated.
Use `--wait SECONDS` to limit the time waiting for the lock.

## Check selected files

```text
python scripts/check.py
python scripts/check.py mathematics/claims/Alice_C_F0001_v1.md
```

With no paths, the checker reads canonical Markdown under `mathematics/` and `repository/` and validates JSON under `repository/`.
Directory scans check Markdown and validate JSON only under `repository/`.
The canonical J entrance is `<J>/readme.md`.
Scans skip native J payloads, including nested readmes and JSON.
Root directory scans skip local PDFs, generated outputs, `.tmp/`, `profiles/` and protected locations including `.local/`.
With explicit file paths, it checks the selected files and the local targets of their applicable declarations.
Explicit selection of a file under `.local/` is rejected as a protected path.
An explicitly selected JSON file is parsed as one object.
The checker reads working files, so materialize any selected index or commit with native Git before using it on that revision.
It checks canonical names and author or origin registration, Current selector and decision syntax, supported R tables, declared inputs and target or anchor availability within its local scope.
Its Current selector checks include declared family and version bounds, and its S and T checks include supported declared parent targets and Task-coordination syntax.
It checks fixed-source URI syntax, private or protected links in public Markdown and declared targets outside generated outputs.
It reads declared Markdown targets without inspecting native J payloads or querying source holdings.
It ignores ordinary prose links except for protected paths.
The agent verifies internal JSON fields and matching provenance, the family and version scope of statement and contract relations, finding ownership and actual joint Task targets.
The agent determines mathematical correctness, authority and review sufficiency. [Enforcement boundary](../framework/material-format.md#explicit-checks-during-construction)
The JSON result contains `checked` and `errors`.
Exit 0 means no errors, exit 1 means checks found defects and exit 2 means invalid invocation or unusable repository configuration.
Inspect actual mathematics, scope and evidence under the [agent/tool responsibility](../framework/rules/workflow.md#agent-and-tool-responsibilities).

## Official framework version check

```text
python scripts/version-check.py
python scripts/version-check.py --force
python scripts/version-check.py --offline
python scripts/version-check.py --notified VERSION
```

Use the [official metadata rule](../framework/versioning.md#official-version-check) and honor `framework_update_check: false` in the repository configuration.
The command makes a bounded public HTTPS request when needed and reuses a valid same-day UTC result unless forced.
The cache keeps `last_attempt_on`, `result`, `latest_version` and `notified_version`.
The result also reports the installed version, official repository, status and whether a reminder is due.
Use `--notified` after presenting a newer available version to the human.
It updates that field while preserving the other three.
This metadata check is separate from selecting and installing an authorized upgrade.

## Rename a citation key

```text
python scripts/rename-source-key.py --old Old26 --new New26
python scripts/rename-source-key.py --old Old26 --new New26 --apply
python scripts/rename-source-key.py --old Old26 --new New26 --apply --rename-pdf
```

Establish the work identity and canonical key under the [literature rule](../framework/rules/literature.md#coordinated-key-renaming).
The default reports affected files and moves, matching local PDF entries, excluded provenance occurrences and bare-key candidates without writing.
The tool updates selected bibliography keys and single-key cross-references, TeX citation lists, local Markdown links and explicit U anchors, U family bounds and relevant U and contents paths.
The text scan for edits and bare-key reports covers `.md`, `.tex` and `references.bib` under `mathematics/`, root `*.md` and Markdown under `repository/`, including its subdirectories.
Under `mathematics/`, it includes J group `readme.md` entrances and skips native J files, `outputs/`, `build/`, `figure/` and `mathematics/literature/pdf/`.
The scan and its reports omit `profiles/` (including `profiles/<author>/writing/`), native J scripts and data, and `.local/`.
Inspect and update affected references in those files directly within the applicable author and document authority.
`--apply` writes under `repository/.lock` with case-insensitive collision checks and atomic replacement of edited files.
Use `--wait` to limit lock waiting.
`--rename-pdf` includes matching local originals in the planned moves, with containment checks on the logical source entrance and selected groups.
Review the reported prose and provenance hits and confirm the active citations and references, including selected original names.
The tool reports matching `source_material:` values, `acme-source://` URIs and `intake/` JSON lines as excluded provenance occurrences without editing them.


## Bind a Git checkout

Register the actual human in `repository/people.json` and use native Git in the intended checkout.
Before enabling worktree configuration in a repository with explicit `core.worktree` or `core.bare=true`, preserve their main-worktree scope under the [checkout rule](../framework/rules/identity.md#checkout-binding-and-personal-operators).

```text
git config extensions.worktreeConfig true
git config --worktree research.actor Alice
git config --worktree --get research.actor
```

Use the human's canonical key and verify the effective Git author separately when committing.
