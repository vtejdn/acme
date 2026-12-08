# Framework commands

The optional framework Python commands require Python 3.12 or newer and use only the Python standard library.
Their runtime lives in classified `scripts/acme/` packages with thin root command entries.
Invoke a suitable available interpreter directly for the selected command.
Framework rules can be read and applied independently of these commands.
Use each research program's or document build's own requirements for that work.
The common scripts accompany the official framework files and are usable after file installation or in an existing project clone.
Run from the checkout root, or pass `--root ROOT`.
The [agent action guide](../framework/agent-actions.md) selects the work and governing rules; this document describes optional CLI interfaces and their actual side effects.

Use these optional tools for the chosen mechanical operation under the [agent/tool responsibility](../framework/rules/workflow.md#agent-and-tool-responsibilities).
A simple authorized edit can be made directly; no aggregate command or tool PASS replaces content judgment.

| Command | Purpose |
| --- | --- |
| `research.py init --username HUMAN --display-name "License name" --repository KEY` | Initialize repository identity and separately chosen human key/name |
| `research.py framework-update-check [--force] [--offline]` | Query or reuse daily official public version metadata; safely replace the ignored current cache |
| `research.py framework-update-notified VERSION --expected-notified-version OBSERVED` | Record a presented reminder only while its observed notification premise holds |
| `research.py identity-bind HUMAN` | Bind the operator in this checkout's Git worktree configuration |
| `material.py check-files [PATH ...] [--files FILES.json] [--prepared DIRECTORY] [--installed]` | Check explicitly selected public files or final prepared postimages |
| `research.py identity-add HUMAN --display-name "Actual name"` | Register a known human and supplied mappings; the empty unbound registry permits explicit first self-registration without automatic binding |
| `research.py profile --topic execution` | Locate the actual local operator's policy files; the agent applies them |
| `research.py profile --topic writing --author HUMAN --subfield free_probability` | Locate the actual author's writing layers |
| `research.py forminit-send --form-id ID --invitation LOCATOR --file PACKAGE.json [--zip MATERIALS.zip]` | Send one prepared ACME package with an optional ZIP to the selected Public Forminit form |
| `research.py forminit-decode --form-id ID --file RETURN.json [--zip MATERIALS.zip]` | Decode an authorized Forminit read and optionally check a local ZIP from one selected item |
| `material.py create --kind D --line G --file -` | Allocate a responsible draft directly from stdin |
| `material.py show PATH...` / `check PATH...` | Inspect explicit materials and direct required interfaces |
| `material.py discover --kind C` | Derive family entrances without another status register |
| `material.py import --source SOURCE_ROOT --plan PLAN.json` | Optional mechanical installation of explicitly prepared own content and agent-chosen forward dependencies; foreign branches separately use intake |
| `material.py indexes MATERIAL...` / `routes MATERIAL...` | Render bounded navigation as JSON |
| `render-research-navigation.py` | Regenerate the three local derived indexes |
| `execution.py check` | Check per-Task E documents and their recorded states |
| `material.py fetch-source --url ADDRESS --output LOCAL --format pdf` | Fetch supplied addresses and report actual response/byte facts without registration |
| `material.py bibliography --file entry.bib --existing-key KEY` | Apply exact agent-chosen bibliographic fields |

Before repository or first-human setup, the agent collects the independent local path key and chosen License name under the [setup action](../framework/agent-actions.md#set-up-repository-or-human-identity).
`init --username KEY --display-name NAME --repository REPOSITORY` and `identity-add KEY --display-name NAME` preserve those separate supplied values in id and display_name.
Invalid keys and missing or whitespace-only/multiline names fail before identity setup; the agent requests an author-selected valid replacement instead of sanitizing or inferring a value.
The agent appends a missing, separately scoped project notice after the complete root LICENSE under the [identity rule](../framework/rules/identity.md#project-notices-during-setup), preserving upstream names/years and applicable notices; these tools neither generate credits nor complete the whole installation action.
`research.py init` is an optional Git-bootstrap helper with its actual Git prerequisite; ordinary personal-folder file and author-registration work need not invoke it or `identity-bind`.
Initialization supplies null repository_display_name and repository_abbr defaults; the agent records actual project choices and maintains the README heading through ordinary edits under the [identity rule](../framework/rules/identity.md#repository-names-and-use-environments).
The Python Repository.initialize and identity.initialize interfaces take display_name and optional Git identity arguments by keyword after repository.
The former init --url and Python URL arguments are retired and refused before initialization writes; project remote addresses remain in native Git configuration, while source-add --url and fetch-source --url retain their source-address roles.
For no-Git personal use, repository/config.json may omit repository or set it to null; a newly prepared unnamed configuration uses null without inventing a repository name.
Ordinary material reading, author registration, local creation/revision, explicit original-source operations, necessary bibliography maintenance and current-E checks retain their actual duties without a target Git prerequisite.
Git research writing and delivery require the human-registered repository name and explicit checkout binding; read-only material inspection and necessary setup repair remain usable while a name is missing.
Repository names are validated separately from human path keys under the [name rule](../framework/rules/identity.md#repository-names-and-use-environments).
Git-backed source access and selected Git views require a Git executable and their actual named Git source/view; unavailable Git in a managed checkout does not select personal mode.

<a id="shared-research-with-native-git"></a>
## Repository work with native Git

Git working repositories with configured remotes follow the [common work-start update](../framework/rules/workflow.md#shared-repository-work-starts) and [target, authority and integration rule](../framework/rules/identity.md#shared-repository-updates-and-integration) through ordinary native Git, including single-human projects, research, writing, literature, transfer preparation, review, maintenance and framework development.
Actual human authorization to establish, advance or continue joint Task collaboration includes routine synchronization, commits and pushes within that scope by default, including through a participating individual T/E, without another delivery-mode adoption or push grant; explicit human limits take precedence.
The responsible main agent refreshes the applicable project branch and completes necessary authorized local integration before substantive work on a new assignment, resumption or autonomous exploration round, reuses that result within continuous work and applies the [integration capability duty](../framework/rules/workflow.md#integration-capability-and-delegation).
Joint research also retains its [progress-sharing and delivery scope](../framework/rules/tasks.md#shared-git-research); the official framework-version request supplies no project-branch update.
Material helpers do not implicitly query remotes or integrate project branches, select models, classify key progress or grant remote authority; ordinary local operations retain their actual scope without a per-operation network preflight.

## Forminit public contributions

Use the [Forminit profile](../framework/templates/public-support/provider-adaptation.md#forminit-profile) for setup, the public HTTP submission format and authorized retrieval.
These commands are optional helpers for sending and working with authorized reads.
Both commands take a UTF-8 JSON file or `--file -` for JSON on stdin.

`forminit-send` accepts a package with its fixed `invitation`, multiline `result`, `self_check` and the actual public `input_revision` when it needs a separate field.
Include necessary exact references and authorized optional acknowledgement fields.
The command compares the package's locator with `--invitation` and sends a UTF-8 JSON request with one `acme` text block to the selected Public form.
With `--zip`, it sends the same package text and the archive together as `fi-text-acme` and `fi-file-materials` in one multipart request.
Name the ZIP in the accompanying text.
The sender fills the package's `attachment` field with the ZIP filename when absent and checks an existing name against the file supplied.
It checks the compressed ZIP size before posting, with a default of 25 MiB (26,214,400 bytes) and `--max-zip-bytes` for a lower published limit.
Send each prepared part of an oversized return as a separate submission to the same inbox using a route advertised for split returns.
Wait for the first part's usable receipt, then quote it in the accompanying text of every later part. [Computation file rule](../framework/rules/public-support.md#computation-files-and-split-returns)
The result gives the provider, form ID, invitation, delivery status and any observed HTTP status and provider receipt.
Exit status `0` means Forminit returned HTTP 200 with explicit success and its receipt.
Exit status `1` reports definite rejection, `2` reports a refusal before any request was attempted and `3` reports an unconfirmed outcome.
The command writes and flushes the result on standard output.
If that fails after an attempt, it uses standard error for an output diagnostic and the observed result as one JSON line, preserving any receipt and the observed delivery exit status when that write succeeds.
An attempted send whose result cannot be emitted exits with `3`.
An interactive challenge, unexpected redirect or lost response leaves delivery unconfirmed unless the service establishes rejection.
Before invoking the sender, keep the exact package or part, selected inbox and attempt recoverable in the existing session or handoff.
Keep the observed outcome and any receipt there with the local original.
On resumption, an interrupted attempt with unknown delivery is unconfirmed and a proven refusal before execution leaves the submission unsent.
An unconfirmed attempt ends sends for that submission across all routes and leaves dependent unsent parts pending. [Submission rule](../framework/rules/public-support.md#submit-and-confirm-delivery)

The receiving agent can work from the authorized original or use `forminit-decode` to extract it using the actual Form ID from the read.
Pass a selected submission with the exact `blocks.acme` string or the native REST response for one page.
Each decoded return gives the provider, form ID, available source references, `original_acme` and its parsed `package`, preserving the supplied invitation locator when present.
The decoder also returns readable JSON packages with incomplete submission fields so the receiving agent can judge the original with its available evidence.
When supplied, established service receipt time is reported as `received_at`, using native `submissionDate`, a native `date` established by the Forminit record, or an explicit normalized `received_at`.
To include the optional service receipt time from an MCP read, copy its `submitted_at` to `received_at` in the decoder's input JSON alongside the actual submission reference and original text.
For a full-content notification, preserve the actual `message_id` and supply the mail date as `notification_date` or as `date` alongside that Message-ID.
The decoder attributes that date to the notification and leaves `received_at` unset when the read supplies only mail time.
When a source supplies differing time fields, `timing_evidence` preserves the supplied values by source and input field.
Treat dates as optional source facts and assess stored returns from their original content and available evidence, including ones referring to a closed invitation or reaching a former route. [Collection rule](../framework/rules/public-support.md#collect-and-retain-returns)
When the authorized read includes `blocks.materials` metadata, the decoder keeps the ZIP name, available size and download reference alongside the original text.
Use the assigned client to retrieve the original archive from the same authorized submission.
To check a local archive already retrieved for one selected item, pass it with `--zip` to verify its filename, ZIP format and size against the available evidence.
The decoder reads local inputs and reports file references for the receiving agent to handle through its authorized connection. [Forminit collection profile](../framework/templates/public-support/provider-adaptation.md#collect-forminit-returns)
A page result gives `returns` and `next_page`.
The UTF-8 CLI emits standards-compliant JSON, preserving isolated surrogates as escapes so readable returns and the page position remain available.
`next_page` reflects the supplied response, not coverage of the inbox across mutations.
Use the configured reader under the [collection coverage rule](../framework/rules/public-support.md#collect-and-retain-returns) for known page shifts, and follow the [cleanup rule](../framework/rules/public-support.md#handover-and-cleanup) before clearing items.
If present, `errors` reports the page, one-based item position, available reference and error.
Before returning a parsed package, the decoder checks the item in a one-item page envelope with the CLI's indented JSON serializer and `allow_nan=False`.
A finite original JSON number such as `1e400` that overflows Python float is an item-local representation problem, not invalid original JSON.
It follows the existing item-error path without replacing the unsupported number with `null`, a string or an invented finite value, or adding another numeric encoding.
A `RecursionError` during that serialization check is isolated as a serialization-nesting limitation on the same item-error path, not as invalid original JSON.
A valid page exits with `0` and reports item problems alongside other returns and `next_page`, retaining readable text when a declared attachment needs recovery.
An unavailable or invalid page, or an unreadable or unsupported selected item, exits with `2`; a selected-item refusal includes its available reference.
A selected item with a missing or unusable declared ZIP also exits with `2`, returning the readable text and an `errors` entry with its available reference.
Keep the exact affected original recoverable in the authorized source or private handling location.
The [collection and recovery rules](../framework/rules/public-support.md#collect-and-retain-returns) govern the actual handling of delivery evidence, invitation eligibility and any unreadable return.

## Official framework version check

The [version module](acme/framework/version.py) owns the exact official repository, published ref and version-metadata address under the [version rule](../framework/versioning.md#official-version-check).
The two explicit research.py commands use the installed version metadata, repository setting, local cache and public version metadata without requiring an operator binding or Git remote.
They do not run automatically on Repository construction, mathematical reading or every tool invocation.

framework-update-check reads the repository Boolean setting, installed version metadata and ignored repository/framework-update-check.json.
Its normal action reuses today's result; --force requests an explicit same-day recheck, while --offline prevents a network attempt.
A new enabled attempt first safely publishes today's unavailable placeholder under the short repository lock, makes one bounded read-only version request outside the lock, and safely publishes only the actual result.
The same lock prepares one opaque current-request claim at .tmp/framework-update-request.json, separate from the four-field cache.
The latest started fresh request owns publication across processes; same-day reuse takes no ownership, and a later completed unavailable result supersedes an older response just as a success does.
Publication checks both that owner and the UTC-day cache, preserves the latest notification and returns superseded with cache_saved false for an older response.
The first claim lock reads the production UTC clock and current cache before writing a placeholder.
Even --force cannot replace a valid later UTC-day cache with an earlier supplied or delayed clock; this preclaim superseded result has attempted false and cache_saved false, without fetching or changing another request's claim.
Supersession after a request has claimed and fetched retains attempted true.
Normal completion removes only the caller's matching claim; an abandoned claim can be replaced by a later eligible request and introduces no attempt history or cache field.
The request uses a ten-second timeout, checks its elapsed budget between received blocks, limits the body to 256 KiB and refuses a redirect or a different actual URL.
No Git authentication, clone, replacement-file retrieval or source registry is involved.
Apply actual network permissions and explicit offline instructions; the [agent chooses relevant diagnostics](../framework/rules/identity.md#git-and-github-connection-checks), with no gh login, origin or optional-skill prerequisite for this public HTTPS read.

The JSON result exposes status, attempted, cache_reused, cache_saved, installed_version, official_repository, reminder_due and the four cache fields.
Status distinguishes success, unavailable, disabled, offline, configuration-error, local-error and superseded; an error or cache_error diagnostic is not persisted as history.
Superseded means this request no longer owns publication because a later fresh request or UTC-day cache has taken precedence, so its older response does not overwrite the current facts.
A null cache_saved means no write was needed; a false value with cache_error reports a publication limitation separately from any actually obtained metadata.
The cache itself retains only last_attempt_on, result, latest_version and notified_version.
Invalid version metadata, timeout, unavailable metadata and interruption never claim no update.
An unsuccessful current-day result is not automatically retried.

A reminder_due value is an agent action candidate, not notification or upgrade authorization.
Actually present the installed/newer versions, official repository link and upgrade choice to the human before recording the notification in the existing cache.
The optional `framework-update-notified VERSION --expected-notified-version OBSERVED` command requires the explicitly observed prior notified_version; use the literal `null` only for an actually observed empty field in a valid cache.
The callable requires `record_update_notification(root, VERSION, expected_notified_version=OBSERVED)`, using Python None for that observed null; omitted or malformed input has no unconditional fallback.
Under the existing short lock, the helper rereads a valid cache, compares only notified_version with the premise and preserves current attempt/result/version fields, whose independent changes do not invalidate that premise.
A stale premise returns status superseded, cache_saved false and the current notified_version without writing or retrying; absent valid cache or malformed input is refused.
The agent judges actual presentation order, so a later lower-version presentation can be recorded with the current premise when it remains newer than installed; command arrival and numeric magnitude do not establish that order.
Report an unsaved or uncertain fact truthfully without repeating a reminder merely to set the marker.
Adequate ordinary bounded maintenance may do the same under the [cache and concurrency rule](../framework/versioning.md#official-version-check), without making this command mandatory or adding cache fields, a second register or notification history.
The agent owns the wording and choice; the helper never installs a framework or changes research authority.

## Installation and setup

For ordinary first installation, the [installation action](../framework/agent-actions.md#first-install-empty-target) first confirms that the actual local project root and any target project remote are empty apart from Git setup, before source preparation, target writes or project integration.
If either side has project work, preserve it, stop and report it to the human author; an unconfirmed applicable remote postpones installation.
An existing ACME installation upgrades at its actual root without the empty-target requirement; source inspection, backup, maintenance, an existing shared-project clone and explicitly authorized copying retain their own scopes.
Read the obtained framework version and entrances before integration.
For an actual new research project, the agent first sets repository, repository_display_name and repository_abbr to actual human choices or null through ordinary bounded configuration edits.
Clear an unchosen inherited repository key before treating it as a project registration; a human may explicitly choose or confirm the same acme key without a new name restriction.
Collect missing human key/name and project choices together, reusing supplied answers, then register the actual human, append the scoped project notice and complete necessary checkout binding.
Missing human key/name answers leave an authorless preparation copy; missing project choices remain null while independent authorized setup continues, and official-source inspection, backup or upgrade preparation does not select fresh setup.
Project identity and README content explicitly requested by the human are ordinary scoped edits; human registration and Git binding retain their separate explicit interfaces.
Setup preserves other project prose and does not authorize adding this machine's interpreter, .venv, OS versions, tool locations or installation status to public entrances or shared configuration, even as relative paths or nonsensitive facts.
Use `execution/runtime/readme.md` only for continuing nonsensitive local choices under the [runtime rule](../framework/rules/organization.md#machine-local-runtime), without an automatic note, environment inventory or environment creation.
Reuse sufficient available capabilities and invoke a selected interpreter directly when suitable; missing notes, activation or an environment are not routine setup failures.
Framework installation, upgrades and default material transfer exclude the whole source execution/ and .venv/ while preserving the destination's local contents; actual portable reproduction requirements stay at J, manuscript or other responsible public homes.
Without Git, use the supplied repository key or null when unnamed, without initializing Git; the actual official repository and existing named project clones keep their real registrations.
The agent may offer a non-blocking name update for the actually selected GitHub project remote; this is not an automatic comparison, remote rewrite or required CLI gate.
The optional init helper does not run over an already copied repository/config.json and is not an installation prerequisite.
Use the applicable existing registration/binding interface or ordinary authorized metadata edits and inspect people.json, LICENSE and necessary configuration/binding together; a successful identity-add or init result alone does not establish a completed project notice.
Human id, License display_name, project display name/abbreviation, registered Git/account mappings, checkout binding and effective Git signature are separate facts.
Registration and binding do not configure user.name or user.email; check the effective signature when a commit is needed and keep necessary changes local to that checkout.
Optional init success supplies no completed License notice, project display choices, README heading, effective commit signature or remote setup; report actual completed and missing items from the resulting files without a receipt or new status field.
Retain the complete upstream License and attribution years and append only a missing notice for actual project contributions; unknown display choices stay null, with the retained heading reported as incomplete project-title setup.
Existing research clones reuse their real project and human registrations and retain notices, while repeated setup and upgrades preserve scope and historical years without duplicate attribution or wholesale LICENSE replacement.
Agent-led upgrades may use fixed official public files and ordinary recovery copies without a Git executable, preserving named or unnamed local state and marking the installed version only after required adaptation succeeds.

## Material authoring

Material creation supports C/T/S/R/D/J/L.
For C, absent or actually empty Current assessment means unselected, not open or an unknown fourth state; malformed nonempty selectors and malformed existing decisions remain errors, and no initial decision/date is invented.
T keeps its required Current decision; actual key C and Task-completion premises retain their separate [assessment/adoption duties](../framework/rules/claims.md#mathematical-assessment-and-review-findings).
`--task PATH` checks the selected Task's identity, type and applicable coordination declarations and inherits its line.
Creating S requires an ordinary Task.
The new material's declarations identify any evidence the creation uses.
Omitting both `--task` and `--line` uses A for new local material.
The agent prepares the body's actual associations under the [common preparation-input responsibility](../framework/rules/workflow.md#prepared-work-and-input-applicability).
C/T/R/L start at physical v1, S/D use stable paths, and J allocates a group README.
All L use `mathematics/ledger/`.
General creation does not allocate U.
The actual author is registered and must be the same human as the operator; an external representation needs explicit adopted local_human correspondence at its existing person record.
Choosing --author does not grant another human's authorship or correction rights.
Fixed C/T/R/L/J and continuing S families use the compact [`material_next` state](../framework/material-format.md#material-family-allocation-state) in `repository/config.json`; U uses an independent source-key/author namespace with necessary origin distinctions, and D remains reusable after its actual retirement duties.
For an already used namespace, initialize the state from an agent-confirmed issued-number upper bound before relevant allocation or retirement; surviving filenames alone do not justify resetting it.
Direct authoring maintains the same state, with no new migration command or automatic Git-history reconstruction.

`material.py check` and `check-files` check material structure and required evidence, including files and anchors bound by findings selected in the current decision.
Public `show` validates selected finding anchors, declared relationships and binding locators as metadata, leaving native J payload reads to actual evidence checks.
For U, `show` exposes its current text and necessary acquisition provenance.
Neither operation consults a local literature account or queries original availability, private source bytes or native HTML anchors.
For J, `check` and `show` retain current structure, necessary inputs and original-identity checks without requiring every historical acquired anchor in current text.
For L, those ordinary readers likewise validate historical acquisition facts without requiring an obsolete acquired section to survive a lawful in-place repair under the [historical-locator rule](../framework/rules/intake.md#one-operation-record).
Explicit current-source intake checks the actual selected fixed anchor, and new receipts and selected address updates retain strict postimage locator checks; current required inputs still reject missing or duplicate targets.
The displayed acquisition scopes remain facts about their recorded revisions, rather than assertions of current availability.
Structured show and discovery results use status for the exact selected decision of either a local or externally identified C/T family, with selected_decision retaining its declaring physical path and anchor.
This replaces the former source_status field for externally identified materials; source and acquisition facts remain separate, and an unacquired selected source decision has null status rather than an inferred assessment.
A genuinely unselected C instead has both selected_decision and status null; an unacquired nonempty external selector retains its locator, so the two null-status cases are not conflated.
A lawful same-human acquired C/T/R/L revision retains its external identity and source header and explicitly identifies its actual acquired receiving input under the [ordinary input format](../framework/material-format.md#acquired-receiving-inputs-in-local-revisions).
C/T/R/L use the physical revision's own ordinary Inputs section with exact Markdown links and agent-maintained adopted-scope prose after each reference, independently of current C/T decision selection.
The scope explanation uses normal sentences and may continue over further lines or paragraphs; the tool neither extracts it nor certifies its completeness.
The mechanical reader selects only explicitly linked earlier same-family receiving inputs whose source_repository and source_material exactly match the revision header; other ordinary support links remain ordinary support.
Selected-decision support/dependency relations retain their mathematical meaning and review coverage requirements; Inputs alone adds no such relation or coverage.
Arbitrary body links and earliest/latest family members do not select that input, and no new intake event or alteration of the old operation is required.
The existing source-information reader's material_info result keeps the current header in origin and reports inputs as rows containing only path, anchor and acquisitions.
The underlying revision_inputs returns only path and anchor, with repeated identical locators deduplicated; captions supply no response scope or replacement label field.
Its top-level acquisitions aggregate the actual inputs' existing operation rows, whose local paths remain the acquired versions rather than being relabelled as the new local revision.
Their actual acquisition scopes remain recorded source facts, separate from the current revision's adopted-scope prose and from the Scope fields of decision relations or review bindings.
For onward intake from a fixed Git source, required configuration, identity, correspondence, materials and acquisition records all come from that selected tree, without WORKTREE or INDEX repairs.
Intake applies its existing lexical original-path restrictions and private-original-store exclusion before reading selected fixed-source blobs, without resolving corresponding sending worktree objects.
Necessary acquisition-record enumeration excludes prohibited candidates before reading them; an explicitly selected prohibited record is refused before access.
These are derived response facts, without another persistent registry, copy marker or import-payload requirement.
For a supported R revision, finding_evidence and actual new-acceptance consumers keep acquired-input facts separate from a genuine current local finding's own relationship and exact bindings.
Use the local finding's current fixed R version and anchor under the [applicable review requirements](../framework/material-format.md#review-bindings-for-new-accepted-decisions), without requiring that anchor in the input's old acquisition operation or inheriting the source finding's verdict.
New accepted decisions retain the physical versions of their declared inputs; an unchanged source header cannot make a review of acquired v1 cover a local v2 statement, argument, contract or support.
Retained source findings keep their actual acquired scope, and missing current relationships, bad targets and genuine new-decision requirements remain observable.
For a mixed R revision, the writer and selected evidence reader reuse the existing comparison of explicit relationships, exact target locators and scopes against the agent-designated fixed input.
Supported retained syntax remains readable in that input and the revision, including a postimage normalized to separate target rows; new or changed declarations are checked with current syntax.
This comparison does not infer mathematical equivalence, date a review, select an ancestor or establish review applicability from unchanged declarations.

`material.py revise PATH --file revised.md` creates a new fixed version.
C/T require `--expect PATH#decision` for a selected decision or `--expect PATH` to assert that the operated C is unselected.
The expectation compares the locator only and rejects a missing expectation or a mismatched path or anchor.
Prepared Task writes follow the [common preparation-input responsibility](../framework/rules/workflow.md#prepared-work-and-input-applicability), including when the expected locator matches.
The Python interface uses explicit expected_current=None for an unselected C, distinct from omission; first append/select may establish a missing Current section, while candidate append remains unselected.
`append-decision` adds a real decision and `select --decision PATH#decision` selects an exact real decision, without a clearing bypass.
An append checks the supplied decision's inputs and applicable review bindings, including for a candidate.
A reselection checks the exact decision and its required inputs and applicable declared review bindings.
Creation and revision check the current decision and explicitly supplied new decisions, including the evidence bound by their selected findings.
Unchanged historical paths and scopes remain declarations, with target reads reserved for their actual use or explicit verification.
On a changed premise or exclusive-create collision, prepare again only if the intended operation still applies to the actual selected material.
Family issuance checks the stored bound and current occupation under the existing short mutation lock, advances the next unissued value and exclusively publishes the destination.
Deletion or failure does not lower the bound; unused gaps are acceptable.
A revision preserves its existing family and advances only its physical version.
The writer creates a genuine research version; ordinary maintenance and pure logical repair, including retained older material, use ordinary authorized edits under the [common repair/version boundary](../framework/rules/records.md#in-place-maintenance-and-logical-repair), without a new family, version or dated correction stream solely for repair.
Successfully rechecked R logical repair may update the same finding, bindings, relationship and limits truthfully under the [rolling rule](../framework/rules/proof-audits.md#rolling-review-repair); genuinely new independent evidence needing distinct retention uses its appropriate same-topic version.
The optional writers reject new or changed formal input selections or review targets under `mathematics/computations/outputs/`.
Use exact retained inputs or the fixed J material that supplies the generation and verification basis. [Computation retention](../framework/rules/computations.md#retained-data-and-generation-materials)
The R writer and checkers validate the applicable declarations and locators.
Prepared formal R bindings follow that common responsibility at the actual inspected input and scope.
Task setup creates no E or operational link; actual selected ordinary execution prepares or reuses its local boundary, and a joint T has no E or direct S.
The optional Task coordination table declares task-type joint in every joint physical version, or one exact joint-task parent on an ordinary individual T under the [format](../framework/material-format.md#task-coordination).
Family type is invariant; omitted/changed joint declarations and either direction of same-family conversion fail before publication, preserving existing E and fixed contracts.
Revision reuses that E unchanged unless the agent prepares a separate applicable exact update; it never implicitly resumes a stop.

Develop substantive arguments directly in D or another responsible mathematical home.
A D may begin with author, title, question and scope; no result, Claim or prior review is required.
Continued programs and outputs belong in J.
Follow the [temporary-storage boundary](../framework/rules/organization.md#temporary-storage).

All parsed C decisions use open, proved or refuted and supported fields; old assessment wording remains ordinary source facts, without retired-state or historical-reading modes.
Genuinely new local formal review adoption uses R, whose findings own their actual agent relationship, exact input and scope.
Newly authored or actually revised formal findings declare their matching relationships at that finding scope, without demanding repairs to unchanged older findings in the same file.
For a genuinely new accepted C decision or completed T decision requiring review coverage, every actually selected R finding needs both its matching explicit relationship row and exact input bindings.
The shared table reader first recognizes a real header, adjacent delimiter and uninterrupted row block under the [declaration boundary](../framework/material-format.md#machine-readable-declarations).
Selected review readers then decode only the explicitly selected finding's data rows; isolated pipe-starting prose and orphan blocks declare nothing in selected or whole-container reading.
Real selected-row errors and malformed declarations within a requested whole table retain their ordinary errors.
Missing declarations do not fall back to `unknown`; explicit permitted historical/source unknown remains distinct, without requiring every finding to be independent or certifying mathematical sufficiency.
Claim navigation shows those findings separately, including missing declarations and source-only inputs, without an aggregate review grade or inferred mathematical verdict.
Navigation checks and captures its actual selector, decision, finding, binding, identity and necessary entrance/source metadata, without opening or querying native J payloads merely to display their exact declared paths/fragments/scopes.
Native output and fixed-input locators remain code text with optional links to real J entrances; missing payload is not bad navigation metadata, while broken nonempty selectors, missing decisions/findings, malformed bindings, protected targets and necessary metadata anchors still fail.
No row is silently dropped or blanket missing-file exception applied, and strict actual required-input reads, write/adoption checks and metadata-based stale-publication protection remain separate.
[Ordinary Claim labels](../framework/rules/claims.md#claim-role) use bounded title or prose edits without append-decision, select, proof-evidence reads or an assessment-comparison exemption.
Decision role fields, historical Claim modes and framework header fields are unsupported; their words may remain ordinary prose or examples.
Basic current C/T validity is independent of the optional new-decision list, which selects only actual new-date and acceptance checks.
Explicit select instead validates its chosen existing decision's current fields and references, preserving its actual date precision and evidence without treating reselection as a new review.
Selected-view checks use their actual prior view; a new decision anchor alone does not re-adopt a proof.
Actual acceptance or input changes retain the normal checks.
Removing only the retired field from an unchanged current decision is routine maintenance, without a new mathematical version, administrative decision or backfilled historical review binding.
Genuinely new C/T decisions require actual UTC minute timestamps: `YYYY-MM-DDTHH:MM`, without `Z`, numeric offsets, seconds or fractions.
A year, month or date alone or a value with a suffix does not satisfy new authoring, including a new decision about old mathematics.
The agent judges whether a mathematical decision is new; file/anchor addition and a missing Git preimage alone establish no new act.
Create/revise accept repeated --new-decision ANCHOR for optional checks of expressly chosen actual new decisions and review bindings; append-decision explicitly makes its supplied new decision.
Historical decisions retain real calendar precision and evidence through generic publication and all selected Git views without a copy marker or retrospective bindings.

## Current execution boundary

`execution.py check --task TASK_PATH` reports the selected local E's family identity, declared fields and exact local Task decision locator within its structural scope.
Its required Task decision must be a declared decision with one unique target under the [existing anchor contract](../framework/material-format.md#claim-and-task-decisions); a unique older decision may remain selected independently of the Task's current selector.
After a branch change, establish actual Task continuity and verify the decision and applicable local conditions before using E for execution under the [execution rule](../framework/rules/execution.md#responsibility-and-version-boundary).
There is no Git --view option or historical-state fallback; normal Task check/show/navigation and Git operations require no E and do not read execution state.
The agent maintains public Task E addresses as inline code under the [execution rule](../framework/rules/execution.md#mathematics-and-operational-entrances); ordinary Task operations do not scan body references.
Explicit Task/E decisions, selected-target classification and concrete file access retain their existing protections.
Prepare direct exact edits under the [execution rules](../framework/rules/execution.md), with the [current-E template](../framework/templates/execution/execution-run.md).
The interface has no event writer, history replay, authority inference or platform scheduler control.
Runtime notes under execution/runtime/ are not E; this selected check neither reads nor validates those notes or .venv/, and their absence or changes grant no authority or allowance.
The tools do not archive environments or create runtime notes automatically; explicit local maintenance needs no Task/E and preserves neighboring effective execution boundaries.

## Cross-repository intake

Intake is an [agent-completed receiving action](../framework/agent-actions.md#acquire-material-from-another-research-repository): read each selected file or unit and necessary context/candidates, judge what to retain, reuse, copy and adapt under current receiving rules, write actual receiving material and required provenance, and inspect the result and necessary direct consumers.
Verify the selected mathematics and claimed state for its intended use and the real original human and fixed-source facts, retaining exact content, useful failures, unresolved inputs and actual review limits.
Sender framework versions, current-format support or missing installation metadata alone do not bar adequate receiving preparation or require changing the source repository.
If the helper cannot handle a selected old filename, layout or input, report that interface limit and use an adequate ordinary path when necessary facts and a conforming local result can be established; its actual input and publication checks remain unchanged.
Keep per-unit original and transport correspondence in the existing one-operation provenance home without per-file approvals, checklists, receipts or duplicate accounts; format or tool success establishes no mathematical adoption, and later different-author corrections retain their own authorship boundary.
Ordinary file operations and existing registration/allocation mechanisms suffice without a dedicated command, prepared-text payload, mapping plan or uniform batch protocol.
The following payload and publication protocol applies only to callers choosing the optional helper.
Before receiving U through either ordinary file operations or this helper, the agent completes [acquisition for its inspected original](../framework/rules/literature.md#acquisition-before-u-reception) to its actual reused, obtained or failed outcome.
An actual failure is recorded at the responsible source home and directly reported to the human author with the work/edition, address when known, failure, availability and receiving limits.
The helper handles authored content and chosen bibliography; it neither fetches the original, imports sender-private source accounts nor certifies that the agent fulfilled those prior duties.

`material.py intake --source SOURCE --revision FULL_COMMIT --source-repository repoN --correspondence correspondence.json --selections - --instruction "Actual authorized scope"` reads the prepared JSON selection list from stdin.
This optional helper needs a Git executable and the selected full commit in a local Git checkout representing the identified public GitHub source, including its registered source repository name.
The receiving target may be an unnamed no-Git personal folder; source Git access supplies no target binding or naming requirement.
Ordinary agent-led receiving through authorized public fixed-source reads and file operations remains available without this helper or a Git executable.
Use the [complete acquisition-input contract](../framework/material-format.md#direct-acquisition) for eligible material/finding selections, bibliography targets, chosen U positions, exact expected-text edits or complete prepared text and retained provenance.
The command copies selected authored materials and bibliography, without citation-graph expansion or automatic adoption.
An explicitly selected actual independent finding in old L can be prepared in receiving fixed R with its true reviewer, targets, scope, relationship and limitations; retaining it as a current independent L finding is refused.
Whole historical L accounts and their unselected old rows remain readable, and historical operation validation does not retrospectively acquire that new-selection restriction.
R has no mandatory C target; the agent chooses actual necessary targets or limitations, including T-only and J-only findings, without selecting every binding or citation.
The agent prepares final receiving declarations, prose references and source limitations from actual source/local correspondence.
Supplied text and exact expected-text edits retain their final body without a full-document scan, automatic rebasing or source-context conversion.
A chosen explicit source address can be translated separately before the agent puts its result into an edit; intake has no --mapping body-rewrite input.
Background references neither discover receiving history nor query unrelated files or infer necessary mathematics.
Read the selected source and preserve useful facts about ignored originals, outputs and absent inputs at their responsible consumers; report actual unfinished work directly.
The helper records no unmapped-reference list and emits no completeness inference from missing automatic notices.
For U combinations, explicit qualified same-human correspondence may unite real different original names under one confirmed readable receiving author, retaining each source.author_name; declared distinct humans sharing one name remain incompatible.
Same-anchor explicit scopes retain their selected ranges and targets, and an occupied rolling combination may extend its selected original set with exact expected text and established correspondences rather than freezing the earlier set.
The private original store is excluded; retired source/holding/update inputs fail before private access or receiving publication.
Sender-local document links retain unacquired original-local context.
The selected bibliography edit preserves unrelated entries and effective directives under the [bibliography write contract](#local-source-retrieval-and-registration).
If bibliography preparation fails, intake stops before publishing any of the selected files.
Prepare the selected materials, bibliography and operation before the short lock, then recheck captured inputs and final U positions and publish them together.

Repeat `--include PATH` for indispensable chosen tracked J files; `--refresh-j` requests that explicit group's refresh.
`--refresh-j` permits replacement of selected files with the same registered original repository and J path/family, preserving fixed C/T/R/L.
A rolling U instead uses the same original correspondence and unit.expected containing the exact occupied receiving text; a later acquisition does not rewrite earlier operation scopes or create U snapshots.
For necessary computation data missing locally, an authorized research, repair or recovery task may use the existing generator and verifier and check the actual finite mathematical requirements under the [recovery rule](../framework/rules/computations.md#recovery-of-necessary-fixed-inputs).
Maintain selected tracked data or sufficient retained generation materials under the [retention decision](../framework/rules/computations.md#retained-data-and-generation-materials), with actual prerequisites, generated paths and command order.
Ordinary reads, navigation and intake do not implicitly execute that reconstruction.
Differing-byte replacement after receipt also requires adopted same-human authorship; a flag or chosen author alone does not authorize another human's correction.
The occupied group header, necessary acquisition evidence and native-file correspondence establish that identity; equal display names or the flag alone do not.
Same-original later revisions and onward transports remain eligible, with original and immediate transport identity recorded separately.
An explicit origin: current on lawfully maintained C/R/L/J or rolling U selects actual current-repository additions/repairs at that fixed commit and scope even when old acquisition matches its physical version/path/anchor or the receiving header is retained.
Operation-supported same-path maintenance needs no new version, acquisition event or self-referential Inputs; actual new physical C/T/R/L revisions retain their fixed acquired-input requirements, and origin.input remains specific to inherited R findings.
For current J selection, the group entrance and all explicitly selected native files use their actual paths and blobs in the current fixed snapshot, including new children and selected unchanged files; actual native mappings and group/per-file provenance remain coherent.
J main-material selection requires the complete actual `mathematics/computations/programs/<J>/readme.md` path; a nested README cannot replace it or become its `source_material` through a matching basename.
Select native documentation through the existing explicit file and mapping interface alongside that actual entrance, preserving its selected fixed-source bytes and per-file provenance.
Omitted files keep their existing correspondence, and an old acquisition selector on the current-selected group or any selected child is a conflict rather than an override; current origin cannot refresh an occupied group of a different original repository or path as the same original.
Retained old scopes use their actual source facts and necessary acquisition disambiguation; neither body differences nor an anchor match automatically decide inherited/current scope, and old operations remain unchanged.
Each selected file keeps its actual original revision; an omitted earlier input is not relabelled with a newer entrance's revision.
The operation uses the shared item origin as its default and adds `files[].original: {repository, revision, path}` only for different per-file facts.
If competing existing acquisition records leave an onward file ambiguous, its selection may supply `acquisition: {"selected/sender/file": "intake/Human/existing-record.json"}` for the actual record that acquired it.
Timestamps at any precision, filename or UUID order, Git history and matching bytes do not choose the current file correspondence; differing unresolved original facts require that explicit choice.
An explicit per-file original path belongs safely to the original J group, independently of transport or local filenames, through onward transfer and occupied same-original refresh.
New selected J anchors are checked against the proposed postimage; earlier operation scopes remain unchanged and do not require their old anchors in today's J.
The agent first reads the proposed changes and maintains necessary inputs and actual consumers under the [intake rule](../framework/rules/intake.md#homes-and-independent-reuse).
Intake performs no implicit public-Markdown consumer scan, automatic anchor veto or consumer notice, and an unrelated unselected edit does not invalidate its publication snapshot.
J intake receives only selected fixed-commit programs, necessary inputs and explanations under the [J receiving rule](../framework/rules/intake.md#computation-programs-and-inputs).
For a generation-based representation, select its actual tracked generators, base inputs and necessary validation explanations through the existing explicit file selection, preserving their per-file provenance.
It neither reads nor queries source outputs, copies or maps them, nor modifies destination outputs; output_attachments, including an empty array, is unsupported input.
The agent prepares useful sending-output references as source-only context, without output-byte claims or an unavailable attachment state; program receipt alone establishes no run, reproduction or review.
Prepared local references remain final text; actual explicitly chosen targets keep their applicable navigation checks.
Native code is copied unchanged unless its explicitly selected file_preparations supplies agent-judged permissible adaptation; file_map can arrange selected native children within the actual receiving J group.
The full manifest and input reads use literal selected Git keys and ordinary blobs, independently of missing, directory or junction objects at same-named sending worktree paths.
Fixed-view Reader/source_info and acquired-record validation use that view's identities, selected material and necessary file facts, including explicit local-revision inputs and onward provenance; a record's local paths belong to its owning repository/view.
Unselected operation items and historical J file lists establish no additional availability or byte-reading requirement, while a genuinely missing selected fixed input still refuses without worktree fallback.
Actual local import sources, receiving targets and Preparation/Batch publication retain Windows path, containment, reparse, occupation, expected-content and stale-input protections.
Preserve per-file originals and actual behavior/evidence limits; execute the actual acquired path and supply genuine cross-J dependencies through a separate reproduction action.
For an explicitly chosen address, the agent may use Reader.destination with exact source/local correspondence in the receiving source namespace, then put the result into a designated edit.
Intake performs no generated same-operation reference mapping or whole-file fragment fallback over body text.
Prepare C/T/R/L/J local.number and qualified author/repository correspondence under the [external format](../framework/material-format.md#local-external-identities-and-prepared-correspondence).
Any eligible text selection may supply prepared final local text or expected-text edits, with local kind, line, version and anchor appropriate to the content under [prepared receiving units](../framework/material-format.md#prepared-receiving-units).
Explicit source_author plus prepared selects ordinary raw R/L content without current-format parsing of its old review declarations.
For an actual selected finding, supply source_review with original reviewed_targets and any actually declared relationship under that input contract; its existing source account preserves original coordinates separately from the strictly checked receiving bindings, including on onward transfer.
Original reviewed_targets keep a source URI without any # separator in path and its fragment only in the separate anchor field; even equal duplicate fragments refuse at new input and selected-operation validation, while an empty anchor can still name an actual whole-file target.
Absent relationship facts remain undeclared rather than explicit unknown, and independently reviewed findings retain their actual relationship in fixed R without a new review or timestamp.
Prepared main materials, U and native text contain the agent's final receiving references and actual source limitations.
Intake preserves that body and only installs necessary true source identity fields in the main header; a matching supplied header and native prepared text retain their exact bytes.
Actual selected output paths retain directory, collision, expected-content, locking and recovery checks; body references add no queries or publication guards.
Declared mathematical inputs and review targets keep strict identity, file, physical-version and binding checks in the actual postimage.
An explicitly chosen address is classified before its applicable access, and logical original navigation remains read-free.
Needed S/D mathematics is adapted into its actual fixed home; a received T must be an actual necessary joint contract with no E.
A new receiving family or U position respects and advances its actual `material_next` namespace bound, including an explicitly chosen number; a fresh number below the bound is not free merely because its path is absent.
An established receiving correspondence keeps its number across later fixed versions or a selected rolling U update; only other fixed kinds use physical versions.
U numbering is independent for each source key and author, including necessary external source distinctions; different authors may each use U001.
Complete necessary mathematics, original single human and actual source/evidence facts are retained without whole-source-container or byte-equality requirements.
Splits and same-author combinations retain complete per-unit provenance in the one concise intake operation, without an inaccurate sole-source header, archive or second mapping registry.
For onward selection containing a local revision's additions, use the actual revising repository and fixed local-revision path/anchor as that selected unit's source, while keeping its earlier acquired input reference and original acquisition facts distinct.
The earlier source or review does not thereby supply the locally added argument or its review.
A selected finding in a later acquired-input R revision supplies an explicit origin choice: `"origin": "current"` for the current source, or `"origin": {"input": {"path": "EXACT_EARLIER_R.md", "anchor": "finding"}}` for a retained finding.
The latter locator must be an actual declared fixed Input in the same original family and must be covered by its existing acquisition; optional `origin.acquisition` chooses that exact earlier operation when needed.
The selected current anchor may differ from the input anchor; the agent judges the retained scope and correspondence.
That explicit onward origin.input choice is not an ordinary write.revise or reader argument; an ordinary revision changing a retained finding's anchor uses separate current-format Target rows under the [revision rule](../framework/rules/records.md#acquired-inputs-and-local-revisions), preserving targets, scopes, relationship and fixed input without inventing a new review or acquisition.
Missing, ambiguous, undeclared or uncovered choices fail rather than guessing origin from an anchor spelling, related Inputs or revision ancestry.
This transient helper input selects existing facts; the stored operation has only its ordinary source/transport, local and scope accounts.
New acquisition times use `YYYY-MM-DDTHH:MM` UTC, without `Z`, numeric offsets, seconds or fractions; genuinely date-only facts retain calendar precision and existing necessary full timestamps are normalized under the [timestamp rule](../framework/rules/workflow.md#new-record-timestamps).

## Personal import

Personal import is an [agent-completed action](../framework/agent-actions.md#import-ones-own-selected-content): read, judge, adapt and write the selected own content and necessary dependencies, then inspect the result and affected references.
The same entrance covers export preparation; neither a public Git source nor a preliminary commit is required.
Before choosing this helper for Task transfer, the agent completes the [Task-family and independent manuscript passes](../framework/rules/intake.md#task-and-manuscript-collection), including the selected fixed families' extant versions and actual project documents unless the human narrows the scope.
U contributes its necessary selected current rolling content and source-edition explanation, without other authors' units or a U-version inventory.
Concrete same-kind and cross-kind duplicates receive the [subagent comparison](../framework/rules/records.md#same-author-transfer-and-duplicate-comparison) before reduction and local-number allocation; unchanged text remains unchanged apart from necessary rule/address adaptation, confirmed reduction and affected consumers.
Ordinary file operations and existing registration/allocation mechanisms suffice without a dedicated command, plan JSON, complete dependency graph, full input snapshot or uniform batch transaction.
The following plan and publication protocol apply only when choosing this optional helper.
material.py import --source SOURCE_ROOT --plan PLAN.json [--author HUMAN] reads the [explicit own-content plan](../framework/material-format.md#personal-import-input); --plan - reads stdin.
The actual registered operator imports only that same human's selected content in ordinary local identities, with no external registration, source header, import-source record, intake operation, receipt or permanent map for own files.
Roots and explicit necessary dependency ids bound this helper's prepared traversal; repeated/cyclic nodes are handled once, without automatic family discovery, manuscript selection, reverse-consumer expansion or a whole U library.
Prepare every actual selected version and required project constituent explicitly when using it; the helper does not certify selection completeness, mathematical duplication or the two-pass judgment.
Its source is the supplied local-file preparation, so a selected fixed Git view must retain that view through adequate ordinary operations rather than current-worktree fallback.
Existing source/local entries, reuse, prepared edits and publication checks suffice without new fields, permanent source-number maps or an automatic transfer command.
Use source/local file entries for actual typed materials, chosen profile parts, manuscripts, native programs, data and constituents, and prepared final text or precise edits for adaptation.
For manuscript or presentation destinations, the agent establishes the actual single or expressly joint writing responsibility and transfer scope under the [writing rule](../framework/rules/writing.md#one-actual-document-and-selected-transfer).
The helper executes selected document paths without inferring exclusive ownership from another human's key prefix or parsing a joined writing label as group permission.
Typed mathematical materials still require the actual importing author, and profile destinations and selected source settings retain that human's ownership checks; selected paths, collisions, expected-content and stale-publication protections remain effective.
The helper requires UTF-8 text decoding for receiving paths ending in lowercase `.md` and checks applicable typed declarations; other constituents retain their byte-copy scope.
The agent checks ordinary attached documents' prose, actual references and mathematical content; decoding and declaration checks certify neither general Markdown structure nor reference completeness.
Ordinary document front matter remains ordinary file content, without a scalar mathematical-author requirement or general YAML parsing, including when prepared receiving text is supplied.
Actual typed source materials retain their source-author and provenance checks even at ordinary document destinations; an explicitly selected authored mathematical entrance also retains those checks for front matter from a noncanonical source filename.
Only the complete actual `mathematics/computations/programs/<J>/readme.md` path is the J group's authored entrance; native programs, configuration, data and nested documentation such as `<J>/docs/readme.md` inherit that identity without repeating a mathematical author header.
Personal import checks the actual source entrance for canonical native children and the actual receiving entrance for every native child, including nested README files with material-shaped text; a matching basename substitutes for neither entrance.
Native child bytes, including leading YAML document markers, retain their byte-copy scope from canonical or noncanonical source filenames, while actual canonical-source entrance checks and receiving-group validation remain effective.
This distinction follows the selected J entrance or child path, without a data parser, syntax-based type inference or new permission field.
Prepared text changes no original identity fact, and typed receiving declarations and private-profile ownership keep their existing checks.
For an actual own maintained document with an incorrect extension spelling, prepare its canonical `.md` local path, correct contents and necessary direct references through ordinary editing or the existing explicit source/local and prepared-text interface.
Correct a prohibited public-to-private link as content maintenance as well; preserve actual source paths and fixed evidence, with no automatic case conversion or additional compatibility dispatch.
The helper reads necessary source author/origin/path and Task coordination/family-type facts separately from validating the adapted receiving result; obsolete source fields or an older Task layout alone require no source upgrade.
Existing fixed content is reused or given its appropriate physical revision; a differing rolling/profile/document target needs exact expected receiving text.
An explicitly selected own private settings file can retain internal section navigation, including a new file or exact expected update.
The agent keeps public prose free of private lookup links; explicitly selected address operations apply their actual private-target rules before access, and internal text selects no additional file.
Before reading a selected source profile, including for prepared text or edits, the helper derives its human name from the actual safely resolved source path and checks the importing human or an already established author_correspondence.
A directly selected source from either [private credential location](../framework/rules/organization.md#machine-local-locators) must map to a file below the exact `profiles/<author>/secrets/` prefix or to the exact retained `profiles/<author>/secrets.md`, using the importing human's canonical key.
The helper rejects alternate destination spellings and local aliases before reading the private source, even with prepared text or edits; this does not inspect credential content or decode literal filenames.
A reuse entry keeps an adequate actual local counterpart, including already-intaken own content, without conversion or duplication.
For a private local counterpart, the helper checks the actual receiving owner's identity before any read or cached return, without applying source-side correspondence.
Private source and receiving file roles take precedence over mathematical inference from names, including in final validation and reuse.
For a mathematical counterpart, reuse checks identity, applicable provenance and declarations, and reads adopted inputs such as the selected C/T decision's evidence.
For a reused review, an actual finding selection determines the target evidence to check.
An unavailable entry describes the real missing input, which the agent retains at its actual consumer without a stub or unsupported completion claim.
Foreign necessary dependencies use explicitly reached intake entries and retain their separate authors and required provenance; within this optional interface, neutral publication checks the final selected set before writing.
Shared publication checks the actual located write destinations for case-insensitive collisions before prepared content writes, including conflicting updates to one existing file, while retaining expected, exclusive creation and rollback protections.
Ordinary Task import reads no source E and creates no local E; actual selected execution preparation or handoff separately judges effective conditions through direct edits or the optional explicit execution input.
Existing E and effective stops/allowances remain protected; actually selected new execution preparation uses a non-running boundary, while a joint parent has no E.
For an ordinary T entry, `execution` supplies either `{"text": "complete final receiving E"}` or `{"edits": [...]}` applying exact expected-text edits to the source E under the [input format](../framework/material-format.md#personal-import-input).
With execution omitted, import touches only selected material and preserves any local E; explicit complete text reads no source E, while exact edits select their source bytes.
An existing receiving E is preserved byte-for-byte and is not overwritten by `execution`.
New execution preparation remains non-running; a real execution handoff, rather than material copying alone, stops the former writer before another takes over.
The helper checks the chosen E structure and exact local Task pointer without classifying history or deciding which conditions are effective.
The agent chooses the shared-parent, exact-local-parent or complete standalone-contract disposition from the actual collaboration scope under the [Task rule](../framework/rules/tasks.md#joint-tasks-and-participation).
The tool authenticates no human identity, certifies no preservation/deduplication or review applicability, resumes no research and claims no manuscript build.

<a id="personal-import-preparation"></a>
<a id="optional-file-checks-and-reference-preparation"></a>
## Optional selected-file checks

`material.py check-files` checks explicitly selected public files without installing them or discovering prose references.
The agent reads actual prose, prepares final text and verifies meaningful references and affected consumers through ordinary reading, search and editing.
Automatic reference preparation and its prepare-references command are retired, without a compatibility command or replacement preparation protocol.

Use positional canonical repository-relative paths, --files with a JSON array, or both; select a nonempty set without case conflicts.
Selected names are decoded file paths rather than URL aliases; protected metadata, secrets, concrete originals, execution and local environments retain their access boundaries.
Receiving and prepared roots keep ordinary directory, containment, spelling and reparse checks within their actual selected scope.
An ordinary outside ancestor named .codex does not make the selected root repository metadata.
JSON input rejects duplicate object keys; at most one of --files and --context may read stdin with -.

Without --prepared, check the actual selected receiving bytes.
With --prepared DIRECTORY, each selected file comes from that directory at its final receiving path, with no receiving-file fallback.
With --prepared --installed, read actual receiving files and compare them against those selected prepared bytes.
Missing or mismatched bytes are reported before applicable typed checks.
Ordinary files and native J constituents retain selected byte facts, while recognized material entrances additionally check responsible identities, declarations and required inputs.
A success does not certify body references, mathematics, source applicability, review sufficiency or a build.

S/T/U checks use necessary route or identity context without validating unrelated bodies or consulting local originals.
U context enumerates only the selected SourceKey directory and filters its author/original-source namespace before reading necessary sibling headers, without a whole-mathematics discovery dependency.
For U, simultaneously selected prepared siblings supply their selected headers, while necessary unselected receiving siblings supply binary-read identity headers only.
An unselected prepared sibling supplies no alternate context; real conflicts, invalid necessary headers and installed-byte differences retain diagnostics.
--context CONTEXT.json adds explicitly chosen necessary public view names, such as external registrations and selected intake metadata, without selecting their bodies for independent validation.
Explicitly selected config or people metadata supplies its actual prepared postimage.

```powershell
python -B scripts/material.py check-files mathematics/ledger/Alice_L_A0001_v1.md --prepared .tmp/receiving
python -B scripts/material.py check-files --files .tmp/files.json --prepared .tmp/receiving --installed
```

Use links.edit_text, addresses.plan/publish or ordinary file operations for complete final text or designated nonoverlapping expected-text edits.
No file movement or selected-file check automatically discovers or rewrites incoming or outgoing references.
The publisher retains actual selected-path, directory, occupation, case-collision, captured-input, exclusive-write and recovery protections.
For a fixed Git view, use that selected reader or an ordinary export and its necessary metadata, without a worktree fallback, Git initialization or preliminary commit.

The JSON result reports operation, selected-file count, errors and applicable notices without a persistent report.
Exit code 0 means its mechanical checks succeeded, 1 reports selected-file errors, and 2 reports invalid input or configuration; syntax errors retain argparse diagnostics.

<a id="local-source-retrieval-and-registration"></a>
## Explicit source retrieval and bibliography

The [literature rule](../framework/rules/literature.md#literature-acquisition) assigns work/edition identity, necessary source preparation, inspection and failure reporting to the agent.
Ordinary authorized reading, copying and selected retrieval remain available without a compulsory helper or JSON plan.
There is no local Artifact/Resource registration, registry_update, fingerprint, holding catalog or whole-store missing-source checker.

material.py fetch-source --url URL --format pdf --output .tmp/chosen/response.pdf fetches one or two supplied exact addresses with finite attempts and a timeout.
HTML uses --format html.
The helper returns requested/final URLs, byte length, format/decoding facts and real retrieval errors, without a digest, work/edition verdict or inspection assessment.
Inspect an unestablished response before using it as the selected original; HTTP success and a supported suffix do not identify the work.
Choose a file beneath root `.tmp/` for a disposable response or beneath the logical `mathematics/literature/pdf/` store for a retained original, such as `mathematics/literature/pdf/SourceKey.pdf` or `mathematics/literature/pdf/SourceKey/source.html`.
The helper rejects other destinations and occupied targets before retrieval and checks the selected format and applicable containment rules.
The retained store uses an ordinary ignored directory or a top-level junction to authorized private storage outside the checkout.
The resolver refuses a junction into the checkout before actual source access or retrieval.
Nested links, source-group escapes, broken mounts and protected paths retain their errors.
Clean up disposable response files under the [temporary storage rule](../framework/rules/organization.md#temporary-storage).

material.py bibliography --file entry.bib requires --existing-key KEY or --new-work, with optional --chosen-key KEY for an explicitly chosen new work.
It applies exact supplied fields through register_work and the existing short-lock/stale-entry protections, without source-file registration, source access or a new availability account.
Standalone updates, intake that selects a receiving bibliography, and explicit key renaming check the bibliography's ordinary repository path before any existence query or read, including no-op requests and rereads under the lock.
Key renaming keeps the ordinary path check through publication.
Standalone and intake bibliography edits preserve unselected entries and effective directives such as `@preamble` and `@string`.
An unchanged bibliography keeps its original bytes.
If a bounded edit cannot preserve existing content, the helper refuses before publishing and the agent can use ordinary bibliography maintenance.
The agent chooses same-work correspondence and actual publication fields under the [bibliographic boundary](../framework/rules/literature.md#bibliography-content); the helper performs no fuzzy field fusion.
The former register-source command, local-PDF/HTML registration, Artifact/Resource facts, source-version/URL/fingerprint parameters and account readers/writers are removed.
Necessary actual source locators, editions, page correspondences and continuing use restrictions belong in concise author sections of the source README; inspected mathematics and true checking limits belong in U or adequate C/L.
Simple retention requires no source-note entry, U, acquisition date or per-file receipt.

Before actual personal-import or external-intake delivery, the agent completes selected necessary original preparation to reuse, acquisition or a truthful failed outcome, reporting failures directly with work/edition, known address, reason and use limitation.
The optional helper does not certify completion and requires no confirmation field.
Same-repository reuse, including clone/pull/merge, prepares originals only for necessary further reading.
Startup, ordinary U checks/display/discovery, navigation, link maintenance and Git delivery neither query local source availability nor trigger downloads.
Logical source navigation remains read-free even when a source is absent; actual selected reading still reports real access/format failures.

## Shared publication

Family-number issuance, coupled identity registration and intake/U allocation use the OS lock at `repository/.lock`, as do explicitly selected navigation and bibliography helpers.
Ordinary bounded navigation and bibliography prose edits coordinate actual affected writes without universally requiring this helper lock or publication protocol.
C/T append/select and fixed-material revision protect their actual read, current-main check and publication with the same short lock.
The optional writer checks `--expect` by locator.
Prepared declarations, associations and decisions follow the [common preparation-input responsibility](../framework/rules/workflow.md#prepared-work-and-input-applicability).
For selected expected-content publication, a caller can hold the existing short write lock and supply the actual preparation input bytes and complete selected writes to `acme.core.publication.publish_files`, retaining applicable authorization and content checks.
A mismatch refuses that prepared publication for the agent to assess under the common rule.
An unselected candidate append reads fresh protected history and preserves every existing decision even when the selector has not changed.
Shared commands accept `--maintenance-wait SECONDS`, default 30; zero fails immediately.
Waiting is cancellable and emits one notice.
Re-read state after waiting; keep network, agent work and broad checks outside publication.
File existence alone does not indicate a held lock.
The shared publisher retains per-call atomic-write ownership information to recover a committed target even if its writer cannot return, while preserving competing targets and reporting any incomplete restoration.
This is an in-memory recovery aid for selected publication, without a persistent transaction record or an additional requirement on ordinary text maintenance.

## Source contents

After source preparation, the agent completes or reuses the selected edition's [searchable contents](../framework/rules/literature.md#searchable-contents) when a real contents list is supplied.
Use the common rule's PDF stem or complete native HTML path, retaining nested directories and the HTML extension before `.md`, and maintain its exact source links and necessary shared consumers together.
A useful source-edition explanation may link to a transcription, without an acquisition account or availability condition.
For example, `pdf/WorkA/source.html` uses `contents/WorkA/source.html.md`; use actual native anchors rather than inapplicable PDF page fields.
Source acquisition success does not certify transcription completion.
Contents are navigation, not U findings; keep the transcription's own edition identity and actual missing/unreadable coverage, with necessary comparison limits, without a shared account of U inspections or adoption.
Useful source-edition explanations and body-page correspondences belong in concise author source notes, while actual checking scope stays with U and mathematical adoption with its consumer.

## Scoped checks and bibliography maintenance

Use operation-local material, source and selected-reference readers for the explicitly chosen question and actual working files or Git view under the [check rules](../framework/rules/identity.md#explicit-material-checks).
Ordinary staging, committing and merging use native Git and agent inspection under the [delivery rules](../framework/rules/identity.md#submission-checks), without an aggregate history audit, preimage mapping or pass token.
The agent judges actual receiving, originals, contributors and author permissions from the real materials and instruction; useful business interfaces keep their own guards.
Material candidate enumeration precedes strict validation of the chosen kind, author/origin/kind/line sequence, selected family or actual Strategy ancestors and Task/E family.
Explicit full discovery/navigation still validates its complete promised scope.
Canonical external registration operations retain their row, allocation and necessary table-local correspondence checks under the [basic relation contract](../framework/rules/identity.md#explicit-material-checks).
Registration or selected-reference checks do not discover unchanged consumers or supply a consumer-coverage claim.
The agent identifies actual affected references and any coherent repair, choosing optional [selected reference reading](#selected-external-reference-reading) when useful.
For agent-led bibliography maintenance under the existing short shared lock, `acme.intake.addresses.rename(root, entries, mapping, files=[...], moves={"exact/source": "exact/destination"}, updates={...})` applies the prepared selection.
`mapping` uses complete parsed bibliography keys, retaining each supplied target spelling; only defined single-key `crossref` and `xref` values use the same exact lookup.
Key lists, mixed fields, file/URL values, other selected bibliographies and local references require explicit prepared edits; a shared prefix selects no work or file.
`moves` names complete repository-relative POSIX file pairs, including every selected source-store child, and preserves their bytes unless separately edited local text is supplied.
Each `updates` key names a selected Markdown, TeX, BibTeX or operation JSON file and supplies `{"edits": [...]}` or `{"expected": "complete original text", "text": "complete prepared final text"}`.
Edit spans use the [expected-text input contract](../framework/material-format.md#direct-acquisition); choose the actual local anchor separately from the bibliography key's spelling.
Prepare the selected operation item's local path, actual anchor and file/artifact correspondences together; the existing operation/material contracts validate the selected postimage before writing.
Affected U source-key namespaces include unmoved siblings and all same-batch targets after selected old positions are removed; cross-author/origin numeric occupancy and original-family continuity are checked before publication.
An explicitly mapped bibliography-key correction that keeps a U's human, original binding and unit number carries its old next-unissued bound, including retired positions, into the destination namespace while preserving monotone existing counters.
The agent selects actual citations, contents, writing records and local intake locators; literal examples and original-source/transport facts retain their exact scope and spelling.
Original/transport identities, revisions, paths, anchors, scope, availability and unselected items remain unchanged.
Only designated mixed-text citations, anchors and references change; selecting a file and key mapping performs no whole-body substitution.
Mixed bibliography notes and literal examples retain their original text unless explicitly edited.
The agent repairs actual active consumers and writing records; token lookup supplies no automatic active-citation refusal, completeness judgment or generic notice.
It does not infer unchanged mathematics, relocation equivalence or review transfer.
Valid J/E/intake maintenance emits no generic changed-file reminder.
Ordinary public-reference checks apply to chosen shared owners, enforcing actual private/protected targets before access while canonical logical original navigation remains read-free.
The same public-target entrance rejects execution/runtime/ and .venv/readme.md as machine-local runtime notes before resolution, existence, contents or anchor access, with a runtime-specific diagnostic rather than literature or E attribution.
Explicit selected-file, address and declaration operations reuse these role checks; ordinary body text does not create file access or publication guards.
Outgoing-link checks do not discover unchanged incoming consumers or report reverse-reference coverage.
The agent selects necessary incoming files and exact target locators through scoped searches and reading, then checks them in the requested view with the shared readers.

`acme.core.links.edit_text(raw, choice)` applies complete final text or designated original character spans with exact expected text and disjoint ordering.
`links.destination(document, href)` decodes one explicitly supplied address, keeping Markdown address escapes separate from a single URL decode and preserving native fragments.
It does not find that address in prose or read the target.
`acme.materials.runtime.Reader.destination(document, href, mapping=())` optionally translates that one explicit acme-source address through exact source/local rows, then checks the chosen local path role.
Correspondence rows use the receiving registered source namespace; the result supplies a local path and anchor for the agent's designated edit, without chaining mappings or rewriting files.
`documents.locator(path, value)` reads a simple single-line material field with a plain label, canonical URL-encoded target and no optional title or nested image.
Inputs reads those targets at the start of input lines, optionally list items, in its responsible section; prose, code examples and decorations add no input.
Bounded block and table structure, selected decision and finding checks keep their declaration contracts.
The shared declaration view reads block example boundaries at their physical positions, then handles inline code and comments within actual table blocks and explicitly chosen selector fields.
Unselected prose and link-title characters cannot hide a later Current section, decision, review table or exact anchor.
Heading lines and complete standalone HTML anchor declarations supply exact targets outside block examples; a heading's inline text is interpreted within that line.
An opening fragment, missing closing tag or non-standalone fragment supplies no declared target.
The shared responsible-section reader accepts LF and CRLF without rewriting the supplied source, including explicit revision Inputs and the limited Task coordination read used by raw-source preparation.
Writer section updates, review binding offsets and local E tables reuse these responsible positions without restoring whole-body link discovery.
`validation.validate_locator_targets(locators, read)` checks explicit required files and unique Markdown anchors in the supplied view.
`validation.validate_navigation_targets(root, owner, locators, read, planned=())` checks only explicitly supplied navigation targets and can return their operation-local guard.
It preserves an actual directory's role, including a .md suffix, and logical original navigation performs no mount, existence, byte or native-anchor query.
Actual selected target paths retain protected/private roles, single-decoded Windows source-prefix alias refusal and ordinary containment before access.
Creating, reading, importing, receiving and publishing material do not discover targets, build guards or infer source limitations from whole-body links.
The agent chooses necessary consumers and addresses in the actual view; neither tool success nor byte equality certifies reference completeness.
The agent applies fixed-version and actual-review obligations under the [common maintenance boundary](../framework/rules/records.md#substantive-material-retention).
These explicit checks are not Git prerequisites and perform no delivery operation.

### Selected external reference reading

For explicit external-reference checks, use the existing Git-view reader and `acme.checks.scoped.external_references(tree, selections)` with an in-memory mapping of chosen repository-relative paths to field lists.
For example, with `root` bound to the actual checkout and the operation path chosen from that repository:

~~~python
from acme.core.git_views import Tree
from acme.checks.scoped import external_references

with Tree(root, 'INDEX') as tree:
    report = external_references(tree, {
        'mathematics/claims/author1_repo1_C_F0007_v1.md': ['identity'],
        'intake/Bob/Bob_I0001.json': ['transport.repository', 'items[0].source.author'],
    })
~~~

Use only actual selected paths; `WORKTREE` or an exact commit selects that postimage without an index/worktree fallback.
WORKTREE enumerates candidate names without eagerly querying every candidate's metadata or shape; actual selected or necessary reads retain ordinary-file, containment and availability checks.
Consumers first select their necessary namespace, family or other context, then qualify candidate files; deleted unselected WORKTREE candidates supply no current file or occupation.
`Tree.existing(candidates)` performs that scoped qualification while `bytes` and `header` keep selected reads strict, including declared inputs, malformed necessary headers and access errors.
INDEX reads only an unambiguous stage 0 for each selected or required path, so unrelated unmerged paths do not block a healthy selection.
An unmerged selected path or necessary configuration, registration or other input reports its actual path's conflict without choosing another stage or view.
For Markdown, select only `identity`, which reads the necessary header/prefix and original-author correspondence; whole-document source_links discovery is retired.
For intake JSON, choose `transport.repository`, `items[N].source.repository` or `items[N].source.author`, with actual zero-based item indices; attachment-status fields are not a supported selection interface.
Selecting `source.author` includes its necessary repository association and qualified original name; other operation fields remain outside that selection.
The shared JSON reader decodes the chosen object before field selection, so ordinary and Unicode-escaped spellings agree.
The result's `files` counts selected objects, `fields` counts checked identity/provenance entries and `checked` lists their actual path and field.
Neither these counts nor a PASS covers free prose or unselected consumers.
This optional callable does not run full material/proof or intake-object validation, reconstruct old J objects/anchors, inspect private source bytes or create a durable selection record.
These optional readers impose no prerequisite on ordinary Git operations; an actual whole-index or whole-library request retains its full stated scope.

### Explicit selected source reading

The agent chooses a concrete work/edition, file and necessary check under the [source rule](../framework/rules/literature.md#selected-source-checks).
Use the actual ignored logical original path through core.paths.source_path when physical access is selected; it resolves only that chosen store/file under its containment and shape contract.
Source bytes may be inspected with suitable available tools under actual authority; native HTML fragments, completeness and mathematical applicability remain agent judgments.
A concrete access, format or content problem is reported at its actual selected scope without a routine whole-store inventory, registry or fingerprint comparison.
Ordinary U display and logical source navigation perform no source-file query, availability warning or holding enrichment.
Actual shared bibliography, materials and intake records retain their explicitly selected Git views; source originals are machine-local files outside those views.

## Declaration and privacy checks

The [bounded declaration parser](../framework/material-format.md#machine-readable-declarations) prevents code, comments and HTML examples from supplying real decisions or review coverage.
Visible mathematical cells, escaped pipes and scope whitespace retain their meaning.
Structural checks do not establish mathematical sufficiency.

Public link and material-input checks apply their existing address decoding and normalization, then classify `profiles/<author>/secrets/`, every descendant and retained `profiles/<author>/secrets.md` as [private profile targets](../framework/rules/organization.md#machine-local-locators) before target-state queries, cached-data return, content reads or anchor lookup.
Explicitly selected filenames and fixed Git keys retain their literal identities without another URL decode.
The checks report the same private-target public-document error and request inline-code lookup instructions, independently of target existence, readability or encoding.
Ordinary public anchors and tracked/staged-secret publication errors retain their checks.

Public Python consumers use the callable [core.public_reads.Reader](acme/core/public_reads.py) around their selected read or target-query callback; `select(paths)` qualifies all explicit owners before family discovery.
Its default literal-key interface rejects unsafe or absolute local keys before the callback; `Reader.for_repository(repo, callback)` applies the existing repository-relative normalization before classification and any cache lookup, defaulting to the repository's selected reader when the callback is omitted.
`public_reads.View(tree)` guards selected bytes, headers, JSON, candidate qualification and explicit name-membership queries, and prunes private or unsupported names from enumeration without changing the raw snapshot or reinterpreting fixed keys through a worktree.
The facade exposes the selected root, ref and close operation, not arbitrary raw query methods or caches.
The material runtime's `Reader.read` is public, including cached reads; inject a prepared or captured callback through `Reader(repo, raw_read=callback)` rather than replacing its guarded `read` method.
Public intake uses `GitSource.public_view()` for selected source reads, availability and onward source views; the generic `GitSource.read`, raw Git trees and publication snapshots remain available to their existing explicitly authorized private purposes.
Own-private import retains its separate ownership, placement, same-file-navigation and exact expected-content checks, without a public-consumer private-access override.
These interfaces protect recognized path roles; they neither scan arbitrary bytes for credentials nor provide OS/process isolation.
Explicitly authorized resource use may still read only its needed private setup.
