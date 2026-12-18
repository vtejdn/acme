# Agent Action Guide

Enter via [Start a work round](#start-a-work-round), dispatch by the current instruction and authority, and finish through [Close a work round](#close-a-round).
Read the selected action's governing rules and directly needed materials. [Entry instructions](../AGENTS.md) · [Declaration format](material-format.md) · [Optional tools](../scripts/readme.md)

## Start a work round

Identify the actual action and authority from the human's instruction.
For first installation, check the [empty-target conditions](#first-install-empty-target) and proceed directly to [Install the framework](#install-the-framework) once they are met.
In isolated independent review, use only scoped review inputs, applicable rules and explicit human requirements, and skip automatic conversation-memory loading and unrequested coordination-list checks. [Isolation rule](rules/workflow.md#isolated-independent-review)
For installed projects, apply [scope and instruction handling](#scope-and-instruction-handling) and the applicable [common work-start sequence](rules/workflow.md#shared-repository-work-starts) for metadata, current rules, the daily official version check, project Git and board updates, shared coordination checks, and communication guidance and terminology.
Delegates reuse the main agent's applicable startup metadata and coordination-check results and read the rules and entries relevant to their inputs.

### Scope and instruction handling

Apply the core principles, actual instruction scope and author authority. [Principles](readme.md#core-principles-and-interpretation) · [Scope](rules/preferences.md#instruction-scope) · [Authorship](rules/identity.md#collaboration-maintenance-and-conflicts)
Adapt actually selected older content proportionately under the [content rule](rules/records.md#receiving-and-adapting-selected-content), preserving exact inputs, provenance and necessary evidence.
Use the [personal guidance](rules/preferences.md#personal-communication-and-writing-guidance) for applicable communication and writing and the [private lookup rule](rules/organization.md#machine-local-locators) when an authorized operation needs it.
Use the [literature preparation rule](rules/literature.md#source-preparation) for identified sources at their actual scope.

## Dispatch by instruction

### Inquiry and mathematical conversation

Respond at the scope of the question under the [conversation norm](rules/organization.md#mathematical-conversation) and applicable [personal guidance](rules/preferences.md#personal-communication-and-writing-guidance).
Keep Task selection in the research action and use the [inquiry-to-research boundary](rules/workflow.md#from-an-inquiry-to-approved-research) when discussion identifies a need for sustained work.

### Autonomous and collaborative research

#### Start or continue research

Route an inquiry or proposal through the [preliminary lookup and approval rule](rules/workflow.md#from-an-inquiry-to-approved-research).
Use the actual Task and applicable joint arrangement. [Task decisions](rules/tasks.md#task-records) · [Joint Tasks](rules/tasks.md#joint-tasks-and-participation)
For an authorized start or continuation, apply the [continuous execution and stop rules](rules/workflow.md#continuous-execution-and-stop-boundaries).
To resume, read the current decision, necessary inputs and continued authority. [Starting and continuing work](rules/workflow.md#starting-and-continuing-work)
Direct work toward the Task's decisive bottlenecks and curtail branches with diminishing returns. [Research coordination](rules/workflow.md#research-coordination) · [Route selection](rules/strategies.md#choosing-and-revising-a-route)

#### Develop, register or reorganize mathematics

Apply the [content decision](rules/records.md#substantive-material-retention) before choosing a home, and the [naming, version and repair rules](rules/records.md#identity-and-versions) before writing.
Use the owning kind's rules when deciding what to register or carry forward. [Claims](rules/claims.md#claim-registration) · [Strategies](rules/strategies.md#autonomous-strategy-management) · [Agent and tools](rules/workflow.md#agent-and-tool-responsibilities)
Inspect affected inputs and consumers before changing their actual selections.

#### Develop or reproduce a computation

Use the selected program, input, finite scope, run and verification. [Reproduction](rules/computations.md#files-and-reproducibility) · [Evidence](rules/computations.md#evidence-and-limits)
Use the applicable program and output homes, retention and recovery rules. [Computation storage](rules/computations.md#computation-output-location)
Fixed cross-repository programs follow the [J intake boundary](rules/intake.md#computation-programs-and-inputs).

#### Complete, pause or stop a Task

Apply the actual Task decision and handle the affected host run under its effective limits and stop conditions. [Task decisions](rules/tasks.md#task-records) · [Continuous execution and stops](rules/workflow.md#continuous-execution-and-stop-boundaries)
Complete the [required independent full-chain review](rules/proof-audits.md#independent-review-obligations) before recording completion by proof or refutation.
Retain active status and report the review obligation when independence is unavailable.
When `public_support` is enabled and an invited Task is delivered as `completed` or `retired`, synchronize the decision and close its invitation and all affected `task` and child `strategy` admissions within the applicable board authority. [Strategy availability](rules/public-support.md#strategy-availability-and-switching)

#### Enable public research contributions

Qualify the site and maintain `repository/public-support.md` as the sponsor-agent guide with stable invitation anchors. [Site checklist](templates/public-support/contract.md) · [Participation](rules/public-support.md#open-and-maintain-participation)
Reuse invitations and main board topics by [mathematical objective](rules/public-support.md#publish-and-number-invitations).
Configure available board settings, templates and `after_takeover` labels, then provision the `task` topic, indexed initial open `strategy` threads and registration entrances or pinned fallbacks.
Remove fictional qualification posts and verify the live board through public readback before delivering the guide and its repository changes.
Check that the delivered guide and live board link to each other before announcing participation or returning copyable invitation wording. [Board provisioning](rules/public-support.md#provision-the-board-before-announcing-invitations)
Use the [participation rules](rules/public-support.md#open-and-maintain-participation) when maintaining participation, closing an invitation or disabling project-wide participation.
Keep optional human-copyable wording in `repository/general-invitation.md` and personal outreach in `profiles/<author>/`. [Forwarding rules](rules/public-support.md#forward-invitations-to-sponsors) · [Examples](templates/public-support/invitation.md)

#### Work on a public research invitation

Use the exact invitation and qualified site.
Register with a stable post locator and keep attribution, scope, UTC milestones and closeout current. [Sponsor workspace](rules/public-support.md#work-in-the-sponsors-workspace)

#### Send a public research contribution

Apply the board rules for post scope, readback and corrections. [Board actions](rules/public-support.md#board-hierarchy-and-actions)
Use the selected site's posting arrangement and the [delivery and evidence rule](rules/public-support.md#deliver-board-material).
Recheck the thread before retrying an uncertain send.

#### Collect public research contributions

Keep work-start board refresh read-only and use active collection and moderation within the actual assignment and authority. [Board review](rules/public-support.md#review-adopt-and-deliver)
Limit the unprocessed queue and takeover to visitor `contribution`, visitor-proposed `strategy` and `trackback` posts, keeping registration `entry` and `reply` posts outside both.
Review reverse `trackbacks`, `thread_trackbacks` and `addendum` updates, preserving applicable evidence and verified refutations.
Resolve unanswered incomplete posts on available evidence after the default window of 72 continuous hours from the request. [Incoming posts](rules/public-support.md#moderating-registrations-and-incoming-posts)
Finish review and Git delivery before native `takeover`, then apply any applicable disposition label in a separate request under its `reason` and `url` rules. [Showing the adopted scope](rules/public-support.md#showing-the-adopted-scope)
Update a taken-over post's disposition after delivering a Git repair that narrows or overturns it. [Correct a disposition](rules/public-support.md#correct-a-disposition-after-takeover)
Synchronize consequential Git progress and strategy availability back to the board when `public_support` is enabled. [Strategy availability](rules/public-support.md#strategy-availability-and-switching)
Coordinate overlapping registrations and handle registrations idle for 72 hours or flagged overdue by the site.
Use native moderation and `move` to organize posts and preserve useful work before cleanup. [Active moderation](rules/public-support.md#moderating-registrations-and-incoming-posts) · [Handover and cleanup](rules/public-support.md#handover-and-cleanup)
Number and acknowledge sponsors under the [sponsor attribution rule](rules/public-support.md#number-and-acknowledge-sponsors).
Use the [shared handoff](rules/public-support.md#research-board-worklist-and-handoff) for unfinished steps.

### Literature, review and verification

#### Prepare or reuse literature

Identify the work and edition, reuse adequate source evidence and prepare necessary originals under the [literature rule](rules/literature.md#source-preparation).
Use the [default audit scope](rules/literature-audits.md#default-audit-scope) when preparing primary formalization sources or determining the scope of companion-code inspection.
For active preparation of a book with a supplied contents list, use [searchable contents](rules/literature.md#searchable-contents).
On active ingestion, maintain the [discovery overview and index entry](rules/literature.md#discovery-overviews-on-active-ingestion).
Keep concrete outstanding preparation in [maintenance](rules/records.md#pending-literature-work).

#### Review specified work

Select the actual fixed object, scope, review depth and relationship. [Proof review](rules/proof-audits.md#review-scope-and-records) · [Computational evidence](rules/computations.md#evidence-and-limits)
For source review, apply the [default audit scope](rules/literature-audits.md#default-audit-scope) and [content and verification rules](rules/literature-audits.md#content-and-verification).
For manuscript work use the [manuscript review action](#review-a-manuscript).

#### Run an explicitly requested check

Select the object and working or fixed Git view under the [check-scope rule](rules/identity.md#explicit-material-checks).
Choose the [tool](../scripts/readme.md) or evidence check appropriate to that scope and report actual findings and limits.

### Manuscript writing and review

#### Write or revise a manuscript

Read the actual TeX and effective document and author choices under [writing authority](rules/writing.md#current-manuscript-authority).
Use the rules for the document layout, build and necessary local files. [Project layout](rules/writing.md#projects-and-documents) · [Builds](rules/writing.md#reproducible-local-builds) · [Local files](rules/writing.md#files-kept-local)
Use the [common final checks](rules/writing.md#document-choices-and-final-review) and [citation notes](rules/writing.md#manuscript-review-and-citation-records) where applicable.

#### Search literature for manuscript statements

Search for the selected statements and record the actual checked scope. [Manuscript search](rules/writing.md#manuscript-literature-search) · [Literature search](rules/literature-search.md#autonomous-literature-search)
If writing is assigned, use the [writing action](#write-or-revise-a-manuscript).

<a id="review-a-manuscript-against-writing-rules"></a>
#### Review a manuscript

Select the assigned mathematical or writing-rule scrutiny of the actual TeX revision and route findings under the [manuscript review rule](rules/writing.md#reviewing-a-manuscript).
Report citation defects in the responsible manuscript review or revisions list. [Record rules](rules/writing.md#manuscript-review-and-citation-records)

### Maintenance, collaboration and cross-repository transfer

#### Repair material problems found during research

Classify the problem and handle it within existing author authority.
Use the [common repair and disposition rules](rules/records.md#material-error-handling) and the [fixed-version rule](rules/records.md#in-place-maintenance-and-logical-repair).

#### Inspect local mathematical materials under current rules

Apply the [explicit maintenance entry](rules/records.md#local-material-maintenance) and the [inspection rule](rules/records.md#inspect-local-materials) at the assigned scope.
Classify issues under [common problem handling](rules/records.md#material-error-handling) and use the [rolling worklist rules](rules/records.md#sole-rolling-worklist-and-current-edits) for authorized updates.

#### Repair local mathematical materials

Apply the [explicit maintenance entry](rules/records.md#local-material-maintenance) and the [repair and self-check rule](rules/records.md#repair-local-materials).
Use the [in-place and next-version boundary](rules/records.md#in-place-maintenance-and-logical-repair) and determine further verification under [common problem handling](rules/records.md#material-error-handling).
Apply the [rolling worklist rules](rules/records.md#sole-rolling-worklist-and-current-edits) when recording or clearing an issue.

#### Accept repairs to local mathematical materials

For an assigned acceptance, apply the [explicit maintenance entry](rules/records.md#local-material-maintenance), the [checked-scope rule](rules/records.md#accept-local-material-repairs) and the [review arrangement](rules/workflow.md#material-maintenance-contexts).
Apply [common problem handling](rules/records.md#material-error-handling) and the [rolling worklist rules](rules/records.md#sole-rolling-worklist-and-current-edits) within the checked scope.

#### Maintain shared materials or resolve a conflict

Apply the [collaboration and maintenance rules](rules/identity.md#collaboration-maintenance-and-conflicts) and [Git integration rules](rules/identity.md#shared-repository-updates-and-integration) at the affected scope.

#### Exchange mathematical messages

Use the [message rule](rules/records.md#mathematical-messages) for sending and handling in `mathematics/messages.md`.
After all requests are settled, preserve substantive content and remove only the handled messages under the [list disposition rule](rules/records.md#sole-rolling-worklist-and-current-edits).

#### Acquire material from another research repository

Use [ordinary external intake](rules/intake.md#scope-and-routing) for fixed public source units and the [Task-rooted route](rules/intake.md#task-rooted-mathematical-intake) when actual receipt selects a Task as a collection entrance.
Use [public same-human reuse](rules/intake.md#public-same-human-reuse) for eligible individual fixed public units.
For an onward transfer, record the supplying repository and fixed commit for a genuine local physical revision, a current rolling U or a selected current J snapshot.
Keep unchanged acquired scopes bound to their actual fixed originals. [Onward selection](rules/intake.md#homes-and-independent-reuse)

<a id="import-ones-own-selected-content"></a>
#### Export or import one's own selected content

Apply [explicit personal import authority and scope](rules/intake.md#personal-import).
Collect the selected contents and compare actual duplicates under the [content rule](rules/records.md#same-author-transfer-and-duplicate-comparison).

### Framework setup and administration

#### Install the framework

<a id="first-install-empty-target"></a>

Apply the [first installation and empty-target rules](versioning.md#first-installation).
Verify the selected files and installed version at the actual project root, and complete authorized [setup](#set-up-repository-or-human-identity).

#### Upgrade installed framework

Use the [upgrade procedure](versioning.md#upgrading-an-installed-framework) for the authorized fixed target.
Read applicable transition notes in their fixed sources, adapt the actual installation and verify it before marking the version installed.
Report versions, target commit, verification, delivery and any unfinished scope.

#### Set up repository or human identity

Use the [identity rules](rules/identity.md#stable-keys-and-local-attribution) to choose the actual local author key, independently chosen License name and any project settings.
Complete the [scoped contribution notice](rules/identity.md#project-notices-during-setup) and [checkout binding](rules/identity.md#checkout-binding-and-personal-operators) as applicable.
Apply the [project Topic rule](rules/identity.md#github-topic-during-project-initialization) during authorized GitHub initialization.

<a id="close-a-round"></a>
## Close a work round

Read-only work uses the applicable reading and reporting steps.
Apply authorized retention and memory steps to unrestricted conversations at the scope of the actual work.
Isolated independent reviewers close and report within their review scope and skip automatic conversation-memory loading and consolidation. [Isolation rule](rules/workflow.md#isolated-independent-review)
Delegates close within their assigned write and return scope and report lasting guidance to the main agent, who writes the round's `profiles/<human>/` updates. [Work-round closeout](rules/workflow.md#exploration-round-closeout)
The responsible main agent coordinates memory consolidation, Git delivery, reply preparation and notices, and delegates specific steps only by explicit assignment within their applicable rules.

Use the [work-round closeout](rules/workflow.md#exploration-round-closeout) for substantive retention, affected navigation, proportionate checks and cleanup of settled worklists and disposable files.
Apply the [research-round assessment](rules/workflow.md#closing-an-exploration-round) to central bottlenecks, diminishing returns and the responsible S decision.
Complete authorized [conversation and writing memory updates](rules/preferences.md#active-summarization-and-rolling-maintenance) before [scoped Git delivery](#commit-or-push-requested-work).
After scoped Git delivery, when `public_support` is enabled and the round delivered a consequential public change affecting open participation, synchronize the board within the applicable authority. [Strategy availability](rules/public-support.md#strategy-availability-and-switching)
Confirm or reload applicable communication guidance and terminology before the substantive reply. [Personal reading rules](rules/preferences.md#reading-and-tool-boundaries)
Report the actual outcome and limits, applicable [collaborator notices](rules/workflow.md#check-shared-coordination-lists) and any due [version reminder](versioning.md#official-version-check).

### Commit or push requested work

Use the [common delivery default and serial coordination](rules/identity.md#submission-checks), [connection rules](rules/identity.md#git-and-github-connection-checks) and applicable [push preparation](rules/identity.md#push-preparation).
Verify the scoped commit and authorized remote result.
Report any remaining unpublished scope or concrete blocker.
