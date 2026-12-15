# Literature Rules

All fixed L reading notes and mathematical supplements belong in mathematics/ledger/, using the single author/line L sequence.
Source audits contain author-owned rolling U and source navigation, reusing adequate C/U/L rather than duplicating inspections.
Bibliographic identity belongs to references.bib; concise useful edition/source explanations belong to the source-specific README, and inspected mathematics and limits belong to U or an adequate existing responsible material.
Under the [agent/tool responsibility](workflow.md#agent-and-tool-responsibilities), the agent judges work identity, reference value, edition suitability and completeness, mathematical applicability, evidence adequacy, necessary acquisition and unresolved scope.
Companion proof-assistant code requires an explicit audit request under the [default audit scope](literature-audits.md#default-audit-scope).
That rule permits preparing and inspecting formalization code as primary literature when the needed mathematics lacks adequate natural-language exposition.

<a id="source-preparation"></a>
## Common source preparation

During any authorized repository action or related discussion, register each work whose identity and reference value to the repository the agent has confirmed.
Within the actual write and disclosure scope, add or update its [canonical entry](#bibliography-content) in `mathematics/literature/references.bib` before delivering the result, even if the work has yet to be cited or its original obtained.
Reuse an adequate existing entry and keep the established citation key across editions of the same work.
Keep an unverified search hit as a lead only when useful.
Bibliographic registration alone creates no duty to obtain the original, inspect its proof or create a U.

Reuse sufficient existing mathematical and source evidence, including shared U and adequate C/L, before obtaining or inspecting an original.
Use the shared bibliography, edition-specific contents and concise source notes at their actual scope.
When the actual use requires an original, look first for applicable local copies identifiable through the bibliography or source notes.
If those copies are insufficient, look for relevant local copies without such a record, including when a contents search yields no match.
Use a [complete contribution in a volume](#actual-source-holdings) or [original HTML](#original-html-sources) when it supplies the applicable original.
When local material remains insufficient, obtain the needed original from a permitted public source when available under the [acquisition rule](#literature-acquisition).
Limit the lookup to the selected work and actual use, and stop once adequate material is available.
A candidate title, filename or identifier match is a lead, not mathematical identity, edition agreement or sufficient evidence.
Read candidate metadata and passages before recording the actual preparation outcome.
For personal import and external intake, apply the [original-preparation rule](#acquisition-before-u-reception).

Among verified editions suitable for the actual use, prefer the most complete one.
When editions are equally suitable and complete, prefer the newer verified edition.
Preserve earlier editions and exact locators still needed by arguments, U or reviews, and check affected references when changing the preferred local original.
Keep originals in the [local source store](#local-pdf-storage) and maintain useful edition distinctions and page correspondences in the author's [source notes](#artifact-source-association).

For source reading, verify the selected edition and inspect the passages required for the actual use.
Register complete definitions, terminology and symbols through the [definition index](definitions.md#complete-content-and-registration), preserving source conventions and application limits.
Reuse adequate inspection without a full-paper audit merely for a bibliographic or stylistic use.
Prepare or reuse [searchable contents](#searchable-contents) when the selected source actually supplies a contents list.
For active ingestion, create or update the [discovery overview and index entry](#discovery-overviews-on-active-ingestion).
Use [progressive reading](#progressive-reading) and the [source-audit rules](literature-audits.md) at the needed depth.
Reuse adequate, locatable evidence of a source problem at its existing U/C/L and use a suitable U when evidence needs supplementation or a distinct finding needs its own record.
See [Mathematical issues and reliance](records.md#mathematical-issues-and-reliance).
Concrete unresolved literature preparation needing later handling uses the [common maintenance entrance](records.md#pending-literature-work), while necessary source facts, inspected mathematics and use limits remain at their responsible homes.

<a id="bibliography-content"></a>
## Bibliographic content

Canonical and manuscript-subset BibTeX contain authors, title, publication/edition identity, venue/publisher, dates, pages/article numbers, identifiers and legitimate public source URLs.
A concise note may explain publication, language, edition uncertainty or a meaningful bibliographic exception.
It is not an acquisition log, local path/configuration, proof verdict, Task account or execution report.
Keep true publication fields, stable keys and uncertainty; remove duplicate workflow prose only after necessary unique facts have their responsible home.
Source notes and inspected mathematics retain their separate purposes, and metadata copying grants no inspection or redistribution authority.
Edit the bibliography directly for standalone updates and intake, preserving unselected entries and effective BibTeX directives such as `@preamble` and `@string`.
For standalone updates, selected intake and explicit key renaming, check the ordinary path to the selected bibliography before querying its existence or reading it.

<a id="local-pdf-storage"></a>
## Local Source Storage

Original PDFs, HTML, retained formalization files and selected related resources use the Git-ignored logical entrance `mathematics/literature/pdf/`.
Keep PDFs flat and place HTML, formalization files and related resources in `mathematics/literature/pdf/<key>/` using the established work key.
The entrance is an ordinary ignored directory or one top-level directory junction to an authorized private directory outside the checkout.
Symbolic links and nested linked paths are unsupported.
Original files stay local and outside Git/GitHub, framework copying and authored-material intake, even when publicly available elsewhere.
Keep relative logical links; necessary physical targets, access parameters and mount arrangements belong only to the responsible human's ignored [private setup](organization.md#machine-local-locators).
Each human is responsible for cross-machine validity of their links, with agent assistance within actual authority and no framework path synchronization or availability certification.

Concrete source access and file maintenance resolve the actual selected mount and verify containment, file shape and applicable access.
The agent confirms the selected external private storage arrangement, and the resolver rejects a junction into the checkout before actual source access or retrieval.
On first authorized retention, create the ordinary ignored entrance on demand if it is absent and no applicable external arrangement exists; clean installation and bibliography-only work need no directory or placeholder.
Preserve and report a broken junction, occupied non-directory entrance or inaccessible configured target instead of silently substituting another store.
Resolve only selected source operations; their authority does not extend to external sibling directories.
General scans, ordinary copies and cleanup skip the entire mount before descent.
Never recursively delete or move through a junction as workspace cleanup.

Ordinary source navigation uses contained logical paths without opening the local store.
Choose an actual source operation only for a concrete preparation or reading need.
Passively retained user files require no startup scan, registration, cleanup or contents extraction.
For an unreadable or damaged source, inspect, compare or reacquire the selected edition as needed.

PDF names start with an ASCII letter or digit and otherwise use letters, digits, underscores, hyphens, periods and literal ASCII plus.
Use actual flat PDF filenames such as SourceKey.pdf or SourceKey--arxiv-v2.pdf; grouped PDFs remain unsupported.
Selected HTML and related resources use contained work-key groups.
Nested links, escapes, cross-work substitution and source-store publication as C/T/J material remain errors.
A concrete selected access failure is reported truthfully without inferring availability of another source or performing a routine whole-library check.

<a id="selected-source-checks"></a>
### Agent-selected source checks

Choose the actual object, edition and necessary check from the current activity, reusing sufficient applicable evidence.
An edit, commit, push or shared U display supplies no automatic original-access or inventory duty.
Tools may check explicit paths, file/format facts or selected source bytes; they do not decide identity, completeness, mathematical applicability or review sufficiency.
Use authorized retrieval and ordinary edits to maintain selected sources and bibliography entries, then check the affected paths and declarations.
Report the actual access failure, invalid format, changed input or missing mathematical dependency when it limits the work.

<a id="artifact-source-association"></a>
### Author-owned source and edition notes

A source-specific mathematics/audits/literature/SourceKey/readme.md may contain concise sections for actual human authors.
Record useful preprint/publication editions, public addresses, logical original links, page correspondences, edition differences and use limitations, with navigation to that author's U.
Reuse shared facts by reference and keep canonical bibliographic fields in references.bib; require no per-author fields, empty sections or per-file registration.
Passive retention of an original remains outside source-note and U registration.
Respect actual disclosure restrictions; author sections do not grant permission to expose restricted notes or private setup.

U identifies the edition explanation actually inspected and its precise passage and scope.
Changing a current source link does not change the edition inspected by an existing U; keep still-needed earlier-edition explanations locatable.
Compare affected statements, hypotheses and proof interfaces before changing applicability or carrying a check forward.
Keep necessary real dates at their known precision, without mandatory acquisition dates, invented events or a complete download/version history.

#### Discovery overviews on active ingestion

Within actual writing and disclosure authority, create or update a concise shared top-level overview section in `mathematics/audits/literature/<SourceKey>/readme.md` on active ingestion, even for work that needs no U audit.
This applies when obtaining an original for research, ingesting a supplied source at the human's instruction or registering and inspecting a primary formalization source.
Mark the overview as unaudited discovery material and add a brief link with that label to `mathematics/audits/literature/index.md` if the overview is not already listed.

State the inspected edition or commit and reading scope.
Describe the key objects and searchable terms, including common aliases, the main results and properties with precise locators, the main proof ideas and the relevant hypotheses and limits visible in the inspected parts.
For a paper or preprint, use the abstract, introduction, main theorem statements and proof overview to the depth the source and use warrant.
For a book or monograph, prepare or reuse its [searchable contents](#searchable-contents), link them from the overview and use the preface, introduction and contents to describe its scope, main chapter topics, methods and keywords.
For a primary formalization source, summarize the inspected module's main declarations, definitions and proof strategy.

Base the mathematical summary on passages actually inspected and use titles and metadata for identification.
Write concise original prose within copyright and [unpublished and restricted material](#unpublished-material) limits.
Keep the work scoped to actively ingested sources, with bare bibliographic registration, passively retained originals and unselected older holdings outside this step.
Use the overview to locate the exact passage or adequate existing inspection and apply the [external-input acceptance rules](literature-audits.md#accepted-external-inputs) before relying on a theorem.

<a id="actual-source-holdings"></a>
### Complete contributions and partial sources

An independently readable complete paper inside a retained proceedings can supply the needed original without a redundant standalone PDF or invented container work.
The agent identifies the actual work, edition, contribution extent, printed/PDF page correspondence and any missing content from the source.
Retain useful locators and limitations in concise source notes or the actual inspection, without a holding table, account or availability state.
A partial source or unavailable formula resource retains its real use limitation and does not become a full inspection through a valid link.

<a id="original-html-sources"></a>
### Original HTML source groups

Retain selected HTML as original bytes and encoding under pdf/SourceKey/, with explicitly selected additional pages and necessary contained resources.
Preserve native anchors, embedded TeX/MathML and formula-alt text; cite actual headings, labels and native locations rather than invented PDF pages.
Explicit file access stays within the canonical work group and declared mount; internal URLs authorize neither arbitrary local reading nor resource fetching.
No crawl, PDF conversion, durable Markdown mirror, script/style stripping or mathematical-content filter is implied.
A bare entry page with missing formula images is not a complete offline visual copy.
Tools report actual addresses, byte lengths and format/decoding facts without running source scripts or classifying login/error content as the intended work.
The agent judges shell pages, access errors, dynamic content and completeness and retains any necessary limitation.

<a id="writing-reference-collections"></a>
## Writing Reference Collections

Two dedicated collections support the [manuscript writing rules](writing.md):

- [Style models](writing.md#style-selection) are author-designated presentation exemplars.
  A style-only role supplies no prose-reuse instruction; follow the actual author's applicable policy or manuscript choices.
- [Community references](writing.md#use-and-reuse) guide terminology, notation and exposition.
  That role alone does not supply permission to copy or closely adapt prose, or select a fallback model for every author.

For [direct text reuse](writing.md#default-reuse-permission), an author's own/coauthored works listed in `profiles/<author>/writing/readme.md` supply default reuse of useful prose when writing for that author; no fresh manuscript designation or extra reuse flag is needed.
Any author, including one without a profile, may also designate further sources in the target manuscript's existing `writing.md` or `conventions.md`.
For example, the profile can list "My coauthored literature: source A"; a manuscript can specify "Reuse source B except Section 4; source C is style-only."
Use canonical keys/links and apply actual work/passage exceptions and subfield/manuscript overrides through the four writing layers.
No coauthor identity gate or repeated passage approval is added.

Keep concrete roles and choices at those existing policy homes.
Use a manuscript's [citation notes](writing.md#manuscript-review-and-citation-records) for actual applications that need an applicability explanation or have an unresolved check.
The canonical references.bib owns structured bibliographic identity; concise author-owned source notes identify useful editions, original locators and use limitations.
Being a writing exemplar does not establish mathematical verification or require a full source audit.

A newly retained writing-reference PDF belongs in `mathematics/literature/pdf/`, using the existing canonical filename and explicit version suffixes.
Retain a useful relative source locator in the responsible author's source notes when needed; simple retention creates no registration or inspection task.
Keep explicit roles and reuse limits in the responsible author profile or manuscript choice.
Retain source-specific observations in adequate U or compact source-reading accounts and register complete definitions through the [definition index](definitions.md#complete-content-and-registration).
A work may serve several scoped roles with one artifact; reuse permission derives from its user designation and limits, never from relocation or note membership.

These are input-literature collections.
The existing rules for unpublished and restricted material still govern external disclosure, and the manuscript build-output policy is unchanged.
The current framework creates collection entrances, not an automatic selection of papers or permission to treat all literature as reusable prose.

## Literature Acquisition

Use the [local-first preparation order](#source-preparation) when the actual use requires an original.
Publicly available no-charge sources relevant to that work may be downloaded without repeated approval under the [search policy](literature-search.md#autonomous-literature-search).
Apply the [ACME material boundary](intake.md#scope-and-routing) to the actual selected content; external literature does not acquire ACME authorship or review status from its hosting platform.
Use bounded requests with timeouts and finite attempts, and preserve actual destination conflicts, containment and necessary format checks.
Use an authorized host tool to retrieve the selected URL.
Check the retrieval destination first and use a creator-owned path under root `.tmp/` for a disposable response or the selected literature store for a retained original.
Check the actual final URL and bytes against the intended work and edition.
Inspect a response's intended format, readable content, title, authors and edition before using it as the selected original.
HTTP success or a filename suffix does not establish that a response is the intended paper.
Keep useful original locators and edition/use restrictions in concise author source notes.
When retaining an original on active ingestion, complete the [discovery overview and index entry](#discovery-overviews-on-active-ingestion) from the material actually inspected.

When a necessary original cannot be obtained from permitted public sources, tell the human author directly which work is needed, any known edition and public address, the actual barrier and the resulting use limitation.
Retain a continuing useful limitation in the corresponding author's source notes or actual consumer.
Record the concrete unresolved need and next action in `mathematics/maintenance.md` under the [common worklist rule](records.md#pending-literature-work).
Reuse the item for the same work, edition and handling need, and clear the responsible portion after resolving and checking it under that rule.
Keep the confirmed bibliography entry while original preparation is pending.
A missing file by itself creates no maintenance item or routine availability warning.
Use the existing worklist without a separate failure list, acquisition account, periodic retry mechanism or failure history.
Useful U may still be retained honestly; acquisition failure establishes neither invalid mathematics nor completed original preparation.
Continue authorized work independent of the missing source, without inventing access, retention, inspection or completion.

### Acquisition before U reception

Actual personal import and external intake default to completing the selected materials' necessary receiver-local originals before delivery.
The agent determines works, editions and scope from actual mathematics, reuses adequate local files or a sufficient preparation result, and completes actual acquisition or a truthful failed outcome.
Several selected units of the same work and applicable edition may share that outcome; background references and a common directory do not select the entire library.
Incoming U keeps its real author and inspection scope; independently obtaining the original neither transfers that author nor performs a new audit.
Public Git sources do not supply sender-private originals.
Record any still-needed later literature work under the common maintenance rule even when the current failed outcome has been adequately reported; receipt retains its actual evidence and limitation requirements without a new successful-acquisition gate.

Same-repository reuse, including clone, pull and merge, first reuses sufficient U and obtains an original only when further reading is actually necessary.
Ordinary U reading, source navigation and Git delivery are not another import or source-acquisition event.

<a id="searchable-contents"></a>
## Searchable tables of contents

When actively acquiring or preparing a book or monograph with a supplied contents list, reuse a sufficient same-edition list or save a lightweight searchable UTF-8 Markdown transcription in `mathematics/literature/contents/`.
This includes a user-supplied book selected for preparation.
Passively stored originals remain outside this duty.
Save the actual work, edition and volume, the original hierarchy and page labels, the source locator, and actual coverage or precision limits.

1.
   For electronic PDFs, use the built-in outline or clean contents-page text, identifying PDF sequence positions and printed page labels as such.
   For example, use `pdftotext -layout -f FIRST -l LAST SOURCE.pdf -` to extract selected pages.
   Inspect page images if needed to resolve a defect in the extraction.
2.
   For supplied HTML, extract the contents from its document structure, preserving available section labels and native links.
3.
   For scans or damaged text, use lightweight OCR or vision.
   Check overall hierarchy and page alignment at ingestion, state the precision limits, and refine a specific entry when it is consulted.
   Keep disposable images and extraction files in `.tmp/`.

Name a PDF transcription with the complete original stem, such as `contents/SourceKey--edition.md`.
For HTML, mirror the original path below `pdf/` and append `.md`, as in `contents/Work/edition-2/toc.htm.md`.
Use the actual supplied pages, recording their coverage, and keep editions distinct.
The transcription supplies navigation to the original.
Read or audit the source when the actual mathematical use requires it.
[Searchable contents collection](../../mathematics/literature/contents/readme.md)

<a id="progressive-reading"></a>

## Progressive Reading and Audit Triggers

These rules cover monographs, papers, unpublished manuscripts and formalization sources selected as primary literature.
Adding a source does not assign a full audit.
During actual source preparation, establish the work, edition, publication status, access restrictions and intended use from the source facts.
Keep useful edition and access limitations in concise author-owned source notes, without mandatory fields, acquisition dates or an exception account.
Inspect the title page and useful front matter, or the repository and declaration locators for a primary formalization source, and label provisional subject tags accordingly.
For an actively ingested original, use the [discovery-overview rule](#discovery-overviews-on-active-ingestion) at the actual reading scope.
Do not invent a research objective or claim that unread chapters have been reviewed.

For each research task, follow this sequence.
The root [reuse-before-proof rule](knowledge-reuse.md#reuse-before-proof) also triggers it before substantial work on a nontrivial intermediate claim: inspect existing knowledge, then relevant unaudited local sources, and then external primary sources when local evidence remains insufficient.
Stop advancing when enough evidence is available; do not wait until a proof attempt stalls or repeat an adequate unchanged search.

1. State the question and identify the definition, result, method, or decision that needs evidence.
   Reuse adequate U/C/L and source notes, checking their inspected editions, exact passages, actual grounds and unchecked dependencies.
2. If reviewed material is insufficient, search [ingestion overviews](#discovery-overviews-on-active-ingestion) in `<SourceKey>/readme.md` alongside U, [searchable contents](#searchable-contents), source indexes and `references.bib`, using relevant terminology, equivalent formulations, theorem names and citation leads.
   Trigger this step for a missing input, unclear convention, new mathematical lead, suspected conflict, or changed source version.
   Do not wait for a whole-source audit.
3. Read a promising passage with enough surrounding material to resolve notation and hypotheses.
   Record the exact source version, chapter/section, theorem or equation number, and printed/PDF page mapping where available.
   A search hit or extracted snippet is only a locator, not a verified result.
   If extraction is unreliable, inspect the relevant rendered pages; failed text search is not evidence of absence.
4. Before using a result in a proof, formalization, or substantive research conclusion, apply the [external-input acceptance and proof-review rules](literature-audits.md#accepted-external-inputs).
   Candidate routes may cite unaudited leads if clearly marked as conditional.
5. Expand to the definitions, lemmas, and dependency interfaces required by the current result.
   Do not recursively audit every bibliography entry.
   Extend to an entire chapter or book only when the needed dependency structure or explicit task warrants it, recording the reason.
6. Stop when evidence is sufficient for the current decision, or record the exact unresolved gap and next useful action when access or repeated unproductive searches prevent progress.
   Reopen for new evidence, changed assumptions, or a new version; do not repeat unchanged searches by default.

Author-owned source notes identify useful editions and locators; U or adequate C/L owns actual inspected passages, mathematics and review limits.
Concrete cross-repository acquisition operations and their obtained or unavailable provenance belong in `intake/<initiator>/` under the [intake rule](intake.md#scope-and-routing).
Keep substantive new reading and search findings, actual coverage and use limits at their responsible materials under the [search-evidence rule](literature-search.md#search-evidence) and their author and version boundaries.
A compact section of an appropriate writable record can suffice.
Do not create one file or unit for every search hit.
Describe actual inspection depth and unresolved limits in ordinary prose under the [source-audit rules](literature-audits.md#coverage-states), without an enumerated coverage state.
Existing full-source audits retain their documented scope; this policy neither downgrades them nor extends them to related sources.

<a id="unpublished-material"></a>

## Unpublished and Restricted Material

Distinguish in the responsible source explanation the actual source type (for example, paper, monograph, lecture notes or formalization repository), publication status (`published`, `preprint`, `draft`, or `unknown`), and access classification (`public`, `restricted`, or `unknown`).
Apply those facts to the exact source edition; no fixed field table is required.
A preprint whose public release has been verified follows the public-literature rules even if it has not appeared in a journal.
Private revisions, annotations, and accompanying communications do not inherit that public classification.

Private unpublished drafts default to local research use; existing explicit authorization governs any permitted disclosure.
Without authorization covering the action, do not upload restricted files or extracts to external services, publish or push them to a remote repository, or include private author information, nonpublic claims, or quotations in online searches.
This also applies to revealing audit notes and derived search queries.
Generic public mathematical terminology may be searched when it does not disclose private content.
If access classification is unknown, establish it before external disclosure.
General permission for public literature searches does not authorize disclosure of private material.
Material subject to copyright or distribution restrictions, especially original literature PDFs, stays outside Git tracking, uploads and outgoing material transfers.
The local source store's original PDF, HTML and resource files remain excluded even when publicly reachable; public availability alone selects no redistribution.
Relocating originals into J, attachments, another directory or large copied passages does not make them transferable agent-authored material.
Check actual content and authorization for disclosure, including audit prose.
Scripts enforce their declared path and publication boundaries.

## 1. Citation Keys and Filenames

Use readable, simplified alpha-style ASCII addresses, omitting diacritics from the key.
Exact reproduction of standard BibTeX alpha labels or typography is not required.
When an actual naming misuse is discovered, confirm the work and original naming basis and correct the key through coordinated maintenance, even if the incorrect address has been used consistently.
For an ordinary single-author work by Smith with year basis 2026, start from `Smi26` and use the established collision suffix where applicable.
Preserve legitimate existing allocations and original year bases; later publication metadata alone does not invalidate a correct earlier address.
Judge misuse from actual source facts rather than key length or a regenerated current-metadata label, without a startup inventory or automatic whole-library normalization.
Preserve the complete ordered author list and actual name/diacritic forms in references.bib.
Identify surname components and source order correctly: ordinary single surnames use their three-character abbreviation; two through four authors contribute their surname initials; five or more contribute the first three names plus literal + before the year.
Retain the supported short/compound surnames, particles and editor/organization fallbacks.
Do not shorten author fields with and others to manufacture a key.
Use an established Latin transliteration only for the portable label and diagnose collisions.

Work identity uses stable source identifiers and actual bibliographic authorship, not the shortened key.
Compare supported BibTeX personal-name forms by their components and author order, interpreting equivalent TeX/Unicode name characters without rewriting the original fields or evaluating arbitrary TeX.
For example, `Dra\v{z}en` and `Dražen` identify the same spelling; an accent-free key is not evidence that two different full names identify the same author.

At initial registration, use formal publication year when known, otherwise first public release, otherwise the known private draft year with its basis.
A genuinely unknown identity/year needs an explicitly grounded provisional address; do not invent authorship or a publication date.
Later publication metadata does not recalculate an established address.

Primary PDFs use mathematics/literature/pdf/<key>.pdf; additional versions use <key>--<version>.pdf.
Original HTML pages/resources use the established `<key>/` group with explicit edition/page locators.
Source U directories, local explicit anchors, citations and writing choices use the same stable key.
Native HTML anchors and original source text are opaque source content, preserved during local key/directory maintenance.
Plus is a literal key character, not a form-encoded space; quote it as %2B in URLs and escape it in regular expressions.
It does not expand the human/repository name syntax.

## 2. Collisions, Versions, and Key Stability

Compare the full collection case-insensitively.
An unused base receives no suffix.
Once occupied, assign only the new distinct works b, c and onward; never rename the first registered work to add a.
Keep already-canonical keys stable, including their established year bases and suffixes.
Correct a genuinely noncanonical key under the [coordinated rename rule](#coordinated-key-renaming).
Identify same-work acquisitions or editions before resolving a shortened-key collision; reuse their established key and keep exact inspected editions distinct in source notes and the actual U inspection scope.

<a id="coordinated-key-renaming"></a>
### Coordinated Key and Source-Unit Renaming

For an adopted naming migration, the agent establishes which works the old and new keys identify and locates the affected consumers.
Choose the exact replacement keys, affected passages and source and destination paths before editing or moving files.
This includes discovered naming errors: maintain the chosen bibliography, originals, source notes, contents, U directory and each affected author's nonregressing allocation bound, actual active citations and directly affected writing records together under their author/role permissions.
Preserve original/transport intake facts while maintaining necessary receiving-side locators and correspondences, and retain a coherent usable state if a necessary target or consumer is unavailable.
Reread the affected text and edit only references to the selected work.
Match bibliography entry keys and single-key `crossref` and `xref` values by their complete keys.
Check each affected reference in key lists, mixed fields and file or URL values before editing it.
Use the chosen key's exact spelling in bibliography entries, structured references and affected paths.
Choose any lowercase local anchor separately and check for case-insensitive destination conflicts before moving files.
Mixed notes, quotations, literal examples, mathematical notation and original-source locators remain unchanged unless explicitly selected for a corresponding edit.
Preserve source bytes, original HTML anchors/filenames/relative resources, mathematical content, review facts and source headers.
Inspect only each chosen group for containment before moving it, never the entire external mount.
Retire old active addresses after repairing their actual consumers.
Use [rename-source-key.py](../../scripts/readme.md#rename-a-citation-key) for supported mechanical edits, then inspect the reported bare matches and provenance occurrences and maintain necessary consumers within authority.
The text scan for edits and bare-key reports covers `.md`, `.tex` and `references.bib` under `mathematics/`, root `*.md` and Markdown under `repository/`, including its subdirectories.
Under `mathematics/`, it includes J group `readme.md` entrances and skips native J files, `outputs/`, `build/`, `figure/` and `mathematics/literature/pdf/`.
The scan and its reports omit `profiles/` (including `profiles/<author>/writing/`), native J scripts and data, and `execution/`.
Inspect and update affected references in those files directly within the applicable author and document authority.
An actually unavailable selected original keeps its exact useful locator and use limitation in the responsible source explanation, without an availability account.
Prepare any selected intake operation's exact local path, actual anchor and necessary file correspondences with the same material edits, following the [operation contract](intake.md#one-operation-record).

The sole structured bibliography is mathematics/literature/references.bib.
Record known complete names, title, type, year, venue, volume/issue, pages/article number, publisher/edition, DOI/arXiv and actual source/version locators there.
Unknown or unverified metadata is explicit, not invented.
Use author-owned source notes for useful edition explanations and original links.
Manuscript .bib files are synchronized subsets, retaining explicitly cited alternate-edition titles/years where the registered version supports them.
Do not overwrite a U's inspected edition with a different canonical primary edition.

## 3. Citations Elsewhere in the Repository

Use the canonical key with the actual source edition and exact theorem/definition/equation/section or page locator needed for the claim.
For primary formalization sources, cite the pinned release or commit, file path and declaration name.
The first substantive use may link an original, an explicit edition explanation or adequate exact inspection evidence at its responsible U/C/L home.
A rolling U supplies current reusable source understanding; it is not a frozen whole-body proof input or a certificate of past R coverage.
The consuming argument retains sufficiently precise external statements, hypotheses, edition, locators and adopted scope.
An ordinary local source link keeps its logical path even without a local copy and does not certify native fragments or source availability.
Actual necessary reading still follows source preparation and reports its true access limits.
No extra U or original download is required solely for citation formatting when the existing evidence is sufficient.

Use printed page labels by default, marking PDF sequence positions explicitly, for example PDF p. 5.
Preserve meaningful page correspondences and exact editions rather than redirecting an old citation to a newer source.
A secondary citation names that role; numbers in a paper's bibliography are not this repository's keys.
Use the same keys in Markdown, code comments, computation/audit records and LaTeX/BibTeX.
A bibliography entry, theorem name, valid link or local proof alone establishes no source-inspection evidence.
Acceptance of an established source statement supplies no independent proof inspection or project R evidence.
Keep actual source, applicability and inspection gaps explicit at the affected use.

## 4. Checklist for Adding or Updating Literature

1. Identify the actual expected use and apply [common source preparation](#source-preparation).
2. Establish true bibliographic and access facts and respect disclosure restrictions.
3. Maintain the stable canonical key and necessary bibliographic fields for a confirmed work, with only useful author-specific edition notes and real use limitations.
4. For a necessary original, follow the local-first order, verify the selected edition, format and content, and complete preparation by reuse, acquisition or a [reported failure](#literature-acquisition).
5. For active ingestion, maintain the [discovery overview and its index link](#discovery-overviews-on-active-ingestion).
6. Keep actual inspected mathematics and limits in U or adequate C/L.
   Register applicable complete definitions through the [definition index](definitions.md#complete-content-and-registration).
7. Reuse or prepare actual same-edition contents when supplied, reporting unfinished work accurately.
8. Repair affected source notes, U, contents and downstream references, preserving actual objects, hypotheses, adoption and review scope under [shared maintenance](records.md#substantive-material-retention).

The presence or number of preparatory originals alone creates no registration, cleanup, download or audit duty.
Ordinary startup and shared-material operations do not inventory their local availability.
