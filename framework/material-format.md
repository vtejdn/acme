# Material-owned input format

This document specifies the material-owned input and acquisition format.
The reader and explicit material authoring commands use the responsible materials, fixed decisions and recorded evidence without a C/T JSON record resolver.

Use the [agent/tool responsibility](rules/workflow.md#agent-and-tool-responsibilities) for content, home, review and authority judgments.
Commands are optional writers and scoped factual checks of supplied inputs, not semantic preservation gates.

## Machine-readable declarations

Current selectors, decision relationships, Inputs references and review target fields use simple single-line `[Plain label](canonical/path.md#anchor)` links.
Use ordinary text labels and necessary URL encoding in exact targets, with applicable explicit acme-source locators supported.
Keep images, optional titles, multiline labels and richer explanations in suitable free prose; they supply no additional machine-read input or finding.
The agent adapts actually needed old fields proportionately, preserving their meaning, actual scope and fixed evidence without normalizing the whole library.

Designated input headings and table headers, separators and rows must be actual Markdown structures outside examples.
Table headers and delimiter rows must occupy adjacent eligible physical lines; data rows belong to that same uninterrupted pipe-table block.
A blank line, prose, heading or other non-row structure ends the block, so a later orphan row supplies no field, relationship or binding to it.
Recognize complete table structure before decoding cells, and apply an explicit finding selection before decoding unrelated data rows within it.
An isolated pipe-starting orphan or explanatory fragment supplies no declaration, regardless of whether it has a closing pipe.
Complete C/T field and relation tables can be separate blocks with ordinary spacing or explanation between them.
Sites requiring one table reject competing complete tables rather than merging them; missing required declarations retain their ordinary errors.
Fenced or indented examples and line-start backtick, comment and bounded HTML literal containers supply no declarations at their block positions.
Use those existing block containers for examples of declaration headings or tables.
Unselected prose, including quoted link titles, supplies no inline state to a later declaration.
Inline code and comments in an actual contiguous table block or explicitly selected Current field are interpreted only within that responsible content.
A real section heading does not make an enclosed example table authoritative.
Examples may remain as explanation without a cleanup or file-level rejection requirement.

Interpret those markers within their containing region.
A raw HTML block ends the preceding paragraph, so a backtick outside it cannot pair with one inside; fences, backticks and comment-like text inside the block cannot alter Markdown after its closing boundary.
Conversely, an HTML opener inside genuine code or a comment remains literal.
The bounded reader follows these [HTML block boundaries](https://spec.commonmark.org/0.31.2/#html-blocks) without adding a general HTML renderer.
Structural masks and semantic cell decoding derive from the same original source spans, before comments are removed.

This shared boundary applies to C/T decision histories, Review bindings and Review relationships, route and feedback associations, imported judgment tables and bibliography tables used for source-key maintenance.
Once real table delimiters are identified, cells retain their visible inline code and mathematical content, escaped pipes and meaningful whitespace; invisible HTML comments do not become scope text.
Offset-based binding lookup uses the same semantic row under LF or CRLF.
Responsible section reading accepts LF and CRLF in the actual source, retaining the original text, line counts and offsets for the selected operation.
Exact anchors use eligible heading lines or complete standalone `<a id="anchor"></a>` declarations outside block examples.
An unfinished opening or closing tag, or a fragment sharing its line with other prose, supplies no explicit anchor.
Inline heading contents are interpreted only on that heading line, preserving code text in its slug without importing preceding prose state.

Example-only bindings cannot cover a new accepting decision, and an example-only independent-review label cannot establish independence.
Missing required coverage identifies the selected finding.
Authoring, explicit material reading, intake and onward transfer read the same declarations, without adding acquisition or inventing historical bindings.
Existing physical material and acquisition evidence remain unchanged.

## Identity and author header

Local fixed C/T/R/L materials use `Author_Kind_F0001_v1.md`.
The author chooses the line letter.
Serial numbers have at least four digits and grow numerically: F9999, F10000, F10001.
Each author/origin/kind/line owns its own counter.
A Task-derived address inherits the selected Task's letter, not its digits.
Externally acquired C/T/R/L/J use explicitly chosen receiving classification, research line, family serial and physical version; original classification, line, family and version remain in provenance.

Rolling S and mutable D omit the version suffix.
D is a working address stable during current use and reusable after retirement, once useful content is fixed and actual consumers repaired.
A reused D inherits no earlier statement, scope, review or authority.
Keep fixed C/T/R/L/J and continuing S identities and stable rolling U positions unavailable for unrelated reuse, subject to the [released local Task exception](rules/tasks.md#task-number-reuse).
Every J computation has a numbered directory whose `readme.md` and native children share its identity.
Do not allocate a new identity to a computation's output file.

The leading header contains scalar author and applicable provenance fields only:

```yaml
---
author: Alice
---
```

An externally acquired original additionally carries receiving `source_repository` and, for one original document, exact original `source_material`, separately from immediate transport.
Its filename uses receiving authorN_repoN for C/T/R/L/J; U keeps its dedicated original-author/unit placement.
The local kind, line, serial and physical version describe prepared receiving content and need not equal the source identity.
When external intake combines one author's units, omit a false sole source_material and retain all distinct source/local unit accounts in the existing intake operation.
The scalar author field occurs exactly once; lists and joint-author identities are invalid.
Framework management fields, including framework, are not material-header inputs; the [content and adaptation rule](rules/records.md#receiving-and-adapting-selected-content) preserves actual authors, sources and necessary evidence instead.
The human registry remains the authority for registered author spelling.

Read material kind, line, serial and version from the path and the title from its single main heading.
Do not copy them into metadata.
Rolling source units use the [source-key identity below](#fixed-source-unit-inputs); definitions retain their separate naming boundary.

### Acquired receiving inputs in local revisions

A lawful same-human local C/T/R/L revision retains its external identity and source header while identifying the actual acquired receiving input under the [record rule](rules/records.md#acquired-inputs-and-local-revisions).
For C/T/R/L alike, use the physical revision's own ordinary `## Inputs` section containing an explicit Markdown link to the actual earlier fixed receiving input in the same family, any necessary anchor and prose explaining its adopted scope.
Begin an input line, optionally a list item, with its simple target link.
The agent explains the actual retained input, additions and use limits after that reference in ordinary sentences, continuing into further lines or paragraphs as needed.
The bounded reader returns only path and anchor for explicitly selected earlier receiving versions in the same family; other prose, examples and decorations supply no revision input.
A link caption is navigation text, and the tool neither reports it as scope nor extracts or certifies the adopted-scope explanation.
Repeated references to the same exact locator may share one returned input row; the agent retains their distinct actual uses and limitations in the material.
The current C/T selector chooses a decision independently of those physical input facts; changing it neither replaces nor removes the revision's Inputs.
Support/dependency relations keep the selected decision's actual mathematical adoption and review obligations; an Inputs reference alone adds no selected support, review coverage or source verdict.
The designated input's source_repository and source_material must match the retained revision header exactly; matching family membership does not choose an input or permit a different original source version.
For example, an L revision may state:

```markdown
## Inputs

[Acquired input](author1_repo1_L_A0001_v1.md#retained-argument) supplies the retained argument; the additional argument below belongs to this local revision.
```

These are ordinary mathematical input references that the existing readers may interpret mechanically, rather than a revision registry, copy marker or intake-specific payload required by downstream readers.
A link outside the physical revision's Inputs section does not select an acquired input, and readers do not choose one from decisions, family order or surviving versions.
Existing acquisition facts remain about the acquired input, separately from the current local revision and its added content or review obligations.
No Inputs declaration is required merely for an unrelated local original or an actually acquired target already supported by its real operation.

### Material family allocation state

`repository/config.json` contains one compact `material_next` object of positive next unissued integers under the [allocation rule](rules/identity.md#allocation-and-concurrency).
A local C/T/R/L/J or continuing S key is `Author_Kind_Line`, such as `Alice_C_F`; a received C/T/R/L/J key is `authorN_repoN_Kind_Line`, such as `author3_repo2_R_G`.
These components identify the actual registered receiving author, original-repository correspondence, material kind and research line, not the immediate transport repository or source serial.
A U key is `U/SourceKey/Author`, such as `U/Src26/Alice`, with a necessary origin prefix included in the author namespace, for example `U/Src26/Bob_repo1`.
Each source/author namespace starts at 001 independently; Alice_U001.md and Bob_U001.md may coexist without consuming each other's numbers or sharing an allocation bound.
D has no permanent entry because its retired working address can be reused after retention and consumer repair.

For example, `{"material_next": {"Alice_C_F": 8, "author3_repo2_R_G": 12, "U/Src26/Alice": 4}}` records only the next unissued positions in those illustrative namespaces.
The official blank starting repository uses `"material_next": {}`; copying an existing research repository preserves its actual issued-number bounds.
Initialize an existing affected namespace from an agent-confirmed used-number upper bound before its first relevant allocation or retirement; surviving filenames alone cannot establish that no higher number was previously issued.
Issue or explicitly install a fresh position under the existing short mutation lock and advance its bound without decreasing it after deletion or failure.
The agent can directly author a new Task `v1` at an explicitly selected [confirmed released number](rules/tasks.md#task-number-reuse) below that bound.
Preserve the existing `material_next` value for this reuse, and continue ordinary allocation from that bound.
A fresh receiving number below that bound is unavailable even when its path is empty; gaps are acceptable.
An already established original family retains its receiving number across later physical versions, and an ordinary next vN revision allocates no new family.
Direct authoring maintains the same state; no per-retirement row, issue date, stub, history reconstruction or migration registry is introduced.

<a id="fixed-source-unit-inputs"></a>
## Rolling source-unit inputs

A local U uses mathematics/audits/literature/SourceKey/Author_U001.md, and an acquired original uses Author_repoN_U001.md with its necessary source distinction.
U has no physical _vN, current pointer or version inventory; other kinds retain their applicable fixed-version contracts.
Numbers have at least three digits and grow independently within each source/author namespace under the allocation state above.
The full path identifies the source key, human author, necessary original-source distinction and number; SourceKey-U001 alone is not unique across authors.
Each file owns its lowercase sourcekey-u001 anchor, so different authors' files may use equal file-local anchors.
General material creation does not allocate U; ordinary authoring, import and intake maintain the actual selected author namespace and nonregressing bound.

Keep one scalar author and applicable original-source header as above.
An acquired source_material is the exact original path, including a genuine old source suffix when present; it is provenance, not a second local naming contract or a legacy U reader.
The actual original author and necessary source correspondence remain true; the receiving source key and number can differ without changing the original facts.
Keep source repository, fixed source revision, path, author, obtained scope and receiving correspondence once in the existing intake operation.
A later selected update may replace the same current U under explicit original correspondence and exact expected receiving text, preserving earlier operations as facts about their actual acquired scope.
No U snapshot history is created.

The body owns precise source mathematics, hypotheses, definitions, conventions, adaptations, actual inspected edition/passages and true checking limits.
Link an explicit still-applicable edition explanation in the source README, preserving a previously used edition when another author or current link changes.
Use ordinary meaningful prose without a mandatory Source and inspection table, enumerated coverage state or tool-derived inspection summary.
Show/check/discovery expose the actual current unit and full author/path identity, without certifying mathematical sufficiency, inspection truth or original possession.
A C/T support or dependency may select the exact U file and unit anchor, with its precise external statement, hypotheses, edition and adopted range established by the consuming argument.
U is neither a C/T argument nor an adopted R review, and its current whole body does not freeze historical review inputs.
Maintain affected downstream references together; a pure locator repair creates no new version, decision, date or review and may be shared maintenance under actual authority.

references.bib owns canonical bibliographic facts; source README may contain concise author-specific original links, editions, page correspondences and useful limitations, without an account, required field set or empty author section.
The author is responsible for cross-machine validity of their links, with authorized agent assistance and private setup at its existing home.
Simple source retention creates no U, per-file registration or source-note obligation.
There is no literature registry, holding/Artifact/Resource account, fingerprint or daily availability check.
Logical original navigation checks its lexical/path boundary without mount resolution, existence, byte or native-anchor access.

Actual personal import and external intake complete necessary selected original preparation to reuse, acquisition or a truthful failed result before delivery and report failure directly to the human under the [literature rule](rules/literature.md#acquisition-before-u-reception).
The agent determines the scope and sufficient outcome; the optional helpers neither fetch originals nor require a confirmation field or receipt.
Same-repository reuse and pure upgrade organization prepare an original only when further source reading is actually necessary.
Useful incoming U may be retained with real limitations after failed acquisition, without transferred authorship, invented inspection or an availability assertion.
Authored-material intake carries no sender-private originals or local source accounts.

## Claim and Task decisions

A C file may omit `## Current assessment` or have one actually empty section, meaning no selected assessment; a nonempty section contains exactly one Markdown link to a lawful decision in its own family.
Validate the form of retained decision declarations even when no decision is selected.
Duplicate sections and malformed nonempty selectors are errors.
Check the actual files, exact versions, anchors and applicable review bindings for evidence required by the write, adoption or explicit verification.
Use the current decision or the decisions explicitly selected for the operation, including any genuinely new decisions the operation makes.
Follow only the findings those decisions select and validate their declared relationships and bindings at the operation's scope.
A T file instead uses `## Current decision`.
A decision may be in an older fixed material version.
An unacquired acme-source Current selector on received C/T first checks its original repository, exact author/kind/line/number family and original version order against source_material or existing explicit acquisition facts.
Current requires a nonempty decision anchor, including for a source decision whose body has not been acquired; a whole-file URI or a URI ending in an empty # cannot select a decision.
The original owner version, rather than the receiving vN, bounds that selection; missing owner facts or an identity/version mismatch is a selection error.
After those checks, an unacquired decision retains its exact locator and unknown status without claiming its body or anchor was verified.
Ordinary local C/T selects an available local decision, and the authoring interface retains its existing local-locator scope.
The highest numeric main-material version is the family entrance; it does not automatically select the newest proof, review or assessment.
An alternative draft or an index row does not choose a decision.

Claims store their own decisions under `## Assessment history`; Tasks use `## Lifecycle and completion`.
Each decision starts with `### Decision <stable-key>`, giving the anchor `decision-<stable-key>`.
Use a field table and an optional relation table, for example:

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
| statement | [Statement](#statement) | Exact statement and hypotheses above. |
```

Required fields are `date` and `status`.
Genuinely made new C/T decisions use their actual UTC minute timestamp `YYYY-MM-DDTHH:MM` under the [new-record timestamp rule](rules/workflow.md#new-record-timestamps), as illustrated above.
A year, month or date alone, a value with `Z`, a numeric offset, seconds or fractions is invalid for those new decisions.
Historical reading and genuine reselection of an existing decision retain genuinely known calendar precision; existing necessary full timestamps are normalized to UTC minutes under the [timestamp rule](rules/workflow.md#new-record-timestamps), and a new decision about older mathematics has its own current UTC minute time.
For C, `reason` and `authority` are optional when applicable; for T, both are required with their actual meaning.
Role labels are ordinary title or prose maintenance under the [Claim label rule](rules/claims.md#claim-role), outside the decision fields.
Both role and the retired aggregate review-status are unsupported decision fields.
Claim statuses are `open`, `proved` and `refuted`, with their sole definitions in the [Claim status rule](rules/claims.md#separate-assessment-fields).
The same current state and field contract applies to source and unselected decisions; necessary old assessment wording remains ordinary source facts, without a second machine enumeration or automatic conversion.
Task statuses retain proposed, active, paused, blocked, completed and retired.

Relations are `statement`, `contract`, `argument`, `support`, `dependency` and `review`, each with one exact Markdown locator and a nonempty applicability scope.
Repeat relation rows for multiple actual inputs.
A Claim decision has one selected statement; a Task decision has one contract, both in that same material family and no later than the owning version.
An original statement/contract locator compares versions against the actual source_material owner in original coordinates; a receiving locator compares against its receiving owner, without substituting the local version when original owner facts are missing.
Imported selections also match the decision owner's registered original repoN and exact source family; a matching display name alone establishes no identity.
An accepted Claim selects an argument and applicable review evidence; genuinely new local formal review adoption uses fixed R findings.
Genuine [existing-decision reselection](rules/records.md#existing-and-newly-made-mathematical-decisions) retains its actual historical evidence, including exact L evidence, with current field and reference checks.
Necessary historical exact L evidence and imported source bindings remain readable at their actual scopes without automatic remapping or new local adoption.
A completed Task selects its applicable review and actual support/dependencies; a review's mere existence does not complete it.
Preserve unresolved hypotheses and review limits in the named decision and the responsible mathematical sections.

A C `argument` relation selects actual reasoning in this or another applicable fixed C, including when resolving an original-source locator.
An L proof cannot be hidden behind a C redirect or relabeled support/dependency.
Fixed support and dependency relations cannot select mutable D or rolling S material.
Link the actual fixed mathematical evidence instead; method and route associations retain their separate navigation role.

An open proofless Claim requires neither an argument nor an invented Proof section.
A different author's fixed C argument can be adopted by exact locator; that does not change the argument's author or create a duplicate Claim.
The review remains separately selected.
R owns its actual checking relationship and conclusion, while C/T owns its adoption and applicability.

Only tables in the designated decision history and the designated selector are machine inputs.
Unrestricted mathematical prose, examples in code fences, PASS text and filenames do not assert acceptance.
Duplicate selectors, missing required selectors, malformed nonempty selectors, unknown fields, missing necessary anchors and cross-family selections fail.
Keep mathematical exposition outside the small decision tables.
Decision and navigation tables share escaped-pipe handling, including Scope cells such as `$\|x\|<1$`.
Necessary anchors are read outside code blocks, code spans and comments; ATX headings may have zero to three leading spaces.
Every required selected anchor identifies exactly one occurrence; repeated explicit declarations or a heading/explicit-anchor collision are ambiguous.

## Authoring and selecting material

### Preserved historical gaps

Some old mathematics has no recorded assessment or adequate proof/review selection.
Preserve those facts, fixed originals and necessary limitations without supplying later evidence retroactively.
Current C parsing, creation, revision, source reading and navigation use the single Current assessment and Decision contract above, independently of the new_decisions selection.
Historical material, Historical assessments and historical-assessment-key have no special machine meaning; the same words may remain ordinary prose, quotations or examples.
An actual selected locator must still identify a real decision, rather than an ordinary historical heading.
When selected old content does not meet the current contract, the agent [reads and adapts it within existing authority](agent-actions.md#scope-and-instruction-handling), retaining necessary mathematics, genuine historical precision, source facts and gaps without rewriting fixed sources or upgrading the source repository.
Any genuinely new assessment records the actual present decision and its evidence; an important unresolved key Claim uses a truthful open decision, while a C without a recoverable or actually chosen assessment remains unselected without a historical-reading mode.

### Explicit material writes

The optional `material.py create` allocates the next numeric address for the bound human author and chosen line.
Supply a complete Markdown document, including its author header, from `--file PATH` or standard input with `--file -`.
An explicit `--line F` selects that series.
`--task mathematics/tasks/Alice_T_F0001_v1.md` verifies the Task identity, type and applicable coordination declarations and inherits its line letter.
Creating S requires an ordinary Task.
The creation context selects those Task facts, and the new material's explicit declarations identify any mathematical inputs it uses.
The agent prepares the body's actual associations under the [common preparation-input responsibility](rules/workflow.md#prepared-work-and-input-applicability).
Omitting both `--task` and `--line` uses A for new local material, with independent counters by author, kind and line.
C/T/R/L creation starts at physical v1, while S/D and a J directory use their adopted stable addresses.
New C/T/R/L/J and continuing S families use the current `material_next` bound; this operation does not infer an unissued number from surviving filenames, while D retains its reusable-address rule.
No C/T record or snapshot is written.
Human registration, worktree identity and the existing write lock continue to apply.

```text
python scripts/material.py create --kind C --line F --file claim-input.md
python scripts/material.py revise mathematics/claims/Alice_C_F0001_v1.md --expect mathematics/claims/Alice_C_F0001_v1.md#decision-initial --file revised-claim.md
python scripts/material.py append-decision mathematics/claims/Alice_C_F0001_v2.md --expect mathematics/claims/Alice_C_F0001_v2.md#decision-initial --candidate --file candidate-decision.md
python scripts/material.py select mathematics/claims/Alice_C_F0001_v2.md --expect mathematics/claims/Alice_C_F0001_v2.md#decision-initial --decision mathematics/claims/Alice_C_F0001_v2.md#decision-reviewed
```

`revise` creates the next actual fixed C/T/R/L material version and preserves the old file.
A new T version contains an explicit local decision bound to its actual contract; C follows the same nullable assessment contract on creation, revision, reading and receipt, and no carried-over acceptance silently approves changed mathematics.
`append-decision` takes one new `### Decision key` block.
It selects that decision unless `--candidate` is given.
`select` changes only the designated current selector and may adopt an exact older decision in the same family, preserving that decision's original evidence and scope.
Apply the common [existing-decision boundary](rules/records.md#existing-and-newly-made-mathematical-decisions): the agent judges new mathematical acts from content rather than file or anchor addition.
Create/revise optionally accept repeated --new-decision ANCHOR to check explicitly selected actual new dates and acceptance bindings; append-decision explicitly makes its supplied new decision.
Preserve existing decision precision and review scope in actual material work and delivery, without retrospective bindings, an import marker or a history mechanism.

C/T revision, append and select require an explicit current expectation.
With a selected decision, `--expect PATH#anchor` compares only that decision's full locator, which may point to an older physical version.
Use the anchorless `--expect PATH` only to assert that a C is unselected, with the path matching the operated material.
The Python interface uses explicit expected_current=None for unselected C, distinct from omitting the argument.
An initial append/select can establish a missing Current section; a candidate append does not select itself, and --decision still names a real decision rather than clearing a selector.
The command reads the material, checks the locator and current main, and publishes under the same short write lock.
It rejects a missing or mismatched expectation before writing.
Prepared declarations, associations and decisions follow the [common preparation-input responsibility](rules/workflow.md#prepared-work-and-input-applicability), including when the expected locator matches.
Candidate appends read the fresh history even when the selector is unchanged, retaining all earlier decisions.
An append checks the new decision's inputs, including for a candidate.
A reselection checks the chosen decision's inputs and its applicable declared review bindings.
The writer preserves unchanged historical paths and scopes as declarations and resolves their evidence when the actual operation requires it.
The command does not retry a supplied mathematical decision against a different predecessor.
The writer's latest-main restriction applies to creating new research versions and actual current-adoption operations; ordinary maintenance or pure logical repair of current or retained older materials uses ordinary authorized editing under the [repair/version boundary](rules/records.md#in-place-maintenance-and-logical-repair).
Local authors must match the actual operator; an external author representation requires explicit adopted local_human correspondence at its existing person record.
Another human's correction belongs in that human's own material with exact references, including when a proposed body edit is described as administrative.
Initial intake adaptation retains necessary mathematics and truthful author/source facts rather than source-byte equality.
Stable local S/D and J children remain ordinary owned edits, not artificial fixed publications.
Direct mathematical inputs must have a valid author/origin header.
A tracked J child uses its program group's `readme.md` header, without a separate material identity or repeated header.
New or changed C/T decision inputs and R/L review bindings use exact retained inputs or the fixed J material that supplies the generation and verification basis.
The optional writers reject new or changed formal selections under `mathematics/computations/outputs/`.
For a newly made or changed decision, the writer applies this location check to required inputs bound by the exact findings it uses.
Use generated paths as code in the J README with the commands that produce and verify them.
An explicit local read of generated data retains its actual generation and inspection scope, separate from the J program's authorship and Git revision.

## Review bindings for new accepted decisions

A new proof acceptance in C or completed T decision must select R findings that explicitly cover its exact accepted inputs.
Every actually selected finding also needs its own matching explicit allowed [relationship row](#finding-level-review-relationships); a missing row cannot fall back to `unknown`.
Put these declarations in the selected fixed review material, in addition to the actual review findings and limitations:

```markdown
## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | self-reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Alice_C_F0001_v1.md#statement) | Exact hypotheses and conclusion checked. |
| [Finding](#finding) | [Argument](../../claims/Alice_C_F0001_v1.md#argument) | Exact argument checked under those hypotheses. |
```

Each `Review` locator belongs to that same fixed R material.
Only the rows for the actually selected finding count; another finding in the file cannot lend its coverage.
Use its actual `self-reviewed`, `independently reviewed` or permitted historical/source `unknown` relationship, rather than copying the illustrative self-review value.
An explicit permitted `unknown` is distinguishable from omission; the structural rule neither requires all findings to be independent nor certifies mathematical sufficiency.
Targets match exact physical paths and anchors.
Prepared formal R bindings follow the [common preparation-input responsibility](rules/workflow.md#prepared-work-and-input-applicability) at their actual inspected inputs and scope.
Each Target cell names exactly one explicit material locator; repeat the Review locator in separate rows when one finding checks several targets, retaining their actual joint scope and limitations.
When a finding inspects a particular native file, retain the object at its fixed input home and bind the finding to that exact file.
Composite Target cells are unsupported in R/L reading, comparison, revision, receiving and navigation, including same-anchor findings; unselected findings remain outside an explicitly selected operation's scope.
Retaining an external identity or source header does not make a local revision the earlier acquired physical target.
An explicitly recorded acquisition correspondence applies only at its actual original and receiving scope; it supplies neither coverage of local additions nor equivalence of proofs.
A new accepted C requires coverage of its statement and argument; a newly completed T requires coverage of its contract and every declared support/dependency.
A changed draft, contract, support or proof therefore cannot reuse a binding to an older input.
These are the review author's declared applicability boundaries, not a machine proof verdict or an inference from PASS text.

Existing historical decisions retain their actual historical evidence.
Reading or explicitly reselecting them does not invent retrospective binding tables or claim a new review.
An old fixed review lacking these bindings or a relationship declaration remains readable with that limitation; a genuinely new acceptance needs both explicit applicable declarations for its selected findings.
Do not modify someone else's review to manufacture that evidence.

[Ordinary Claim labels](rules/claims.md#claim-role) use title or prose edits while leaving the selector, decision history and exact evidence relations unchanged.
They require no decision append, timestamp, evidence read or comparison exemption, and do not upgrade a historical review or exempt an actual status/input change.
Removing only the retired field from a current decision similarly preserves its assessment and exact relations/scopes without a new decision, mathematical version or backfilled bindings; first preserve necessary objections and limitations at their actual homes.

The agent reads actual changes to fixed R/L and retains the performed finding, inspected target version/anchor, declared scope and limits.
A genuinely distinct inspection needing separate retention uses the appropriate same-topic physical version, with its real date and limits; a successful necessary logical recheck may maintain the same R under the [rolling repair rule](rules/proof-audits.md#rolling-review-repair), with consuming decisions handled only when actual adoption changes.
Newly authored or actually revised formal findings declare their own explicit relationships at the actual new or revised finding scope, without requiring unchanged older findings in that file to be backfilled.
Same-object path maintenance may repair locators; adopting different mathematics requires judgment of its actual review applicability.
Tools check explicit input/target sets, fields and required references and expose differences; they do not infer scope preservation, equivalent relocations or review transfer.
Historical prose-only reviews stay readable without fabricated binding tables.

An R finding is explicitly selected by path, anchor and scope without a mandatory C or other target-kind whitelist.
The agent selects necessary actual targets, support and dependencies or adequate reuse, including T-only and J-only findings.
An already-local target uses explicit correspondence; a target being prepared is checked with the actual resulting receiving material without requiring either file to be published first or a dedicated batch interface.
C selection does not acquire R automatically.
The agent judges different-revision correspondence and writes the applicable receiving references; optional helpers may apply explicit local mappings and reuse exact original provenance without comparing normalized prose.
L remains a direct entry point for historical accounts and eligible selected scopes; an actual independent old finding needs prepared receiving R with its true scope and limitations under the [selected-L boundary](rules/intake.md#selected-legacy-findings).
Retain original checking relationships and exact acquired inputs; other targets remain explicit original locators.
No acquired finding creates a recipient judgment or grants coverage outside its actual scope.

## Other material families

S owns its explicit Task associations and any route disposition/priority; navigation derives the reverse view.
R retains exact targets, original inspection date, checking relationship, findings and limits.
D/L contain their actual mathematics, and J uses the concise computation README.
They do not acquire a generic assessment lifecycle or C/T-style tables merely to have an address.

A J README or authored native Markdown may retain concise inspection facts under the [computation rule](rules/computations.md).
An optional `## Inspection summary` heading is ordinary prose, with no dedicated schema or protected semantic region.
Valid J maintenance and coherent reproducible-output cleanup add no generic change reminder in any selected Git view.
Apply the [common maintenance boundary](rules/records.md#substantive-material-retention); tools do not classify mathematical equivalence, lock summary prose or require acknowledgment.
Structural success is not mathematical review.
Keep useful facts in existing responsible materials and repair actual references when condensing or relocating reports.
Generated output and bulk tables follow their actual reproduction and retention duties.
Keep disposable logs and checkpoints with generated output and preserve necessary continuation state in fixed inputs before relying on it.
Concrete identity/reference errors and separately fixed C/L/R mathematics and review bindings keep their existing checks.

## Explicit checks during construction

`material.py show/check/discover/indexes/routes` read the selected material and its direct interfaces.
Kind-specific discovery strictly checks only that kind; authoring checks the chosen sequence or family and actual selected Strategy ancestors or Task/E family.
Malformed address candidates in that namespace remain errors, while unrelated namespaces do not become prerequisites.
Explicit whole-material discovery and full-navigation regeneration retain their complete requested scope.
Source-assessed status remains attributed to its original author and exact acquired scope.
A missing unacquired original is an explicit source locator.
An explicitly checked required local input must be available.
Ordinary display and navigation read their necessary C/T selectors, decisions, material identities, R finding anchors, relationships, bindings and source or entrance metadata.
They identify declared native J targets from their group addresses and leave payload access to an actual evidence check.
Navigation preserves each declared path, physical version, fragment and Scope, with native locators shown as code and optional links to the actual J entrance.
Actual input reading, reproduction, adoption and material writing retain strict required-input checks.
Protected targets, malformed bindings, nonempty broken selectors, missing selected decisions or findings, and invalid metadata anchors remain errors.
Navigation does not catch and ignore all missing files, drop rows, remove bindings, infer a new availability state or observe payloads that supply no navigation fact; actual declaration/identity/entrance changes still invalidate stale publication.
Explicit field, reference and source readers use the actual chosen files or Git view, without local holding enrichment or private-source byte checks outside their stated scope.
Public U display exposes its actual current text and necessary acquisition provenance, without a machine-derived inspection summary or original-availability notices.
Optional [local source checks](rules/literature.md#selected-source-checks) inspect only explicitly chosen physical originals, without a registry, routine availability query or shared-material enrichment.
See [commands](../scripts/readme.md) and [operation-level checks](rules/identity.md#explicit-material-checks).

## Route and feedback tables

The navigation foundation reads S's optional `## Task associations` table with columns `Task | Scope`, and `## Route` with `Field | Value` rows for `disposition` and `priority`, plus an optional `parent` row containing exactly one Markdown link to a writable local S and its existing stable anchor.
A root omits the row.
Reject duplicate parents, self-parenting, cycles, wrong kinds, ambiguous identities and unresolved local anchors.
Parent rows obey the same literal-region mask as the other declarations.
Exact Task versions/anchors are retained.
No association is inferred from matching research lines or serials.
Task families are local; conflicting selected source bindings fail before the requested view is returned.
S/L may contain `## Feedback and lineage` with `Relation | Source | Scope`, using `feedback` or `predecessor` and the exact source formulation.
Generated reverse discovery identifies the contributing author and scope; it does not alter source content, disposition or endorsement.
A predecessor identifies the historical formulation actually used; it is not the previous edit of the same S and does not require per-edit captures.

A child owns its one current parent; historical predecessor and source-selection predecessor relations keep their distinct meanings.
Bounded route rendering shows an omitted parent as external context and only derives children in the supplied scope.
A cross-Task child remains visible under each explicit Task association with its primary organization.
No parent or child disposition, Task lifecycle or execution authorization is computed from the hierarchy.

## Current execution boundary

An ordinary individual local Task actually selected for execution uses its stable local `execution/Author_E_F0001.md`; a joint coordination T has no E.
Execution state is persistent, ignored by Git and excluded from framework copying; Task lifecycle and E state are independent.
The flat E address is distinct from on-demand local runtime notes under `execution/runtime/`; those notes have no E fields, Task identity or selected-E validation role under the [execution rule](rules/execution.md#responsibility-and-version-boundary).
Its sole `Field`/`Value` table requires `task` with an exact Task decision and `state` in `not-running`, `running`, `stopped` or `ended`.
Optional `threshold_percent` records an actual absolute threshold.
An effective incremental arrangement may instead retain `baseline_percent`, `limit_percent` and `window`, with `account`/`bucket` only where needed to identify that allowance.
Concise ordinary prose states the actual still-effective conditions.
Do not retain events, duplicate author/family/UID headers, reading series or routine timestamps in E.
Task setup, ordinary import and general material checks create no E; actual selected execution prepares or reuses its stable boundary, defaulting to not-running without new authority or allowance.
Current E updates are agent-prepared exact edits; checking validates fields and locators without authenticating authority.

## Direct acquisition

Intake is an [agent-completed receiving action](agent-actions.md#acquire-material-from-another-research-repository): read each actually selected file or unit and necessary context/candidates, judge what to retain, reuse, copy and adapt under current receiving rules, write actual receiving material and required provenance, and inspect the result and necessary direct consumers.
Check selected mathematics, claimed status, real original authorship and sufficient fixed-source facts; retain exact content, useful failures and unresolved evidence rather than inferring correctness, equivalence or acceptance from a conforming declaration.
Sender versions, current-format support or missing framework metadata alone do not prevent adequate receiving preparation or require changing the sender; actual source, author, evidence and receiving-result obligations remain.
Ordinary file operations and existing registration/allocation mechanisms suffice; a dedicated command, prepared-text payload, mapping plan or uniform batch protocol is not a receiving prerequisite.
The resulting identities and provenance below remain required; command payloads and publication protocols apply only when choosing the optional intake helper.
An explicitly instructed [Task-rooted intake](rules/intake.md#task-rooted-mathematical-intake) uses the source Task as a reading/scope entrance, then selects the actual eligible mathematical units under these existing contracts.
It introduces no new material kind, plan field or operation schema.

### Local external identities and prepared correspondence

Local authors retain their registered readable names.
External C/T/R/L/J authors and repositories use this database's canonical `authorN` and `repoN` records, beginning at 1; the current repository has no number or self entry.
`repository/repositories.json` contains `{"next": 1, "repositories": []}` initially.
Each repository record has `id`, `name`, optional `url`, agent-supplied identification `facts` and its `authors` list.
`repository/intake-people.json` contains `{"next": 1, "people": []}` initially.
Each external person has `id`, `source_repositories`, qualified `names` rows such as `{"repository": "repo2", "name": "Alice"}` and identification `facts`.
An optional local_human names an explicitly adopted same-human correspondence to one canonical registered local person; identification facts explain that actual correspondence, and absent or conflicting correspondence grants no direct-revision permission.
The two association lists agree; registration changes both affected ends under the existing short lock, and issued numbers are never reused.
Each table's `next` is a positive integer greater than every issued number retained in that table and cannot decrease across a checked change.
Record IDs are unique canonical numbers; repository `name` and both record types' `facts` are nonempty strings, and an optional `url` is a string or null.
`authors` and `source_repositories` are lists of unique canonical references; each qualified `names` row has a registered `repository` from that person's source list and a nonempty original `name`.
A qualified source/name pair belongs to one adopted author correspondence, without duplicate rows.
Names, URLs and foreign numbers are identification facts, not automatic correspondence decisions.
Registration operations retain their table constraints; the agent selects necessary reference maintenance under the [identity rule](rules/identity.md#explicit-material-checks), without a consumer-coverage claim from table success.
Explicit reference checks read the chosen view's material headers, shared source locators and decoded intake fields; accepted scheme case and JSON escape spelling do not change their reference meaning.

The optional intake helper takes `--source-repository repoN` for the registered immediate sender and an explicit `--correspondence FILE` object.
Its `repositories` map translates only selected sender-local repository tokens to receiving `repoN` records.
Its `authors` rows name receiving `repository`, original source-local `name` and receiving `author`, for example `{"repository": "repo2", "name": "Alice", "author": "author3"}`.
For a selected C/T/R/L/J, `local.number` is the prepared receiving family serial; the receiving kind, research line and physical version may differ from the original facts retained in provenance.
A fresh installation respects and advances the actual receiving namespace's `material_next` bound; it cannot reuse an issued identity simply because the path is absent.
Repeated acquisitions and later physical versions reuse the established same-original receiving family rather than allocating another family number.
A known original returning to its own repository is declined using the explicit selected `returning_original: true` fact, without a self number or semantic detector.
U retains its dedicated author/key/unit filename and `unit` contract, without an external-author-number requirement.
For U, one receiving readable author name may represent an explicitly established single human whose original qualified repository/name spellings differ, using the existing correspondence.authors and person associations when needed.
Choose a confirmed readable name of that same person consistently in the receiving path/header/namespace and prepared target; preserve each original source.author_name unchanged rather than rewriting Robert to Bob.
The prepared author scalar from unit.text/unit.edits or common prepared text supplies that readable name, while existing local.source_repository may select its receiving namespace; these introduce no new input fields.
Known different persons sharing a name or conflicting declared correspondence must be refused, while sufficient same-human correspondence supports different names; name similarity, email, filename or equality alone proves no identity.
Ordinary U not needing alias correspondence gains no universal external-person registration or new alias table.

An operation's `transport.repository` and `source.repository` refer to receiving external repository records.
For C/T/R/L/J, `source.author` refers to the receiving external author; `source.author_name` retains the qualified original source-local name.
`source.path`, `revision` and `anchor` retain the original selected material scope, while `local.path` and `anchor` name the actual receiving material.
`files` pairs retain sender-local `source` and receiving `local` paths; earlier omitted J files keep their prior operation's original revision.
Each recorded local path is relative to its operation's repository and selected view, rather than necessarily naming the current host's physical object.
Fixed-Git record validation uses the selected identity, material and necessary file facts without current-worktree alias, reparse or availability checks; the historical J files list does not require every old input to remain available or be read.
An actually selected required fixed input still needs its allowed ordinary entry and blob, and actual local source, receiving and publication paths keep their physical and stale-input protections.
An acquired J pair may add `original: {repository, revision, path}` only when its original facts differ from the item's defaults, preserving each file's actual provenance through onward transfer.
Those facts must identify the same original J; an earlier file is not relabelled with a newer entrance or transport revision.
The original path stays safely within that original J group and may differ from both transport and receiving filenames.
Imported C/T/R/L/J headers contain receiving `author`, `source_repository` and a truthful single-origin `source_material` when applicable; combined units retain their distinct sources in the same operation.
No UID field or new identity registry is part of the contract.
The agent qualifies an actually used sender-local `acme-source://repoN/...` address through the true source/receiving repository correspondence before preparing its final use.
When correspondence remains unknown, retain necessary raw source context qualified by the known sender and fixed sending revision, without claiming a receiving locator.

### Selected objects


Select explicit C/U/L/J units, useful R findings, needed S/D mathematics for adaptation or a necessary joint T contract at a full fixed source commit.
No C-to-R or source-artifact expansion occurs.
R uses its actual finding anchor and retains actual targets and review limitations, with necessary references explicitly prepared or mapped.
An external T must be an actual necessary joint contract and has no E; another human's ordinary Task/E authority is excluded.
An ordinary source T read to guide collection stays outside the optional helper's installation selections; reading it does not broaden accepted T types or require a Task-crawling interface.
For callers choosing the [intake command](../scripts/readme.md#cross-repository-intake), save its JSON selection list containing `path`, `anchor` and `scope`; an assessed C keeps its exact decision anchor, an unselected C selects actual statement/argument scope without inventing a decision, and U uses its exact unit anchor.
The following selection fields, prepared-text inputs and publication protocol describe that optional interface rather than a compulsory receiving pipeline.
For a newly selected L finding, read its designated locator and declared relationship through the shared reader.
An actual independent historical finding needs complete prepared receiving R with its true targets, scope and limitations; leaving it in receiving L is refused before publication, without requiring a source-repository upgrade.
Whole historical L documents and unselected old declarations remain readable; a document selection does not implicitly select every finding or retrospectively invalidate old operation reads.
When competing acquisition records leave an onward file's original ambiguous, the selection may supply `acquisition: {"selected/sender/file": "intake/Human/existing-record.json"}` to choose its actual existing correspondence.
Only that concrete ambiguity needs a record choice; timestamps at any precision, unselected files and filename or UUID order cannot resolve it.
A U supplies `bibliography: {"existing_key": "KEY"}` or `{"new_work": true}` with optional `chosen_key`.
The local literature store is excluded from intake; bibliography and source inspection are copied without opening the sender's PDF, HTML, resources or registry.
The retired `source_artifacts`, `source_bibliography`, `holding`, per-U `source_updates` and operation-level `--source-updates`/API `source_updates` inputs fail before private-store access or receiving publication.
The agent preserves useful sender-local reference context without claiming receiver documents, fixed-Git file bytes or local holdings.
Within the optional helper, prepare bibliography, selected authored materials and the operation before the short lock, then recheck captured inputs and U positions and publish together.
Every U selection supplies unit with its chosen positive integer number and optional prepared text/edits, through unit or the common prepared input.
A replacement also supplies unit.expected as the exact occupied receiving text and retains the established original correspondence; no U version parameter exists.
The number belongs to the receiving source-key/author namespace with necessary original-source distinction; retain the established original unit's position through later selected updates.
`edits` is an ordered list of disjoint `{ "start": 0, "end": 1, "expected": "old", "replacement": "new" }` spans in the selected original's UTF-8 decoded text, using zero-based character offsets and retaining its original newlines.
The agent identifies actual local anchor declarations and references requiring maintenance; empty edits leave the selected text unchanged.
Each span must match expected text; stale edits fail before publication.
Alternatively, text supplies complete final local Markdown with its actual header and receiving declarations.
The tool installs the necessary original provenance header and retains the supplied body, including its newlines, without discovering, mapping or rewriting prose references.
If the supplied header already matches the actual receiving identity and original, the complete text is retained.
Explicit address translation is separate from publication, and its result is used only in agent-designated edits.
Declared required inputs are checked against the actual selected postimage; ordinary prose does not add existence, anchor or publication guards.
An occupied prepared position fails for fresh preparation; intake never silently renumbers the prepared text.
The [intake interface](../scripts/readme.md#cross-repository-intake) selects indispensable tracked J files and any explicit group refresh.
An occupied J refresh keeps the same registered original repository and J path/family, independently of the immediate transport repository.
The agent handles necessary consumer maintenance before a J refresh under the [intake rule](rules/intake.md#homes-and-independent-reuse).
J intake selects only actual fixed-commit programs, necessary inputs and explanations under the [J receiving rule](rules/intake.md#computation-programs-and-inputs).
Local outputs are not intake files or mapping targets; output_attachments, including an empty array, is unsupported input.

Acquired mathematics uses its actual receiving typed home and complete necessary selected content under the common adaptation rule.
The agent prepares needed references, source-only explanations and actual missing-input limits from the selected content and true original context.
A source URI can retain an actual registered repository, fixed commit, original path and anchor; an ignored or absent source file gains no fixed-byte or availability claim from the containing material's revision.
Private originals and sending outputs are not received through background references or bound to a similarly named local file.
The helper does not scan or rewrite these references and creates no unmapped-reference list or completeness notice.
Ordinary authorized file operations remain sufficient, without a mandatory prepared payload or per-link account.
Onward transfer of a selected object preserves its original repository, source path/revision and inspection, even when the recipient has another bibliography key or U001 allocation.

One `intake/<initiator>/*.json` operation records the actual recorder, timestamp, instruction, original/transport provenance, selected scope, local locators and outcome.
Identify a necessary entrance Task in the existing instruction or source/scope explanations, preserving actual per-unit source/local facts without new selection fields or a separate receipt.
New operation times use `YYYY-MM-DDTHH:MM` UTC; genuinely date-only facts retain calendar precision and existing necessary full timestamps are normalized under the [timestamp rule](rules/workflow.md#new-record-timestamps).
It stores no mathematics or current-use judgment.
A historical J anchor records the scope acquired at that operation; it need not remain in today's mutable J merely for provenance reading.
Newly prepared J selections check their current anchors against the actual postimage, while earlier operation scopes and anchors remain intact.
A historical L item's `local.anchor` also retains its actual acquired scope without asserting that a retired erroneous section remains in the current body under the [intake rule](rules/intake.md#one-operation-record).
Actual current source selections, new receiving anchors and explicitly maintained local locators still require their unique targets in the selected fixed view or postimage; this distinction changes neither old operation fields nor other material kinds' locator checks.
Local consumers state their real mathematical use in their existing support/dependency/decision fields.

### Finding-level review relationships

Every formal project-review account belongs to fixed R for self-review, independent review and genuine historical/source unknown relationships, including partial, negative, unresolved and unadopted findings.
R placement alone establishes no independence.
The R finding owns its checking relationship; the C/T decision owns its mathematical/lifecycle assessment and evidence adoption, without an aggregate review-status.
Use a `Review relationships` table with columns `Review` and `Relationship`, linking each finding to its real local anchor.
Allowed relationships are `self-reviewed`, `independently reviewed` and genuinely unestablished historical/source `unknown`; an omitted row is a missing declaration, distinct from explicit unknown.
Each new or substantively revised finding supplies its own matching row; a new acceptance requires the matching row for every R finding it actually selects, with the exact bindings above.
These requirements apply to the selected or authored finding scope, not every unchanged older finding in its container.
Explain the actual review arrangement and inspected scope in the finding's existing account.
Do not derive a finding's relationship from a consumer label or physical version.

Tools check exact supplied review bindings without selecting an independent-coverage mode from C or inferring an aggregate from mixed findings.
The agent judges the actual mathematical sufficiency and any required independent coverage at the precise scopes; complementary applicable independent findings can supply that coverage.
Each selected finding's relationship, exact input and authored scope appear individually in the existing Claim navigation; a missing declaration, source-only input and bad local locator remain different facts.
A new C/T physical version cannot turn a retained self-review into independent evidence.
Unknown historical relationships remain unknown and old assessments remain historical; supplement only evidence necessary for actual new adoption or required review.
Preserve known finding relationships and fixed scopes.
Corrections to a known finding use new review evidence, not a rewritten relationship.
This structural check does not certify mathematical correctness or require a new review registry.
An independent agent operates outside substantive proof development without inherited or shared mathematical discussion, summaries or prior conclusions; fixed statements, proofs and necessary dependencies are direct review inputs.
After an independently identified gap is repaired, a separate isolated agent independently rechecks the correction and affected chain; a substantive repair contributor cannot independently review that contribution.
All framework relationships describe agent reviews; human authorship, advice and authorization supply no framework review category or substitute finding.

Tracked J review inputs retain the owning program README's original identity and the exact acquired child path, revision and anchor.
An actually used local output retains its exact locator, real generation facts and inspection limits under the [computation rules](rules/computations.md#computation-output-location); it does not inherit the program's source revision or generator.
The group identity neither conflates distinct files nor acquires an omitted file.
New authoring still requires actual necessary inputs, and program acquisition establishes neither reproduction nor adequate result evidence.
For U key maintenance, the agent judges actual work/edition, content and review applicability under the [common responsibility](rules/workflow.md#agent-and-tool-responsibilities);
tools update only explicitly designated key-derived anchors and references.


### Acquired findings

An acquired R/L finding retains its original checking relationship and selected coverage.
When relying on inherited source review evidence, a local accepted decision cites the actual acquired finding and supported local bindings.
A lawful same-human R revision may also contain a genuine locally performed finding, consumed at its current fixed version and anchor with its own explicit relationship and exact bindings under the [new-review and acceptance requirements](#review-bindings-for-new-accepted-decisions).
That local finding need not appear in its acquired input's historical operation; the input account remains limited to the actual acquired source scope rather than marking every finding in the revision as acquired.
For onward selection from that revision, the agent explicitly chooses the current source or the exact fixed Input finding whose acquired scope is retained, including an existing acquisition selector when necessary.
The optional helper uses `origin: "current"` or `origin: {"input": {"path": "EXACT_EARLIER_R.md", "anchor": "finding"}, "acquisition": "intake/Human/existing.json"}` with acquisition optional.
For lawfully maintained C/R/L/J or rolling U, an explicit current-origin selection records actual current-repository contributions or repairs at the selected fixed commit/path/anchor and scope even when an old acquisition matches the same physical version, path and anchor or the receiving header is retained.
Operation-supported same-path maintenance needs no new version, acquisition event or self-referential Inputs; actual new physical C/T/R/L revisions retain their required fixed acquired inputs.
For current J selection, the group entrance and all explicitly selected native files use their actual paths and blobs in that current fixed snapshot, including new or unchanged selected files, with coherent group/per-file provenance and actual native mappings.
Omitted files keep their existing correspondence; reject simultaneous acquisition selectors for the current-selected group or native files, and preserve same-original refresh, same-human and occupied-target protections.
Unchanged retained old scopes continue using their actual acquisition facts and necessary disambiguation, without attributing current additions to a source blob that lacks them or rewriting old operations.
Current origin supplies no new authorship, editing, review, adoption or execution authority; the exact origin.input choice remains specific to inherited R findings.
The inherited locator must occur in the actual declared Inputs, retain the same original family/header binding and name a finding covered by the chosen earlier operation.
An exact input anchor can differ from the selected current anchor when the agent has established that retained scope; spelling and ancestry alone establish no inheritance.
That explicit onward origin choice is not a finding correspondence parameter for ordinary local revisions or readers.
No inherited/new marker is persisted, and the original reviewed-target account remains separate from the current receiving bindings.
The acquired input supplies no relationship, reviewed-target coverage or verdict for a new local finding.
Retained and new findings both use current separate Target rows under the [revision rule](rules/records.md#acquired-inputs-and-local-revisions), with genuine targets, relationships, common assumptions and limits preserved.
Format maintenance creates no new review, acquisition or inspection time, and an unchanged anchor supplies no old-syntax permission or mathematical-equivalence verdict.
For a genuinely new adoption, an acquired original missing a relationship row retains that limitation and needs adequate conforming evidence; do not rewrite its source declaration to manufacture coverage.
The [explicit selected-L restriction](rules/intake.md#selected-legacy-findings) applies at new acquisition, while whole historical documents and unselected old facts retain their original reading scope.
Unselected source-only targets cannot bind an unrelated local object.
Acquisition alone supplies no recipient review verdict; corrections and limitations belong to their responsible mathematical material.

## Prepared receiving units

This section specifies the optional intake helper's prepared-text interface; the agent may instead complete receiving through ordinary file operations under the [common adaptation rule](rules/records.md#receiving-and-adapting-selected-content).
An unsupported old filename, layout or actual input is that helper's interface limit, not a universal receiving prohibition; an adequate ordinary path remains available when necessary source facts and a conforming local result can be established, without weakening this interface or adding historical parser branches.
For any eligible textual selection passed to that helper, prepared supplies either complete final local text as {"text": "..."} or precise expected-text edits under the existing links.edit_text contract.
Prepared text is final receiving text, with actual local links, anchors and source limitations chosen by the agent.
Translate a necessary explicit source address through real correspondence before including its result in the given text or edit.
Publication preserves that body without another full-text scan, relative-address rebasing or source-only conversion.
Logical-original links make no availability or inspection assertion; an actual explicitly chosen navigation target retains its lexical boundary and relevant access checks.
The publisher checks the actual selected file and directory positions, case collisions, expected contents, locks and recovery conditions.
Declared mathematical inputs and review targets retain their separate strict material, file, physical-version and coverage requirements.
Without prepared, the existing whole-text path remains an explicit choice, without creating a whole-copy obligation.
The local object supplies positive number and may choose kind, line, physical version and local anchor appropriate to the content; source identity and selected input anchor remain unchanged provenance.
Needed S/D content requires an eligible fixed receiving kind rather than an invented source assessment.
For explicit preparation from an ordinary source original, source_author identifies the actual original human and the prepared text supplies current receiving declarations.
This chooses raw source content before current-body parsing, without catching parser errors and treating invalid old declarations as current decisions; actual source authorship, exact selected anchor and final receiving fields remain checked.
For a selected raw R/L finding, source_review explicitly supplies the agent-confirmed original facts as {"reviewed_targets": [{"path": "original/fixed/path", "anchor": "original-anchor", "scope": "Actual original inspected scope and limits"}], "relationship": "independently reviewed"}.
Each original target uses the original review's repository and numbering at its fixed revision; an explicit source URI retains its own repository and revision.
Keep the address in the existing separate path and anchor fields: a source URI in path contains no # fragment separator, and only anchor names its inspected fragment.
The helper rejects an embedded fragment separator, including an empty fragment, a repeated equal anchor or a conflicting anchor, without stripping it or selecting one representation; new input and selected-operation validation share that check.
An empty separate anchor remains valid for an actual whole-file original target, independently of Current's required decision anchor.
The optional relationship uses the existing self-reviewed, independently reviewed or unknown values; omit it when the original did not declare that fact, retaining that actual gap and its limits in the prepared material and selected scope.
An explicit empty reviewed_targets list records only an actually undeclared target scope, never substitutes for known original targets or establishes review coverage.
The helper checks these supplied facts without parsing old R/L declarations or deriving original targets from receiving bindings, and writes them only to the existing source.reviewed_targets account.
The prepared finding retains its true relationship, including an undeclared relationship, and an actual independent finding goes to R; final receiving declarations, targets and anchors remain strictly checked before publication.
These facts cannot override an already declared source_repository/source_material binding, and onward receiving retains its established original account.
Split scopes retain their true selected original anchors and explicit individual scopes, with distinct local destinations under the material's receiving-identity rules.
The [same original anchor may supply distinct selected scopes](rules/intake.md#homes-and-independent-reuse); preserve each actual source and local correspondence without inventing source anchors or reallocating an already acquired same scope.
Same-author combinations select their actual distinct source units with the same local destination and complete prepared final text; author, source association and every per-unit source/local account must agree.
When several original repositories are involved, local.source_repository may choose one existing associated receiving namespace for the single canonical external human; all actual original repositories remain distinct in the same operation's per-unit source facts.
Conflicting prepared outputs, authors, locators, source associations, occupied fixed positions and stale expected text fail before publication.
For explicitly selected tracked native J children, file_map names exact source-to-receiving file paths within that same receiving group, and file_preparations supplies chosen complete text or expected-text edits.
These fields never select additional files; preserve actual per-file originals and verify relevant behavior changes at the responsible author's scope.
Prepared Markdown uses final receiving links, while native code executes only through a separate actual reproduction action.
The operation retains each unit's exact original repository, author, revision, path, anchor and scope, and its actual receiving path and anchor.
An R source account or explicitly supplied raw R/L review account also retains reviewed_targets with each originally declared path, anchor and inspected scope in that original review's repository/numbering context at its recorded revision.
For a genuine local finding in an acquired R revision, that context is the actual revising repository and fixed revised R; an inherited finding retains its established original target account separately from receiving bindings.
These original inspected inputs remain separate from receiving bindings, preserve onward scope and do not assert target acquisition or applicability to changed mathematics.
Neither intake nor personal import infers substantive deduplication, review applicability or permission from a successful check.

## Task coordination

Only T has an optional single task-level section named Task coordination with one Field/Value table, outside every lifecycle decision.

```markdown
## Task coordination

| Field | Value |
| --- | --- |
| task-type | joint |
```

Every physical version of a joint family declares task-type joint; the entire family has no E or directly associated S.
Absence denotes ordinary only within a consistently ordinary family; its stable E address is used when local execution is actually selected, independently of lifecycle state.
Omitted/changed declarations and either direction of same-family type conversion remain invalid under the Task revision, import and execution rules, with the actual receiving inputs preserved.
Add no type-history register or inherited missing declaration.
An ordinary individual T may instead declare one joint-task row whose value is an exact Markdown link to an actual same-repository joint T physical version and its contract anchor.
The joint T has no parent; reject duplicate, self, nested, cyclic, wrong-kind, non-joint and absent-contract targets.
This link records fixed contract adoption, without changing type, authority, lifecycle, E or another participant's files.
See the [Task rule](rules/tasks.md#joint-tasks-and-participation) for shared-parent reception, standalone receiving contracts and mathematical completion.

## Personal import input

Personal import is an [agent-completed action](agent-actions.md#import-ones-own-selected-content) using ordinary reading, adaptation and file operations under the [personal-import rule](rules/intake.md#personal-import).
For a selected Task, the agent completes its family and independent manuscript collections, obtains comparison of concrete duplicates under the [content rule](rules/records.md#same-author-transfer-and-duplicate-comparison), and decides retained homes before receiving local numbers and exact references.
Source prose is preserved except for required rule adaptation, final local addressing, confirmed duplicate handling and actual consumer repair; ordinary own content receives no transfer-only original-number or source metadata.
The plan and publication protocol below apply only to callers choosing the optional helper; a plan JSON, complete dependency graph, full input snapshot or uniform batch transaction is not a prerequisite for that action.
The optional material.py import --source SOURCE_ROOT --plan PLAN.json installs explicitly prepared own content independently of intake.
The plan contains roots (selected entry ids) and entries (unique id rows); dependencies explicitly name only agent-judged necessary forward inputs.
Repeated nodes and cycles are processed once, and unselected entries are not read or installed.
The helper processes those prepared choices; it neither performs the two-pass scope judgment nor discovers all family versions, manuscripts or mathematical duplicates.
Its source reader uses the explicitly supplied local files; a human-selected fixed Git view needs an adequate ordinary selected-view path rather than silent substitution with the current source worktree.
An own entry supplies source and local repository-relative file paths and optional prepared final text or exact edits.
Receiving paths ending in canonical lowercase `.md` require UTF-8 text decoding, with applicable typed materials checked against their explicit declarations.
Ordinary attached documents receive no general Markdown structure, reference-completeness or mathematical certification from those checks.
The agent prepares the actual `.md` destination, final prose and necessary references, preserving the real source path and fixed evidence without an automatic renamer or case-compatibility reader.
For adapted older content, the helper reads necessary scalar author, origin, path and Task coordination/family-type facts separately from current receiving-schema validation.
Obsolete source headers or an older Task layout alone do not require a source upgrade; the prepared receiving result still satisfies its actual current format and author/type boundaries.
A differing existing rolling/profile/document file additionally supplies its exact expected receiving text; occupied fixed versions require adequate reuse or the appropriate new physical version.
A reuse entry supplies local and reuse true, retaining that exact adequate object without writing, conversion or another allocation.
The helper checks the chosen counterpart's identity, applicable provenance and declarations, with target reads for adopted inputs such as the selected C/T decision's evidence.
When a decision adopts a reused finding, the finding's declared bindings determine the required target checks.
An unavailable entry supplies the concrete unavailable dependency limitation, also stated by the agent at its actual consumer; no placeholder file is created.
The optional author_correspondence maps actual source names to the importing registered human from already established facts for this preparation only, without retained import provenance.
Before reading a selected source profile, the helper derives its human name from the actual safely resolved source path, including when prepared text or edits will replace the source text.
This ownership check adds no supported alias spellings or path-rewriting interface.
The actual importing author must match the operator; a chosen author argument or mere source-name equality authenticates no human.

For an ordinary T entry, its `execution` object supplies either `{"text": "complete final receiving E"}` or `{"edits": [...]}` using the existing exact expected-text edit contract against the source E.
The agent reads source and local conditions and chooses the final exact local Task-decision pointer, state and necessary effective conditions while omitting unrelated history.
Omitting execution imports only Task material, without reading source E, creating local E or requiring a source execution stop.
Explicit complete E text reads no source E; exact edits select only their actual source E bytes as preparation input.
An existing receiving E remains byte-for-byte intact; supplying `execution` does not overwrite it.
A newly prepared E remains non-running; actual transfer of responsible execution separately preserves effective limits and stops the former writer before a new one takes over.
The helper validates the prepared fields and pointer without classifying history or judging which conditions remain effective; these execution fields belong only to this optional interface.

The small plan below illustrates an explicitly narrowed selection after agent preparation, not the default complete Task-family export scope.

```json
{
  "roots": ["task"],
  "entries": [
    {"id": "task", "source": "mathematics/tasks/Alice_T_F0008_v1.md", "local": "mathematics/tasks/Alice_T_A0001_v1.md", "dependencies": ["draft"]},
    {"id": "draft", "source": "mathematics/drafts/Alice_D_F0009.md", "local": "mathematics/drafts/Alice_D_A0001.md"}
  ]
}
```

Explicitly selected profile parts, manuscript sources, figures, bibliography, J programs, data and other constituent files each name their own source/local arrangement in the actual human's responsible home.
A directly selected private settings source must map to a file below the exact `profiles/<author>/secrets/` prefix or to the exact retained `profiles/<author>/secrets.md` file, with the importing human's canonical key.
The helper rejects case variants and local aliases as destinations and checks ownership and placement before reading source contents, even with prepared text or edits.
A local `reuse` checks ownership of the actual receiving private path before any content read, including a cached read; `author_correspondence` applies only to source-side ownership.
Selected private settings retain their file role through final batch validation; their names and ancestors do not trigger mathematical author-header checks, family allocation or J entrance reads.
This checks selected path roles, not credential content.
An explicitly selected own private settings file retains authorized private reads, same-file internal navigation and exact expected updates, without permitting public-to-private links or reads of unselected private files.
No directory or textual link implicitly expands the selection.
A reached foreign entry supplies intake with source_root, full revision, actual instruction, source_repository, correspondence, selections, final prepared text when needed and explicitly selected files under the existing intake contract.
Only those foreign branches create intake operations; within this optional interface, neutral publication checks the selected own and foreign files and applicable declarations, rechecks its captured inputs and publishes the selected set under the short lock.
The agent identifies actual prose references, applies the public-to-private reference rule and checks the final content and affected consumers; a body address alone selects no target operation or additional dependency.
Own import creates no external registration, source fields, source section, import-source record, persistent map, receipt or source archive.
Temporary plan/source bytes serve only preparation and freshness protection and are cleaned by their creator.
Only actually selected execution preparation or handoff judges relevant source and local execution conditions under the [execution rule](rules/execution.md#current-contents-and-retained-limits); ordinary T import has no E side effects.
Existing stable E and effective conditions remain protected; an actual execution handoff stops the former writer before a replacement takes over, and a newly prepared boundary remains non-running.
Import alone starts no research, creates no allowance, invents no mathematical decision or review and claims no successful local manuscript build.
