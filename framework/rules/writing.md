# Mathematical Manuscript Writing Rules

Apply the effective writer or joint-document choices and the [common sentence layout](organization.md#sentence-oriented-source-layout) to maintained prose in manuscript sources and supporting records.
Read the relevant guidance for the actual writers and document. [Writing choices](preferences.md#scope-and-adoption)
Preserve native metadata, formulas, exact quotations and mathematical evidence at their responsible homes.

## TeX manuscripts and supporting records

Write and review the current TeX manuscript under the [current-manuscript rule](#current-manuscript-authority).
Use Markdown for applicable project and document records, guidance and findings. [Record homes](#project-and-document-records)

## Projects and Documents

An authorized writer may write for any applicable ordinary or joint Task, including another human's Task.
The writing assignment governs the document. [Further research](workflow.md#from-an-inquiry-to-approved-research)

For Task-associated projects, use `mathematics/manuscripts/<writing-author>/<task-family>/` or `mathematics/presentations/<writing-author>/<task-family>/`.
Use the responsible writer's canonical key and the full local Task identity without its physical version suffix.
The project README identifies the actual Task and contract version.
When a fresh Task is allocated in a different line and the former Task is retired, update the manuscript association and affected entrances within the writing assignment.
Adapt the Task-family directory when appropriate, preserving projects already at the destination and retaining necessary references to the earlier contract.

Without a corresponding Task, use a purpose-named project in the writer's container.
Use any explicitly chosen presentation home and apply the same document, provenance and build rules there.
Create homes when the actual writing scope needs them.

### Explicit joint writing

An explicit joint-writing assignment permits the named writers to edit the shared sources and document-local records within its scope.
Use their canonical keys joined with underscores, such as `Bob_Alice`, and one document home.
Honor a requested key order and use a stable shared address.
Record the actual responsible writers, scope and relevant Task in the project or document README.
Each writer uses their own checkout binding and Git attribution. [Shared writing](identity.md#collaboration-maintenance-and-conflicts)
Apply adopted document choices and common defaults under the [preference rule](preferences.md#scope-and-adoption).
Choose an actual byline under the [manuscript byline rule](#document-choices-and-final-review).

### One actual document and selected transfer

Reuse one project for the actual document, with a primary Task and identified supporting goals when applicable.
Collect selected personal projects under the [Task and manuscript collection rule](intake.md#task-and-manuscript-collection).
Adapt final source maps and build entrances to exact receiving inputs and report local build results at their actual scope.

Give each independently compiled document a purpose-named directory such as `paper/` or `supplement/` with its own `main.tex`.
Use lowercase English words and hyphens in descriptive directory names.
Keep included sections and appendices with their actual manuscript.

```text
mathematics/manuscripts/Writer/Author_T_F0001/
  readme.md
  paper/
    readme.md
    main.tex
    references.bib
    sections/
    figure/
  supplement/
    readme.md
    main.tex
```

## Project and Document Records

Create a companion file when the document needs a separately maintained choice, search, finding or action.
Use an adequate existing project or document README for brief choices and organization.

| Home | Responsibility |
| --- | --- |
| Project or standalone document README | Responsible writers and assignment, purpose, actual Task and chosen contract, document entrances and a concise map from principal results to arguments and applicable reviews. |
| Document README | Entry, required inputs, choices, current revision-list entrance and latest applicable build facts. |
| `writing.md`, `conventions.md` or README | Actual adopted choices under the [preference rule](preferences.md#scope-and-adoption). |
| Actual organization record | Selected content and order. |
| `review.md`, `citation.md` and `revisions.md` | Current findings and opinions within their [record scopes](#manuscript-review-and-citation-records). |
| `literature-seek.md` | Search findings for actual manuscript statements, including useful uncited candidates. |

Use inline code for ignored outputs and link tracked sources or build instructions.
Keep mathematical support, bibliography and source facts at their responsible homes.

### Manuscript literature search

Read the actual TeX and identify the selected statements and their locators, hypotheses, quantifiers and conclusions.
For whole-manuscript search, begin with principal claims and key steps and cover the selected document.
Reuse adequate existing evidence, then search equivalent formulations and citations under the [literature search rule](literature-search.md#autonomous-literature-search) and [disclosure limits](literature.md#unpublished-material).

Record each useful work, edition and available passage with the actual mathematical relationship and inspection depth.
Identify whether it gives the same result, an implication, a special case or a method, and state decisive differences.
Distinguish verified source statements, checked proof scope and leads derived from metadata.
Use one `literature-seek.md` for the selected manuscript, including its sections, and a separate one for an independently searched supplement.
Update affected entries with actual coverage, limits and unfinished search scope.
Maintain applicable bibliography and reusable source evidence. [Source preparation](literature.md#source-preparation)

Handle mathematical consequences before incorporating a finding in TeX. [Findings from search](#mathematical-findings-from-a-manuscript-search)

<a id="current-manuscript-authority"></a>
## Authority of the Current Manuscript

Use the current TeX as the record of the manuscript's actual content, notation, structure and proof, subject to current human instructions.
Verify it before relying on summaries, plans or old drafts.
Update choices from actual instructions or adopted policy, and record organization from the authorized current text. [Writing choices](preferences.md#recording-and-updating)
Resolve decisive conflicts of intent or authority while continuing unaffected work.
External-source facts and proof status retain their responsible homes.

**Deleting an existing manuscript environment requires explicit human authorization for that deletion.**
This applies to numbered or unnumbered theorem-like, definition, proof, remark, example and custom environments.
A request to rewrite, shorten or reorganize preserves each environment unless its deletion was expressly approved.
Absorbing an environment into another passage or into prose counts as deletion.
Authorization to move an environment permits relocating its complete passage.
Keep apparent redundancies pending actual deletion authority and verify each removal against the pre-edit text before delivery.

## General Mathematical Exposition

### Common mathematical writing defaults

Apply the [common reader-oriented prose and academic-language principle](organization.md#reader-oriented-prose) and the existing [four writing layers](preferences.md#scope-and-adoption).
The following defaults guide mathematical exposition at its actual scope and inherit more specific applicable author, subfield or document choices.
Use them proportionately in other authored mathematical prose without extending manuscript-specific files, TeX, citation notes, builds or review arrangements to every material or agent-facing support record.

1. **Write for other professional mathematicians interested in the subject.**
   Without a more specific applicable choice, address that reader without assuming immediate-subtopic expertise, participation in the research conversation or access to private reasoning, unshared drafts, agent memory or internal material identifiers.
   Supply necessary context, definitions, hypotheses and explicit references while using suitable standard background and precise citations instead of reproducing every prerequisite or cited proof.
   Infer a more specific readership from the actual request, document purpose and effective choices; clarify only a remaining audience or purpose choice that materially determines the work.
2. **Make the problem and contribution easy to find.**
   Introduce the actual question and relevant objects, explain the role of the result or construction, and identify the main conclusion and important conditions early enough to orient the technical development.
   Distinguish established background, the document's contribution, conjectures and unresolved limits.
   An abstract, when present or requested, concentrates on the core problem, principal conclusions and substantive contribution, retaining essential conditions and explaining the key method or mechanism when it conveys essential content.
   Keep its stated strength and scope consistent with the supported results.
   Use an overview when helpful without requiring an abstract, roadmap or fixed section order for every document.
3. **Organize the exposition around the mathematical argument.**
   Order definitions, results and explanations so their roles are apparent when needed, giving each paragraph a coherent purpose connected to its neighbors.
   Explain a substantial proof's main idea or decomposition when useful, and state the actual dependency, implication, obstruction or scope change at a transition rather than the agent's writing process.
   Fit local edits to the surrounding argument while retaining the authorized local scope.
4. **Explain the steps that create a real obstacle.**
   Give enough justification for the selected reader to follow deductions, explaining a non-obvious reduction, construction, estimate, hypothesis use or source application where needed.
   Proof exposition combines mathematical correctness, precision and readability, preserving hypotheses, quantifiers, logical dependencies and distinctions needed to justify the conclusion.
   Retain symbols, formulas and intermediate calculations that help the reader follow the objects, reductions, estimates or transitions, using concise prose where needed to explain their role or the passage between steps.
   Calling a step clear or standard cannot hide a missing argument or unsupported application; familiar applicable steps can remain concise.
   Intuition, a proof outline, an example or a citation does not replace the proof or source evidence the assertion requires.
5. **Reduce unnecessary reading effort while preserving precision.**
   Use direct natural sentences, concrete mathematical referents and suitable established terminology, preserving technical terms, hypotheses, quantifiers and necessary distinctions while removing repetition and administration that contribute no understanding.
   Follow the existing [notation-in-context](#notation-in-context) and [formula/prose rules](#formulas-and-prose), and split dense sentences or paragraphs when their logical structure becomes easier to follow.
   Judge brevity and understanding together without word counts, paragraph limits, formula quotas or phrase blacklists; neither compression nor expansion is an objective by itself.
6. **Use examples and comparisons when they resolve a concrete difficulty.**
   Choose a small example, interpretation, special case, counterexample or comparison when it materially clarifies an abstract definition, result or limitation, stating what it shows and what it does not establish.
   Use adequately supported mathematics and computations within the actual assignment and research authority, without an example after every statement or unapproved research to satisfy an exposition pattern.

State the actual objects, hypotheses, quantifiers and conclusions.
Keep notation, domains, normalizations and convergence conventions consistent.
Make the distinction between definitions, adopted conventions, proved results, conjectures and exploratory questions clear.
A name or a change of notation does not establish a new mathematical object or originality.

Give sufficient justification for the deductions being claimed.
An external result must match the statement, hypotheses and application attributed to it; a source mention alone supplies no missing argument.
Describe contributions and comparisons truthfully.
A bounded literature search or a self-contained proof does not establish historical priority.

Judge coherence for the actual target reader and requested scope: the problem, contribution, applicable conditions, argument and limitations must form an understandable account for someone outside the research conversation.
Whole-manuscript work considers the contribution and each part's role; local work checks its connections to the surrounding argument and intended uses without authorizing a whole-manuscript rewrite.
Keep necessary explanation, hypotheses and reader navigation; word removal or a shorter manuscript alone is no quality measure.

<a id="precise-object-names"></a>
**Prefer precise object names.**
Use established mathematical terminology in its actual meaning, matching the object, hypotheses and property being described.
Do not fabricate technical terms or improvise word combinations that merely look like established terminology.
When no established name is known, describe the object precisely using established mathematical concepts and state the defining properties, relations and conditions needed to identify it.
Use necessary definitions and neutral notation to keep subsequent references clear.
Apply this requirement to expressions inherited from drafts, strategies or agent suggestions.
Repeated use or marking a fabricated label as provisional does not satisfy the terminology requirement.

When using a term, abbreviation or modifier, check which object actually has the stated property and keep the wording consistent with the definitions, symbols and proofs.
When revising terminology, check the mathematical meaning of the affected sentences and subsequent uses as well as the words themselves.

<a id="direct-results-and-modifiers"></a>
**State results directly and use modifiers only when needed.**
Prioritize the object, the main conclusion and the necessary hypotheses.
This requirement applies throughout the manuscript, including titles, abstracts, definitions, result statements, proofs and transitions, and covers noun modifiers and compound object names as well as adjectives and adverbs.
Retain a modifier only when needed to state a necessary hypothesis, identify an object or its domain, preserve the meaning of an established technical term, or make a relevant and supported distinction.

That a modifier describes a true property is not sufficient reason to retain it.
If removing it leaves the mathematical content, object references and necessary distinctions clear, omit it.
Omit information already conveyed by definitions, notation or the local setup.
Prior use in a draft or source, an explainable meaning, or an appearance of greater rigor does not by itself justify retention.
Avoid stacking modifiers or incorporating construction methods and proof steps into object names when they do not serve one of the stated functions.

When a modifier has substantive mathematical meaning, make its applicable object and basis clear.
Prefer stating the precise condition, construction or logical relation to using an evaluative or ambiguous label in its place.
Omit terminology that depends on a derivation not yet introduced, and place technical details where they are needed in definitions, theorem statements or proofs.
In removing modifiers, preserve necessary hypotheses, complete technical terms and applicable human-specified wording and naming conventions.

<a id="notation-in-context"></a>
**Introduce notation conventions in context.**
Place a notation convention close to the first expression that needs it, so the concrete use explains its purpose.
Do not collect all conventions in a preliminary notation paragraph when their use is not yet apparent.
When introducing a symbol, make its role clear where needed: for example, a variable, parameter, selected solution, extremizer or function value.
Then state its properties or explicit expression.
Do not repeat a role that is already clear.
Introduce a separate name or symbol only when it serves the exposition or subsequent argument.
If an object occurs only once and can be expressed clearly using existing notation, write the expression directly rather than introducing another symbol.

Repeated use alone does not justify another name.
If an existing expression is short and clear, prefer it when an alias would only require the reader to translate between symbols.
When unifying notation or adapting an earlier draft, reassess the usefulness of inherited aliases.
Separate symbols remain appropriate for new constructions, repeatedly used long expressions or objects whose names help organize the argument.
When simplifying notation, preserve symbols that help the intended reader follow the argument.

<a id="formulas-and-prose"></a>
**Use formulas for precise relations and prose for their role.**
When a short formula clearly expresses the relation between two quantities, state it directly and use concise prose to explain its purpose or consequences.
Avoid restating each operation, constant factor or normalization before or after the formula.
Keep formulas and intermediate calculations that aid understanding of the argument, with the assumptions and logical connections needed to justify each step.
Explain particular steps when they present a real obstacle to understanding.
Explanations following a definition should help the reader understand the object or advance the argument.
Prefer useful mathematical properties and consequences to repeated normalization details or information already conveyed by the defining formula; retain conventions needed to determine the meaning or value of the object.

<a id="direct-result-connections"></a>
**Make necessary mathematical relationships explicit.**
When a theorem, proposition, lemma, corollary or remark directly applies, specializes, extends, compares or explains another result, identify that result and the relationship when introducing the statement, at the start of the proof, or at the step where it is used.
State the relevant hypotheses or substitution when needed to make the application clear.
Explanatory passages serving motivation, comparison, applicability or transition must likewise express the mathematical relationship needed to understand their role within the actual sentence group.
State necessary condition differences, applicability limits or implications when they are not already clear from nearby text, formulas or an explicit reference.
For example, failure to meet a cited theorem's hypotheses can limit its direct application; that fact alone establishes neither failure of its conclusion nor novelty of the present result.
Do not repeat an already clear relationship, explain every sentence's writing intention or expand ordinary reasoning that is already clear to the target reader.

<a id="mathematical-comparisons"></a>
**Specify the aspect and strength of a mathematical comparison.**
When comparing results or formulas, identify whether the comparison concerns hypotheses, conclusions, variables and domains, expressions or proof methods.
Distinguish equality of extremal values, pointwise equality of expressions, changes of variables, inclusion of applicability domains and logical implication.
Where needed, support the comparison with explicit correspondences, equalities, inequalities or counterexamples; vague assertions of sameness, equivalence or relatedness do not replace an argument.

<a id="definition-environments"></a>
## Presentation of Definitions

Apply the effective single-writer or joint-document choices for definition environments, numbering, explanatory detail and audience.
The general requirement is that the adopted definition and its use are mathematically unambiguous.
This framework does not prescribe a universal threshold for numbering a concept or explaining a familiar term.

<a id="definition-statements"></a>
## Mathematical Meaning of Definitions

Identify the objects, ambient structures, parameters, quantifiers and necessary conditions, directly or through an unambiguous standing setup.
Distinguish defining conditions from assertions about their consequences.
Existence, well-definedness, equivalence and independence claims require justification when they are not immediate from that setup.
Putting a claim in a definition does not prove it.

<a id="definition-citations"></a>
## Sources and Attribution

Make the source and mathematical role of adopted results, formulations and adaptations truthful.
State any local change that affects meaning or applicability.
A citation must support the formulation or assertion attributed to it; an exposition reference does not establish historical priority.
An assertion such as "introduced by", "first proved by" or "due to" requires evidence for that assertion.
Failure to find an antecedent does not establish originality.

Specific citation placement, first-use thresholds, familiarity exemptions and source-search procedures follow the applicable author, subfield and manuscript choices.
Whatever those choices, an exemption for explaining a term does not supply proof of a theorem or evidence for an attribution, and unusual conventions affecting an argument must remain explicit.

Where useful for understanding or verification, identify the theorem, definition or specific part of an external source actually used and explain its role in the current argument.
If different results from one source support different steps, make those correspondences explicit.
Distinguish terminology or background sources, mathematical results used in the argument and further deductions made in the present paper.
Do not repeat explanations where a citation's role is already clear.

## Community Conventions

Apply actual adopted audience and terminology choices through the [scope rules](preferences.md#scope-and-adoption).
Observing usage in one or several sources is evidence about those sources, not a mandatory convention for every author.
Do not create a second exemption table or infer a personal choice for an author without one.

<a id="style-selection"></a>
## Style and Terminology Sources

Use the actual model and terminology roles selected at the author's applicable scope.
Their selection order and fallback choices belong to personal or manuscript policy.
A role designation does not establish the source's mathematical claims or an unrecorded text-reuse permission; see [direct-text-reuse rules](#default-reuse-permission).

<a id="text-reuse"></a>
## Text Reuse and Mathematical Sources

Follow the actual author instructions and work/passage permissions governing any proposed reuse.
The author's profile list and explicit manuscript choices are the two routes for direct text reuse under the four writing layers. [Direct text reuse](#default-reuse-permission) · [Writing layers](preferences.md#scope-and-adoption)

<a id="default-reuse-permission"></a>
### Direct Text Reuse: Profile Defaults and Manuscript Choices

An author's explicit list of own or coauthored works in their writing policy authorizes direct reuse for that author.
A document may expressly adopt other sources or set work, section or passage limits in its choices.
Use the applicable portions under the [preference hierarchy](preferences.md#scope-and-adoption).
Style models and community references guide expression at their actual scope.
Direct prose reuse requires applicable permission, including for any embedded third-party material.

<a id="use-and-reuse"></a>
### Community References: Use and Authority

Check actual passages as evidence of notation, terminology or presentation.
Use independent prose for explanations based only on community-reference guidance.
Use standard terms, symbols and conventional short expressions with actual attribution and state the chosen convention when differences matter.
Judge prose permission, mathematical validity, source attribution and presentation scope from their respective evidence.

<a id="source-identity-and-storage"></a>
### Source Identity and Storage

Use the persisted [canonical bibliography](../../mathematics/literature/references.bib) and the precise edition and locators in the source notes.
Keep inspected passages and actual scope in the source evidence. [Source preparation](literature.md#source-preparation)

<a id="maintaining-records"></a>
### Maintaining Source and Reuse Records

Keep current documented work and passage choices at the applicable author or manuscript scope.
Use U/C/L for substantive source evidence and the [definition index](../../mathematics/definitions/index.md) for precise concept locators.
Apply the [manuscript-reference boundary](#manuscript-reference-boundary) to external source records.

<a id="source-preparation-for-writing"></a>
### Source preparation for research, audit and writing

Reuse adequate definitions and source inspection.
Prepare needed passages and edition facts under the [literature rule](literature.md#source-preparation) and keep any unresolved necessary source input explicit.
Prepare the supplied contents of a selected book under the [contents rule](literature.md#searchable-contents).

## Citations, Notation, and Versions

Use a synchronized subset of the canonical bibliography for the document's `references.bib`.
Keep explicitly cited alternate editions and verify the precise passage and applicability.
Use the actual choice of labels, name display, sorting and structure under the [bibliography guidance](../../mathematics/manuscripts/bibliography-guidelines.md).

Use the [definition index](definitions.md) and actual author choices to decide which definitions, parameters and conventions the reader needs.
Supply the hypotheses used even where a familiar term is exempted from definition.
Before developing a substantive new argument, apply [reuse before proof](knowledge-reuse.md#reuse-before-proof).
Keep structural labels and cross-references coherent and map internal Claim addresses in project records or TeX source comments.

Use one current TeX source per document and Git history for ordinary revisions.
Keep distinct documents in purpose-named directories with their actual relationships.

<a id="whole-manuscript-definition-review"></a>
## Truthful Review Scope

State the checked manuscript revision, actual scope and remaining limits.
Claim whole-document coverage after inspecting the whole assigned document.
Use the recorded scope of source checks, builds and mathematical review for the conclusions each actually supports.

## Document Choices and Final Review

Use the actual writing choices at their [document homes](#project-and-document-records).
By default omit a new TeX byline or leave a required author field empty.
Use the responsible human's current instruction or adopted choice for a new or changed byline and preserve actual author and source attribution.

<a id="writing-rule-execution"></a>
### Drafting and revision

Read the current text, responsible writers' choices, necessary inputs and the actual findings selected for revision.
Use `revisions.md` for writing opinions and `review.md` for mathematical findings.
Judge each applicable finding against the current text and rules and make the authorized corrections.
Reread changed text and direct effects under the common checks below.
Complete any authorized preference update under the [personal guidance rule](preferences.md#active-summarization-and-rolling-maintenance).

Route authorized corrections by their object and mathematical effect. [Mathematical content and manuscript review](#mathematical-content-and-manuscript-review)
Maintain affected mathematics, source evidence and document records before adopting a substantive change.
Report the completed work and any specific unresolved writing, mathematical, citation or build gap.
Report corrections to reviewer-owned items for the assigned review. [Revision opinions](#manuscript-revisions)

<a id="manuscript-writing-rule-checks"></a>
### Common manuscript writing-rule checks

Check the assigned text from the reader's perspective, including new, changed and adopted passages and their direct effects.
Read its actual TeX, choices, definitions, mathematical inputs and needed sources.
Check object names, modifiers, notation, hypotheses, arguments, citations, attribution, coherence and explicit human requirements under the [common mathematical defaults](#common-mathematical-writing-defaults).
Verify missing relationships before using them or report the exact unsupported step.

| Affected scope | Check |
| --- | --- |
| Title or byline | Apply the actual choices and preserve established author attribution in routine revision. |
| Wording or expression | Check mathematical meaning, object references and reader context. |
| Terms, notation, definitions or macros | Trace affected uses, including elsewhere in the document. |
| Hypotheses, conclusions, proofs or citation use | Check the actual dependencies and what prior evidence still covers. |
| Built PDF | Check current compilation, citations, references and rendered layout. |

In review, identify required corrections from effective rules and evidence and mark optional suggestions by their purpose.
For drafting, correct and recheck within the actual assignment.
Report source inspection, proof scrutiny, writing review and build results at the scope performed.

<a id="manuscript-writing-rule-review"></a>
### Reviewing a manuscript

Determine the actual manuscript and whether the assignment covers writing rules, mathematical reasoning or both.
Choose the actual review relationship and read directly relevant inputs.
An initial independent reviewer forms findings from the current manuscript, necessary evidence and actual human requirements before reading another assessment or author defense.
A targeted recheck uses the actual permissible inputs and discloses their order.
For independence from proof development, apply the [proof-review arrangements](proof-audits.md#review-arrangements).
Check each review object separately when both types must be independent.

For writing review, record actual actionable findings in `revisions.md`.
For mathematical scrutiny, record unresolved reasoning, scope and grounds in `review.md` or the responsible problem home.
Link a proof finding from its revision opinion when both apply.
With review-only authority, write the selected review records and report needed changes at their locators.
Apply the writing rules when actual correction is also assigned.
Route an authorized correction by its object and mathematical effect. [Mathematical content and manuscript review](#mathematical-content-and-manuscript-review)

<a id="manuscript-revisions"></a>
### Current manuscript revision opinions

Maintain one `revisions.md` for the reviewed manuscript in its own document directory or actually designated home.
Included sections share the list and separately compiled documents use distinct lists when reviewed.
From a former shared list, carry only attributable unresolved opinions with their necessary references.
Keep other uses and resolve occupied-path conflicts within the actual writing authority.

For each opinion give a stable source locator, concrete problem, applicable requirement or evidence and the needed action.
Group repeated instances and state whether an item is required or suggested.
The assigned reviewer closes opinions after rechecking the current text and affected scope.
The writer delivers the actual corrections and reports what still awaits review.
A shared list retains other unsettled scopes.
Delete a settled single-purpose list and remove its entrance. [Rolling records](#manuscript-review-and-citation-records)

Before clearing a finding, preserve unique substantive evidence at its responsible home. [Content preservation](records.md#substantive-material-retention)

## Reproducible Local Builds

Compile in the directory containing `main.tex` and put ordinary output and PDF there.
Use the same output location in editors and command-line scripts.
Use `-outdir=build`, an equivalent output-directory override or a second synchronized reading copy only with explicit authorization.
One standard command is `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.
Record the tested command, directory, engine, bibliography tool, relevant packages and figure preparation.
Use relative paths, tracked inputs or usable instructions for missing required local files.
Keep supplemental inspection outputs in the ignored `build/` workspace.
Before delivering a built manuscript, inspect current compilation, citations, cross-references and rendered layout and record the actual result and source revision.

### Computational Supplements and Independent Verifiers

A manuscript that depends on computational certificates carries in its supplement an independent, thoroughly commented, human-readable standalone verifier written for peer review.
The verifier re-derives the certificate conclusions from the paper's own statements and is self-contained.
The agent selects necessary publicly obtainable dependencies for mathematical suitability, reproducibility and peer-review use cost under the [computation-tool responsibility](computations.md#computation-tool-selection), without a package-category restriction.
Keep actual inputs, usable commands and relevant dependency information at the supplement's responsible home, with no repository-internal paths or internal IDs.
The verifier is part of the manuscript and is maintained and submitted with it.

The supplement verifier re-implements the argument rather than copying bytes.
Research scripts stay in `mathematics/computations/programs/<J>/` under the [computation rules](computations.md), and the two implementations evolve separately, with consistency shown by run results.
A computational supplement carries no manifest, retained verification-record requirement or frozen byte copies.
Its run products stay in the ignored `build/` workspace.
The supplement README or a paper appendix maps the paper's proposition and equation numbers to what each script verifies, how to run it and the expected output.
Certificate data, the machine-readable form of the paper's tables, travels with the manuscript attachment.

## Files Kept Local

Keep ordinary PDFs and compile products local.
An applicable author or joint document choice can select specific manuscript or presentation PDFs for tracking.
Record the selected PDF paths and keep each personal choice within its actual author and document scope.
Allow PDF ignore exceptions or force-add ignored outputs only for paths covered by an applicable PDF choice.
Keep `build/` and `figure/` trees ignored at every document depth, also in other chosen document homes.
Keep editable figure sources, build configuration, scripts and necessary inputs in appropriate tracked source homes outside those trees.
Keep local ignore exceptions for necessary inputs narrow and outside both trees. [Manuscript ignores](../../mathematics/manuscripts/.gitignore) · [Presentation ignores](../../mathematics/presentations/.gitignore)
When an output is already tracked in error, maintain the exact Git paths and preserve needed local bytes.
Keep literature originals and private content under their own storage boundary.

<a id="manuscript-review-and-mathematical-provenance"></a>
## Manuscript Review and Citation Records

Record unresolved mathematical manuscript findings in the responsible `review.md`, with the object, exact manuscript location, grounds, evidence and relevant review scope or relationship. [Manuscript review](#reviewing-a-manuscript)
Preserve unique substantive evidence at its [responsible mathematical or source home](records.md#substantive-material-retention) before clearing an item.

Ordinary verified `\cite` uses need sufficient bibliography and source evidence in U, C or L.
Create `citation.md` only for uses with non-obvious applicability conversions, local adaptations of hypotheses or unresolved verification.
Give the actual manuscript use, work and edition, necessary source evidence, the conversion or adaptation and any limits or checks still needed.
Use the applicable [literature preparation rule](literature.md#source-preparation) and keep source-level findings at their responsible homes.
In a review, put actionable citation defects in `review.md` or `revisions.md` according to their scope.
Use the [text reuse rule](#text-reuse-and-mathematical-sources) when adapting a source's prose.

Delete an empty settled single-purpose `review.md`, `revisions.md` or `citation.md` and remove its entrance from the document README.
For shared lists, keep other manuscripts' and purposes' entries and clear only the verified settled portion.

## Manuscript Reference Boundary

Manuscripts may be revised freely and frequently.
Their project maps point forward to authoritative mathematics and source evidence.
Authoritative mathematical materials must not depend on mutable manuscript or presentation content in any author-designated writing home, including `mathematics/manuscripts/` and `mathematics/presentations/`, whether through links, paths, citations or ordinary prose.
This includes references to draft theorem, lemma or equation numbers, section or proof locations, and descriptions of how or where a mathematical input is used in a manuscript.
Do not retain manuscript-context explanations in external mathematical materials.

Preserve actual mathematical statements, necessary hypotheses, source conventions and review findings at their responsible Claim, source, ledger or other homes, and refer to those formulations.
Document-specific cross-references, source maps, writing choices and review accounts belong among the actual authored documents.
Writing-only context and navigation may connect related documents, including their stable project entrances, without creating a mathematical dependency or a new research Task.

From outside the actual writing home, only designated fixed entrance-navigation links may point into it.
Such links lead to the collection or stable project/document entrances without targeting or depending on internal sections, results, proofs, equations or review findings.
Ordinary mathematical records are not navigation entrances.

## Manuscript Index

`mathematics/manuscripts/index.md` manually links each project README and its independently compiled document entrances.
The project and document READMEs own goals, authorship, scope, source maps and document details.
The agent creating, retiring or changing a document updates only its affected navigation.

## Mathematical Content and Manuscript Review

Write a coherent reader-facing argument with its actual definitions, hypotheses, proof or precise citations and result limits.
Use the effective writing choices for terminology developed during exploration.
Preserve mathematical and source attribution.
When a typo occurs only in the manuscript TeX and the backing C is accurate, limit the correction to the manuscript.
For a genuinely minor local slip in a backing fixed C or L, the responsible author corrects the existing version under the [in-place boundary](records.md#in-place-maintenance-and-logical-repair) without a new physical `vN`, decision or replacement `R` for that edit.
For a substantive mathematical defect or change in the backing material, update its responsible version, assessment and review evidence before manuscript adoption. [Problem routing](records.md#mathematical-issues-and-reliance) · [Corrections and reopening](proof-audits.md#corrections-and-reopening)

Use [Claim organization](claims.md#lemma-extraction-and-approval) for internal extraction and the actual authority for main-theorem designation or an objective change.
Preserve the complete original argument if a lemma-based proof is developed and map the manuscript to the version actually used.
Complete a mathematical Task when its actual contract and review are satisfied.
Complete any assigned manuscript, build or review within the writing scope. [Task completion](tasks.md#task-records) · [Manuscript checks](#manuscript-writing-rule-checks)

### Mathematical findings from a manuscript search

When retrieved literature yields a substantive new mathematical finding or changes the basis of an existing result, verify the source statement, edition and actual applicability.
Reuse adequate existing U/C/L for necessary source evidence, and maintain an appropriate U when the evidence needs supplementation or a distinct source finding needs its own record. [External inputs](literature-audits.md#accepted-external-inputs)
For a local deduction, generalization, counterexample or substantive correction, retain the argument or remaining proof obligation, hypotheses, dependencies and limits at the responsible mathematical home.
Use adequate existing records and apply the applicable version, assessment and mathematical-review duties before drafting or revising the affected text.
Route defects by the object containing them. [Substantive content](records.md#substantive-material-retention) · [Mathematical issues and reliance](records.md#mathematical-issues-and-reliance)

Link that evidence and any outstanding obligation from the manuscript's search record.
Where further research exceeds the current assignment, keep the obligation unresolved at its actual scope and follow the [inquiry-to-research boundary](workflow.md#from-an-inquiry-to-approved-research).
If the instruction also assigns writing, proceed after necessary mathematical handling for the affected text, using results within their supported scope and mapping actual citation uses.
