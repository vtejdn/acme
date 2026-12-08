# Repository Organization

Directory names use short lowercase English words without spaces; registered citation keys keep their case.

The root README is an entry point.
`framework/` owns portable rules/templates, `repository/` owns repository identity and human registration, `profiles/<human>/` owns applicable personal choices, and `mathematics/` owns research.
`execution/` is persistent local state, ignored by Git and excluded from framework copying and temporary cleanup; prepare a stable E only for an ordinary Task actually selected for local execution.
Its on-demand runtime notes have a separate [machine-local purpose](#machine-local-runtime) and create no Task or E.
Joint coordination Tasks have no E, and destination execution state is preserved when copying framework files.
`intake/<initiator>/` holds concise operation provenance.
The shared `intake/reuse-repositories.md` index locates public mathematical resources; discovery entries are navigation, separate from acquired-source identity and operation provenance.
Classified runtime tools belong in `scripts/acme/`, with thin command entries in `scripts/`.

Keep `mathematics/readme.md` as a short, stable directory entrance to Tasks, Claims, strategies and their responsible materials.
It carries no rolling cross-Task progress narrative or refresh/completion-edit duty.
An index is needed only to navigate a growing collection of actual research materials.
For such a collection, the directory readme explains its purpose, governing rules and use, while the index locates the actual materials.
Reuse an adequate responsible catalog instead of adding another list of the same objects.
Fixed framework, rule, function, configuration and profile explanations, readme-only or single-document directories and rolling drafts need no index.
A growing presentation collection uses the root and actual-author readme/index pairs, while an individual document readme keeps its substantive content; neither arrangement requires an index in every directory.
Indexes confer no mathematical, review, lifecycle or execution authority.
No directory classifier, exhaustive directory register or mandatory index in every folder is introduced.
A directory's existence alone requires no README; create one only for a distinct necessary purpose, keeping operative rules at their governing framework homes.
Current execution state and necessary still-effective conditions belong in E under the [execution rule](execution.md#current-contents-and-retained-limits), with actual defaults selected by the [personal-policy rules](preferences.md).

Do not duplicate authority: current assessments live in exact Claim/Task decisions; statements and proofs in their materials; reviews in audit records; shared bibliographic fields in mathematics/literature/references.bib, useful author edition/source notes in source README and inspected mathematics/limits in rolling U or adequate C/L.
Actual host paths, private resource locators and secret values are not shared framework defaults.
Link the responsible record when summarizing it.

## Reader-oriented prose

Write maintained prose so its intended reader can understand and assess the actual content at the requested scope.
Choose context, explanation and organization from the actual audience and purpose, preserving necessary precision, evidence and qualifications.
Agent-facing instructions and structured records remain concise and functional at their responsible homes; they need no teaching narrative or manuscript-specific records merely to satisfy this principle.
Judge understanding from the actual text and its necessary references, rather than word counts, heading patterns, explanation length or successful compilation.
Use the [common mathematical writing defaults](writing.md#common-mathematical-writing-defaults) proportionately for authored mathematical exposition, without imposing manuscript-specific files, builds or review arrangements on every material.

Use English as the default academic working language for reading and writing within the [repository writing-language rule](#repository-writing-language) and its stated exceptions.
Necessary sources in other languages remain usable with their authentic meaning, edition facts, attribution and exact quotations preserved.
Judge source applicability from the actual source need rather than language alone.

### Mathematical conversation

Use established mathematical terminology and notation in a natural, direct discussion between mathematicians.
Keep the actual objects, necessary assumptions and distinction between established conclusions, intuition and speculation clear.
Choose explanation, definitions and shorthand for the actual exchange without imposing manuscript formality, repeated definitions or a fixed response pattern.

Follow the actual human request for conversation language; retained repository notes still follow the [repository writing-language rule](#repository-writing-language).
Use [applicable personal communication and writing guidance](preferences.md#personal-communication-and-writing-guidance), including shared terminology and advisory notes within the effective choices and their actual scope.

## Repository writing language

Use English when writing or substantively revising repository prose, except in non-English editions of the user manual and instruction examples.
Write each localized edition in its own language.
This rule applies to blueprints, reports, code comments and Git-ignored local notes.
Preserve exact source evidence, including original quotations, and follow the [existing preservation and adaptation rules](records.md#receiving-and-adapting-selected-content) for acquired material.

Use Alice and Bob for generic example people in maintained framework guidance.
Preserve actual human identities, source facts, quotations and copyright notices rather than treating them as placeholders.
This is agent-owned editorial maintenance, without a name linter or automatic identity rewrite.

Apply an author's writing choices within this rule.
Use the adopted language of an existing manuscript or locally maintained publication page to guide reading, review and preservation of its existing prose.
Use English for new review comments on those documents and for substantive revisions of their prose.
For edits limited to links, paths or version numbers, preserve the surrounding prose.
If a necessary substantive edit cannot satisfy this rule within the authorized purpose, preserve the affected passage and resolve the specific conflict with the author under the [instruction scope rule](preferences.md#instruction-scope).
Complete independent authorized work.

During setup, preserve the human's exact project display name and abbreviation in the root `readme.md` heading, using Markdown escaping where needed for faithful rendering.
Preserve the human's exact attribution name in the project notice in `LICENSE`.
Write the surrounding explanatory prose in English and follow the existing rules for [project names](identity.md#repository-names-and-use-environments) and [project notices](identity.md#project-notices-during-setup).

## Sentence-oriented source layout

Write maintained natural-language prose with one complete natural sentence per physical source line by default.
Start the next complete sentence on a new line.
For a sentence that is too long for comfortable source reading, break after suitable existing punctuation and keep that punctuation on the preceding line.
Choose breaks from the actual sentence and logical relationship, without changing words, adding punctuation or dividing an indivisible expression.
Do not wrap at an arbitrary column, word or citation boundary; there is no mandatory character count.
This concerns saved physical lines, not an editor's visual soft wrapping.

A single source newline normally continues the same paragraph; a blank line separates paragraphs.
Preserve paragraph boundaries, explicit hard breaks and language-specific whitespace.
The rule applies to framework documentation, research prose, mathematical statements and proofs, reviews, manuscripts and explanatory list bodies.
Preserve hypotheses, quantifiers, argument relationships, decisions, review scope and attribution.
Substantive changes follow their own authorization, version and review rules.

- Keep inline mathematics, code, commands, citations, link targets and other indivisible expressions intact.
  Surrounding prose still follows the sentence rule.
- Displayed mathematics follows its mathematical and typesetting structure.
  A formula can complete a sentence introduced by surrounding prose; preserve its punctuation and logical connection.
- Programs, fenced code, verbatim regions, comments, string literals and structured data follow their native syntax.
  Authored prose outside these regions follows this rule.
- Headings, short labels, declared fields, bibliography entries, link definitions and Markdown table rows retain their structure.
  Do not break a row or use a structural container merely to avoid prose layout.
- List continuations retain indentation and item boundaries.
  Preserve Markdown hard breaks, HTML structure, TeX comments, command boundaries and meaningful whitespace.
- Authorized receiving preparation follows the common [adaptation rule](records.md#receiving-and-adapting-selected-content), preserving necessary mathematics, human authorship and actual provenance without source-format or whole-copy constraints.
  Faithful quotations or transcriptions retain necessary source layout; local introductions and commentary follow this rule.
  Generated numerical output and third-party formats are outside prose migration.

Every editing agent, including a coordinating agent, inspects the actual new or changed prose before delivery.
Check sentence and paragraph boundaries, suitable punctuation breaks and the relevant document syntax.
Role permissions still apply; this rule does not grant access to another role's protected documents.
Encode chosen sentence boundaries directly in templates and prose-producing writers.
Mechanical tools may apply explicitly chosen line changes, but cannot decide sentence completeness or mathematical equivalence.
Do not introduce a sentence parser, punctuation splitter, semantic layout linter, compliance register or approval step.
Neither a passing tool nor a newline-only diff establishes preserved meaning.

<a id="machine-local-locators"></a>
## Durable locators and private setup

Use repository-relative program/data paths and document-relative links in durable public content.
Obtain the actual checkout root from runtime context; do not hardcode it or add a second root setting in secrets.
Private settings and local original holdings remain local and do not travel through normal Git collaboration under the [default collaboration scope](identity.md#collaboration-maintenance-and-conflicts).
Do not assume another human's private settings or private originals exist in the current human's local working copy.
The default home for repository-managed credentials, sensitive access parameters and private resource locators is the ignored `profiles/<author>/secrets/` directory, including SSH private keys and related authentication material, inbox logins, account passwords and API tokens.
Here `<author>` is the responsible human's actual profile key, not a literal directory name, display name, remote account or identity inferred from a Git signature.
Choose resource-appropriate filenames and formats without a required schema, index, README or inventory, and create a directory or file only when actual authorized private setup needs it.
An existing ignored `profiles/<author>/secrets.md` remains private and may retain its selected setup, without becoming a second recommended default or requiring relocation or a new fallback reader.
This portable private-home convention does not make actual host paths or private values shared defaults.

When an authorized resource-dependent operation needs authentication material not already supplied by an adequate working connection or explicit private configuration, consult the responsible author's relevant setup in this directory before declaring it absent or requesting replacement.
Use a known resource file when available; any necessary local discovery is limited to locating that operation's setup, not reading all credentials or searching the machine.
Read only the material actually needed and authorized for that resource.
Reuse adequate SSH agents, native SSH configuration, OS credential stores, browser sessions and host-managed OAuth connections without exporting or duplicating their secrets, relocating working native stores or replacing their authorized settings merely to populate this directory.
The convention grants no access to another author's setup, registration authority or permission to generate keys, log in, broaden grants, reset accounts or change persistent client configuration.
Missing or inaccessible setup limits only the dependent work, without establishing credential expiry, blocking unrelated work or creating a new permission gate.
Raw inbox submissions and backups retain their [authorized private storage](public-support.md#collect-and-retain-returns); original literature, research materials, nonsensitive runtime notes and message archives keep their own responsible homes rather than becoming credential-directory contents.

Public guidance uses inline-code lookup paths and necessary resource-relative suffixes, never Markdown links to either private location or copies of private values.
A public Markdown address to `profiles/<author>/secrets/`, any descendant or `profiles/<author>/secrets.md` is a public-document error, independently of file type, author registration or tracked status.
Apply the existing address decoding and normalization before content or anchor access, with the same private-target diagnostic whether the target exists, is absent or cannot be read or decoded.
Explicitly selected filenames and fixed Git keys retain their literal identities without another URL decode.
Ordinary public traversal, link checking, extraction, rendering, default material transfer and common-framework copying exclude both private locations before content or anchor access.
These public boundaries preserve explicitly authorized reading of the responsible human's own private settings, same-file internal navigation and exact expected-content updates; private body text selects no sibling file or another author's setup.

Installation, upgrades and framework copying exclude source credential trees and retained private files while preserving the destination's private setup, without placeholder secret files or directories.
An ignore rule does not untrack an existing file, prevent forced staging or repair prior exposure.
Tracking or staging credentials for public delivery is a publication error.
When an authorized operation encounters relevant tracked or staged private paths, preserve local contents and use native Git within that operation's authority to correct only those exact index entries and exclude them from the deliverable.
Do not delete local files, reset unrelated index entries, rewrite history or rotate credentials merely to change the storage default.
Report any actual prior disclosure without reproducing the secret; further account or history operations require their applicable authority.

Source PDFs keep the logical `mathematics/literature/pdf/` entrance and flat filenames.
The entrance is an ordinary directory or one top-level directory junction, and its files remain local only, excluded from Git/GitHub and cross-repository intake.
Original HTML and explicitly retained related files use contained canonical work-key groups under the same entrance, following the [source-storage rule](literature.md#original-html-sources).
General traversal, copying, publication and cleanup skip the whole source mount; group access does not make it a C/T/J output home.
A needed durable external mount target belongs only in private setup.
Concrete source operations use real paths for resolution, containment and junction checks; generic public links retain logical source navigation without resolving or reading the mount.
Local navigation rejects Windows source-prefix/ancestor and protected-component aliases before target access under the [source rule](literature.md#local-pdf-storage); normal material operations inspect their actually selected paths without resolving an unselected source root.
Fixed Git names, source URIs and recorded original paths retain their literal identities, independently of local Windows refusal rules.
An acquisition record's local paths belong to that record's repository and selected view; reading it from fixed Git does not select the same-named physical checkout objects.
Necessary fixed inputs use their selected ordinary Git entries and blobs, while actual local source and receiving operations retain containment, reparse, occupation and stale-input checks.
Do not serialize host values into public reports.

Record relative commands and the runtime/dependency details that affect actual reproduction, instead of installation paths.
The [computation rule](computations.md) gives no generic execution-environment archive duty.
Normalize historical installation/root portions while preserving necessary relative suffixes, program/argument identity, dates, outcomes, parameters, payloads and limitations;
identify normalized commands as such, without claiming a new run or literal original argv.
Discard obsolete host locations without creating a secrets inventory.
Public URLs/DOIs, original source identities, quoted source text, fictional controls, mathematical notation and agent names retain their actual roles.
Locator cleanup does not rewrite Git history or weaken fixed-mathematics preservation.

<a id="machine-local-runtime"></a>
## Machine-local runtime notes

Installation, initialization, environment probing or a successful local command does not authorize adding this machine's interpreter, virtual environment, OS or system-software versions, installation status or tool locations to the root README, AGENTS, common framework rules, shared configuration or other public entrances.
Relative paths and nonsensitive values remain machine choices rather than portable requirements.
Maintain actual framework runtime requirements in the responsible public tool documentation from implementation and verification; one machine's version or failed interpreter supplies no minimum-version rule.
Preserve project prose and genuinely portable reproduction requirements when adapting an actual machine-specific paragraph, rather than replacing a whole README or scanning the library for keywords.

Use `execution/runtime/readme.md` only when this working copy has a continuing need to retain nonsensitive runtime choices, tool entrances, necessary commands and actual limits.
Reuse the ignored, persistent execution directory without synchronization, placeholders, a machine identifier, fixed fields or an environment inventory.
Organize concise notes by actual purpose and state necessary command working directories, obtaining the repository root from runtime context without a second root setting.
Native Git configuration, checkout binding, environment metadata and dependency files keep their existing homes; runtime notes do not mirror them or private resource values.
Useful author source notes, E conditions and personal research or writing choices retain their own responsibilities.

The actual virtual environment belongs to `.venv/` and its native environment tools.
An optional `.venv/readme.md` is only an environment-specific explanation when one is needed, not a required file or the sole durable home for necessary choices.
Avoid duplicate facts in it and runtime notes; before an authorized environment removal or rebuild, retain any still-needed information at runtime or another adequate home.
No environment or note is created merely to fill a directory.
Keep portable dependencies, build inputs and tool conditions that affect mathematics, results or reproduction at J, the manuscript or another responsible public material, rather than hiding them in local notes.

At actual tool use, reuse sufficient available capabilities and read only the relevant runtime notes and actually needed private resource setup under the [common lookup rule](#machine-local-locators).
Direct invocation of a selected interpreter is sufficient when suitable; activation, a new environment, a complete inventory and a fixed preflight sequence are not prerequisites.
Missing notes are normal, and a resource failure limits the affected work without authorizing a system installation or blocking independent authorized work.
Maintain a continuing choice or repair a stale entrance only when needed, without probe history, routine timestamps, fingerprints or duplicate accounts.
Temporary diagnostics and installation output use the normal reply or existing temporary storage and creator cleanup, rather than becoming runtime history.
Move a duplicated nonsensitive choice from private setup only when actually maintaining that item, without a bulk private-file migration.

Creating or maintaining runtime notes is local setup or maintenance, creates no Task/E and grants no research start, resumption or allowance.
E keeps its flat Task-family address and selected check; runtime is not E and is not recursively validated with it.
Local cleanup handles the selected notes or environment, preserving neighboring E files and their effective stops and limits rather than clearing execution/.
Installation, upgrades, framework copying and default material transfer exclude the source's entire execution/ and .venv/ while preserving the destination's E, runtime and environment.
A new clone normally lacks these local files; prepare actual resources rather than restoring another machine's settings from Git or a sending worktree.
An explicitly authorized personal backup or move uses ordinary selected file operations, without an environment synchronization or relocation mechanism.

Public lookup guidance uses inline-code paths; public links into execution/runtime/ or to .venv/readme.md are refused by normalized role before target resolution, existence, contents or anchors.
This public-reference boundary leaves explicitly authorized local reading available and does not turn every ignored path into a prohibited byte target.

## Material Responsibilities

Before selecting or creating C/J/R/L/U or another mathematical/evidence home, apply the [common content decision](records.md#substantive-material-retention).
Reuse adequate existing content, preserve unique necessary mathematics and evidence, and remove redundant routine process only after consumers are coherent.
Directory organization and valid links do not establish this content judgment.

Strategies own the current mechanism, optional parent, allocation and route lessons.
Reusable arguments, failed findings and reviewed constructions remain in their responsible mathematical materials.
Search and cite these by the actual conclusion and applicability; no separate method type or mandatory feedback workflow is used.

Retained computation programs, verification programs, required original inputs and concise accounts use `mathematics/computations/programs/<J>/` under the [computation rules](computations.md).
Replaceable computation files use the Git-ignored `mathematics/computations/outputs/<J>/`.
Apply the [direct clearing rule](computations.md#clearing-local-computation-outputs) once applicable local adaptation is complete and the directory is idle.
Before adopting a computational result, retain necessary tracked native data or sufficient generation and verification materials under the [computation-retention decision](computations.md#retained-data-and-generation-materials).
Temporary pipeline data stays in the output home with explicit dependencies and command order, and authorized reconstruction follows the [input-recovery rule](computations.md#recovery-of-necessary-fixed-inputs).
Both homes preserve the same registered J identity, including receiving authorN/repoN and the established receiving serial for acquired groups.
The collection entrance/index remains at `mathematics/computations/`.
The program README links fixed inputs and shows generated paths as code, with the prerequisites, command order and verification scope.
Generic discovery and common-framework copying skip live output.
Explicit contained reads and selected transfers retain their own scope.
Use local output for disposable logs and checkpoints, and keep indispensable continuation state in the responsible fixed input home.

Source inspection belongs in mathematics/audits/literature/.
Project Claim statements, selected assessments and arguments belong in C: select the actual reasoning in the same or another applicable fixed C.
L retains exploration, useful failures, comparisons, syntheses and ordinary checks needed for that discussion; important substantial arguments belong in C and formal project-review findings of every agent relationship belong in R.
Independent project-review accounts belong only in fixed R under mathematics/audits/reviews/, with exact inputs, scope and relationship.
Source U inspection supplies no adopted project-proof review.
All L materials live in mathematics/ledger/, including literature-related L.

The canonical bibliography is mathematics/literature/references.bib.
Definition entries point to authoritative formulations under the definition rules.
Use the [writing-home rule](writing.md#projects-and-documents) for manuscript and presentation projects, including single-writer, explicitly joint and Task-free assignments; writing association grants no Task/E authority.
An explicitly user-designated talk or presentation home preserves its actual path and follows the same writing, source, build and review duties without requiring a new Task or research identity.
Document navigation may connect related writing, while authoritative mathematical evidence remains independent of mutable writing outputs in every such home.
Own Tasks and selected manuscripts use personal import; intake excludes another human's ordinary Task/E authority and manuscript projects, with a narrow necessary joint-contract exception.
Project titles belong in the README.
Link to the responsible claims and reviews.
Their writing choices do not change those assessments.

Writing choices follow the [four-layer hierarchy](preferences.md).
Source observations remain in adequate U or compact source-reading accounts; complete U/C/L definitions are registered through the concept index, and manuscript-specific choices stay with the manuscript.

## Material maintenance worklist

Use `mathematics/maintenance.md` as the sole worklist for continuing conformity issues and concrete outstanding literature preparation under the [common worklist contract](records.md#sole-rolling-worklist-and-current-edits), and `mathematics/messages.md` for mathematical correspondence under the [coordination rule](records.md#shared-mathematical-coordination).
Use `mathematics/erratum.md` for substantive mathematical issues in this repository's materials and keep external-literature findings with their responsible source evidence.
See [Mathematical issues and reliance](records.md#mathematical-issues-and-reliance).
They are distinct shared rolling Markdown files, without mathematical material numbers, a whole-file mathematical author, empty initialization templates or extra Task/E.
Create each only when actual content needs it; keep mathematics/readme.md navigation to those files that actually exist, with code-form lookup paths in the action guide before creation.
In Git they are normally tracked and synchronized with authorized related work; local personal use without Git requires no Git initialization or remote setup.
Installation, upgrades and framework copying exclude all three source coordination files and preserve destination files and contents, without empty-template replacement.
Established maintenance/erratum files remain at zero bytes only when all recorded portions and necessary continuation scope have been resolved under their affected-author rules.
Established messages may become zero bytes only after authorized removal of all originals and completion of necessary unresolved entrances and follow-up; reading or replying alone does not remove an original.
No empty file certifies whole-library correctness or is required for Task completion.

The sender's `profiles/<human>/message-archive.md` is created only on a first actually authorized archive, without precreating authors' directories or placeholders.
It retains the original shared visibility and normal authorized Git synchronization; other profile files keep their applicable visibility, while `secrets/` and an existing `secrets.md` retain their private boundaries.
Historical mail is neither personal policy nor automatic startup or independent-review context, and its original retention and necessary locator repairs follow the [archive rule](records.md#author-message-archives).
Installation, upgrades, framework copying and default material migration exclude source authors' archives and preserve destination archives; a separate actual personal-archive transfer instruction retains its own selected scope.

<a id="temporary-storage"></a>
## Temporary Operational Storage

Use only root `.tmp/` for repository-managed disposable operational work; root `tmp/` is retired.
Create a purpose-specific child only when needed.
Permitted uses include isolated framework/Git/installation fixtures, deliberate corruption controls on copies, one-time migration helpers, transient diagnostics and derived PDF text or page images used by a tool.
Source PDFs, research programs, mathematical outputs and continuing proof drafts keep their responsible homes.
A derived extraction is disposable only when its source remains available and any useful finding is recorded where it belongs.

Ordinary mathematics needs no temporary-directory stage.
Create or reuse a responsible D at the start of a substantive argument, stating author, title, current question and starting scope.
No result, Claim or completed review is required.
`python scripts/material.py create --kind D --line G --file -` reads the starting text directly from stdin and returns its allocated path.
Reviewers read that material directly.
Continuing arguments use D; reusable or continued programs and their outputs use J; substantive findings, failures and source observations use the applicable mathematical material.
Small interactive trials need no new material merely because they were run.
Status is stated by the material, not by moving a file out of `.tmp/`.
No current proof, review, reproduction command or handoff may depend on a file that exists only in `.tmp/`.

Files placed in `.tmp/` are one-use operational inputs or byproducts.
The creating operation/session deletes them immediately after that use, including after failure once the needed diagnostic has been extracted; cleanup normally completes before the operation returns or the session hands off.
Do not leave them for a later research round, possible reuse .
Use automatic cleanup/finally where practical; after an abrupt interruption, the responsible session removes its abandoned temporary work when it next resumes.
Reusable tools and necessary findings belong in their responsible locations instead of being retained here.

Delete only the creator's own completed or abandoned work, not another active session's files.
No cleanup approval, temporary-file registry or per-file report is required.
Before cleaning pre-existing temporary content, distinguish unique necessary material from already incorporated copies and disposable tooling.
Historical mentions do not require retaining a duplicate; preserve the event and actual review scope without promising that an obsolete temporary path remains available.

OS-managed temporary directories, third-party caches, atomic-write siblings, J-local progress and manuscript build directories retain their actual technical roles.
They are not alternative root scratch areas and need not be forced into `.tmp/`.
Temporary contents are neither committed nor copied into the official framework starting repository.

Manuscripts consume mathematical evidence, may change freely and frequently, and retain their own manuscript-review records.
Mathematical materials outside `mathematics/manuscripts/` do not point to documents or specific internal content in that directory through links, paths, citations, internal numbering or prose explanations of manuscript context.
Preserve mathematical statements, necessary hypotheses, source conventions and review findings at their authoritative C/U/L or other responsible homes, and cite those formulations.
Keep manuscript-specific context and review details inside the manuscript project.
From outside the manuscript directory, only designated fixed entrance-navigation links may lead to the collection or stable project/document entrances; they do not target internal content.
See the [manuscript reference boundary](writing.md#manuscript-reference-boundary).
