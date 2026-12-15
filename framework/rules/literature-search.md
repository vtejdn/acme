# Literature Search

## Autonomous Literature Search

Research in a Git working repository with a configured remote follows the [common work-start update](workflow.md#shared-repository-work-starts) in every actual exploration round, independently of the conditional external-search triggers below and without repeating an already adequate literature search.
Reuse adequate local knowledge first under [common source preparation](literature.md#source-preparation).
When adequate evidence is missing, search local ingestion overviews in `mathematics/audits/literature/` alongside U and [searchable contents](literature.md#searchable-contents), and use [progressive reading](literature.md#progressive-reading) to locate the needed edition and passages before any necessary external search.
Respect the [material-access rules](literature.md#unpublished-material) before external searches or transfers.

For an initial mathematical inquiry, apply the [common inquiry-to-research boundary](workflow.md#from-an-inquiry-to-approved-research).
Judge sufficient preliminary lookup from the question and evidence, without a required external query, fixed search count or arbitrary attempts on an unproductive branch.
If preliminary work leaves the inquiry unanswered and further work requires formal strategy exploration and sustained Task advancement, report and obtain applicable human approval under that rule before dependent research.
Reuse an existing explicit research instruction or approval for the same objective and scope; a bounded literature request retains its actual deliverable.
Distinguish an unresolved mathematical question from access failure, ambiguous formulation or an unchecked source.

Agents may autonomously search the web and download relevant publicly available literature for the current research task, source audit, or other authorized exploration.
Agents may use GitHub search to discover relevant mathematical literature and public research repositories.
Routine searches and downloads within that scope do not require approval for each query or file.
Follow the [literature acquisition and version rules](literature.md#literature-acquisition) when retaining a source.
GitHub hosting does not change external-literature input.
Only identifiable ACME-produced mathematical materials follow the [ACME intake boundary](intake.md#scope-and-routing); third-party sources stored in an ACME repository remain external literature.

Use applicable local sources, audit units, and previous search findings first.
Identify the question to answer and the proof step or research decision that the answer could affect.
Search when the following situations arise and the available evidence does not already address the need:

| Trigger | Search purpose |
| --- | --- |
| A nontrivial intermediate step or definition-related assertion is about to receive substantial proof work, and existing inputs do not settle it | Apply [reuse before proof](knowledge-reuse.md#reuse-before-proof) to find established results, direct applications or useful mechanisms before developing a project proof. |
| A substantive step is recognized as a named or established result, but its exact source has not been checked | Apply the [known-result source check](knowledge-reuse.md#recognized-known-results), even if a short or reviewed local proof is available. Verify the identification and distinguish source attribution from actual proof reliance. |
| A new problem lacks an adequate local account of existing work | Identify standard terminology, central results, known restrictions, and the relevant literature. |
| A critical input is known only through a secondary citation, or its exact hypotheses or version are unclear | Locate the primary source and verify the statement, assumptions, and version actually needed. |
| A suspected error, conflicting conclusion, or version discrepancy could affect an argument | Check corrections, other versions, subsequent citations, and alternative proofs. |
| A route has a specific recorded obstruction and current methods are not making progress | Search for tools, equivalent formulations, counterexamples, or methods addressing that obstruction. |
| A concrete new lead suggests a useful proof mechanism or connection to another area | Explore the lead and explain how it could supply a needed structure or advance the authorized question. |
| A proposed conclusion asserts novelty, priority, an unresolved problem, or absence of a known method | Search synonymous and equivalent formulations and relevant earlier and later citations before making the assertion; state the limits of that search. |

### Public repository discovery and reuse

Use the shared [public repository index](../../intake/reuse-repositories.md) after local mathematics and literature are insufficient under [reuse before proof](knowledge-reuse.md#reuse-before-proof), before a broader public search when relevant ACME candidates can address the need.
Reuse an adequate earlier search and stop on sufficient usable evidence, without irrelevant repository traversal or delaying an already identified adequate primary source.
The index locates candidates, not mathematical assessments, acquisition facts or registered external identities.

Use GitHub's native [public Topic query](https://github.com/search?q=topic%3Aacme-math+is%3Apublic+fork%3Atrue&type=repositories) as the primary precise discovery entrance:

```text
topic:acme-math is:public fork:true
```

These [repository-search qualifiers](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) select the adopted Topic, public visibility and inclusion of forks; do not add popularity, language or similar filters that silently exclude applicable research repositories.
Retain [Share your ACME repository](https://github.com/vtejdn/acme/discussions/1) and the [full-name README search](https://github.com/search?q=%22Autonomous+and+Collaborative+Mathematical+Exploration%22+in%3Areadme+is%3Apublic+fork%3Atrue&type=repositories) as supplementary routes, including for useful unmarked repositories:

```text
"Autonomous and Collaborative Mathematical Exploration" in:readme is:public fork:true
```

On the first actual need for this reuse layer in a UTC day, the responsible main agent checks the primary Topic query unless adequate same-day evidence is already available.
Choose supplementary reads for the actual question and available evidence rather than requiring every route each round.
Reuse that result within the round and through adequate shared index information, including in subagents; an explicit recheck or concrete new lead can justify another query.
Sufficient local evidence or an unrelated task creates no daily discovery-query prerequisite or background update duty.

After a successful actual discovery check, the index may retain a simple last-checked UTC date identifying the source/query actually covered and any partial limit.
That fact describes the observed discovery coverage, not the freshness or inspection of every repository, and an incomplete or failed retrieval establishes no successful full check.
Changing configured discovery links alone advances no check date and changes no older entry's summary basis.
On failure preserve usable entries and the earlier successful-check fact, report an actual affected limitation and continue supported work or direct access to known sources under the [connection-recovery rule](workflow.md#connection-recovery).
Reuse a known unavailable result in the actual context rather than query repeatedly without a new reason, respecting explicit offline limits.
No separate daily register, cache protocol, scheduler or universal startup gate is needed.

Discovery maintenance finds relevant candidates and changed descriptions, without inspecting every repository's contents or inventing a complete catalog.
Read necessary public entrances for a new or changed candidate when needed for an accurate useful summary; distinguish the author's description from what the agent actually inspected.
Maintain public links, topics, concise summaries, useful entrances, content categories, known limits and actual summary sources in the one shared index, correcting known errors through bounded edits.
Do not mirror repositories, clone the entire candidate list or build a full-text or vector database for this purpose.
When a mathematical question matches a candidate, read its relevant materials and necessary context even if the discovery entry is unchanged; an unchanged entry does not establish unchanged repository contents.

A Topic hit, README mention or shared URL is a candidate; unmarked material remains usable under the existing source rules.
Classify actual framework use, source category and selected content from relevant materials rather than the label, host, directory listing or framework-version marker.
Prepare ordinary public literature under the [literature rule](literature.md#source-preparation).
For selected ACME materials, use [external intake](intake.md#scope-and-routing) or [same-human public reuse](intake.md#public-same-human-reuse) as applicable.
Browsing alone receives no material or mathematical authority, and discovery supplies neither proof acceptance nor a novelty conclusion from an unsuccessful search.
Use suitable tools to find evidence and judge its relevance, category and applicability from the actual source.
Discovery grants no authority to tag candidate repositories, post to the discussion, modify another repository, change project remotes or receive a whole library.

### Expanding, Stopping, and Reopening Searches

Start with the exact question and likely primary sources.
Expand when a new term, theorem, author, citation branch, or related mechanism gives a concrete reason to expect progress on an unresolved question.
State what the expansion could resolve.
A promising connection may justify exploration before a particular supporting lemma is known.

For a cited dependency, use the [external-input acceptance and proof-review rules](literature-audits.md#accepted-external-inputs) to determine what evidence is needed and record the actual verification depth.
A bibliography entry alone does not require downloading or auditing the work.

End a search when the evidence is sufficient for the current decision and proceed to reading, audit, derivation, or another justified step.
If different formulations and search methods keep returning the same or irrelevant material without useful new evidence, pause that branch and record the unresolved question.
A new lead, changed hypotheses, new evidence, or a better formulation can justify reopening it; do not mechanically repeat an unchanged search.

Pausing a search does not discharge an unresolved proof obligation or upgrade a dependency's verification status.
Failure to find a result establishes neither nonexistence nor novelty.
A locally checked repair can remain usable within its recorded assumptions without an unlimited search for author confirmation.

<a id="search-evidence"></a>

### Recording Search Evidence

Keep routine searches lightweight.
When a search materially affects a source assessment, proof, route, or novelty claim, record its date, question and trigger, relevant queries or terminology, sources and versions inspected, decisive findings, remaining uncertainty, and reason for stopping or expanding.
Include enough scope information to interpret a negative search outcome.
Record only actions actually performed.

Reuse sufficient, locatable source evidence in its existing U/C/L, including its actual edition, passage, grounds and inspection limits.
Retain substantive new search coverage, findings and use limits at the responsible material within its author and version boundaries.
Maintain a suitable U when evidence needs supplementation or a distinct source finding needs its own record.
See [Mathematical issues and reliance](records.md#mathematical-issues-and-reliance).
Keep substantive research-search outcomes at their responsible ledger or other research material.
Route records link the evidence and explain its effect on the next decision.
Follow the [acquisition norm and failed-acquisition exceptions](literature.md#literature-acquisition); reuse adequate local copies and record access failures accurately.
Keep original bytes and useful edition or source explanations under the [source-storage rule](literature.md#local-pdf-storage).
A compact section in an existing record is sufficient; no separate search-log directory is required.

Discovery, successful download, statement checking, and proof review are distinct activities.
Apply verification labels only to the work actually done, and follow [dependency follow-up](literature-audits.md#searches-and-dependency-follow-up) when evidence changes a consumer's applicability, adoption, assessment or remaining obligation.

Prepare selected [literature](literature.md#source-preparation), retain [substantive findings](records.md#substantive-material-retention) and keep [computation inputs and evidence](computations.md) at their responsible homes.
