# Human Identity and Numbering

## Git and GitHub connection checks

Establish the actual target, account or authentication channel, and scope of authority.
Use relevant checks for the actual transport and reuse evidence while the target, permissions and execution context apply.
An authorized read may itself establish read access.
Use the appropriate channel for Git SSH, authenticated GitHub tooling or anonymous public HTTPS.
Check the actual effects of diagnostics, and investigate concrete failures under [connection recovery](workflow.md#connection-recovery).
Keep credentials confidential and use the necessary private setup only when an adequate channel needs it. [Private setup](organization.md#machine-local-locators)
Apply the [work-start trigger](workflow.md#shared-repository-work-starts) and the separate [daily official query](../versioning.md#official-version-check) at their own scope.

## Stable keys and local attribution

For first setup collect the author's chosen local path key and separately chosen License name.
Explain their uses, reuse supplied values and ask for an actual replacement for an invalid key.
Preserve canonical spelling and the independently supplied nonempty single-line attribution, including spaces or Unicode.
Read the [local human registry format](../material-format.md#local-human-registry) for supported fields, accepted signatures, GitHub logins and uniqueness.
A human key remains assigned to the same person when display or account facts change.
Record established identity mappings directly and keep the current checkout operator in worktree configuration.
Complete the actual project notice and any applicable checkout binding. [Project attribution](#project-notices-during-setup)

### Project notices during setup

In a new official blank project, add the authorized human's attribution after the complete existing root LICENSE.
Preserve its text, Apache 2.0 terms and actual upstream and third-party notices, including names and historical years.
Limit the added notice to the human's own project contributions or modifications and keep the chosen name exactly.
By default use the new project's actual establishment year.

```text
Additional project copyright notice

Copyright 2026 Alice Smith

This notice applies to original contributions made by Alice Smith
in this research project, excluding the upstream ACME framework.
```

Reuse a sufficient existing notice for the same human and contribution scope.
For an existing project preserve its actual notices and bound identities during cloning, upgrade and copying.
An authorless preparation waits for human-selected identity facts before registration and attribution.
Determine the actual project purpose before assigning a project notice.
Verify the actual configuration, registration, LICENSE and necessary checkout binding.

## Repository names and use environments

Identify Git management from the selected root's Git administration, including a worktree pointer.
For ordinary personal use without Git, register one actual local human and retain `repository: null` when unnamed.
For a Git-managed research project, confirm the human-chosen project key and actual worktree binding before research writing and delivery.
Permit project reading and needed setup while registration is pending.
Validate a selected repository key as ASCII letters, digits and internal hyphens, and ask the human to replace an invalid choice.

For an actual new project prepared from the official blank source, set `repository`, `repository_display_name` and `repository_abbr` to actual project choices or null, whether copied or cloned.
The official name is valid if expressly chosen by the human.
Existing research, official source, upgrade and inspection checkouts keep their actual purpose and established configuration.
Preserve research, historical source facts and allocation and execution conditions when setting up Git.

Display name and abbreviation are independently chosen nonempty single-line values that can include spaces or Unicode.
When both are known, set the root README title to `# <repository_abbr>: <repository_display_name>` with faithful Markdown escaping and preserve the rest.
When one is missing, keep the heading and state the actual missing choice if their setup is requested.
A repository key update preserves independent display choices and past provenance.

Use the actual Git project remote under [target selection](#shared-repository-updates-and-integration).
At remote setup or when fresh relevant facts are needed, a different actual GitHub repository name can warrant a nonblocking suggestion about the local key.
Change the local key only on the human's chosen update and maintain its direct current consumers.

### GitHub Topic during project initialization

Use the exact Topic `acme-math` when authorized to initialize the selected project GitHub remote, subject to explicit limits on metadata edits.
Confirm the actual target, account and scope.
Use a repository setup action or separate actual request for Topic writes.
Preserve existing Topics by adding the label only when absent.
When using the replacement API, send the complete retained set including `acme-math`. [GitHub Topic API](https://docs.github.com/en/rest/repos/repos#replace-all-repository-topics)

Keep the actual visibility, owner, name, branches and other settings.
Topic names have the platform's public visibility, while repository access follows its actual rights. [GitHub Topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)
Verify the resulting set from the repository metadata or applicable write response.
Report any concrete unfinished metadata step and continue independently authorized setup or work.

## Checkout binding and personal operators

Bind the actual registered human in the selected checkout's Git `config.worktree`.
Use `git rev-parse --git-path config.worktree` to identify it.
Verify the binding for a new checkout or a changed operator.
Refuse research writes when `research.actor` is unbound, unknown or automatically copied into the checkout.
In an unversioned personal folder, use its own explicitly identified registered human and disregard an enclosing checkout's Git binding.
A Git-managed checkout remains under its Git rules when Git is unavailable.

Before enabling worktree configuration, preserve main-worktree-only `core.worktree` and `core.bare=true` in that worktree's configuration and resolve relevant dormant settings.
Use the actual human's registered key.

```powershell
git config extensions.worktreeConfig true
git config --worktree research.actor HUMAN
git config --worktree --get research.actor
```

The worktree binding selects the operator, while the effective name and email identify the committing contributor.
Use supplied and authorized [signature mappings](../material-format.md#local-human-registry) and verify the actual signature when committing.
Keep any necessary Git configuration changes scoped to the checkout.
Apply the [collaboration boundary](#collaboration-maintenance-and-conflicts) to cross-author work and retain external originals' provenance.

<a id="collaboration-maintenance-and-conflicts"></a>
## Direct collaboration, maintenance and conflicts

Collaborators work on their own machines and working copies and synchronize tracked content through the shared project remote.
For research, use one working copy of a project per human on each device.
The same human may continue across devices, keeping effective conditions and retiring a genuinely replaced copy from research use. [Continuous execution and stops](workflow.md#continuous-execution-and-stop-boundaries)
Keep private settings and original literature at their [local homes](organization.md#machine-local-locators).
A worktree's binding is shared among its active sessions.

Each C/T/S/D/R/L/U/J material has one registered human author, including a joint Task.
Maintain shared registries and derived navigation within actual authority.
Expressly assigned writers may edit the actual shared document and its local records under the [joint-writing rule](writing.md#explicit-joint-writing).
Beyond initial adaptation, an established author revises their own body within current authority.
Explicit `local_human` correspondence can establish same-human authority for an externally represented author.
Another human's substantive correction uses that contributor's own material with exact references.
An authorized locator-only repair may update corresponding references while preserving the selected object, mathematical meaning, adoption and checked scope.
Keep Task ownership, execution authority, development roles and the affected authors' [coordination disposition](records.md#shared-mathematical-coordination) within their own scope.

Resolve administrative or integration discrepancies directly under the applicable rules and ask only for a decisive fact or intent.
When a conflict is substantive, preserve both mathematical accounts, identify affected inputs and obtain authority for the scoped mathematical recheck.
Reuse any authority already covering the actual recheck.
Apply substantive editing only within actual author authority after that check.
For use across distinct repositories apply the applicable [intake scope](intake.md#scope-and-routing).

## Identifier and repository identity

Use [material addresses](../material-format.md#identity-and-author-header) and their actual local or acquired identity.
Preserve established local and original family correspondence with true source and transport facts. [Onward selection](intake.md#homes-and-independent-reuse)

`repository/config.json` owns project settings, display choices, allocation bounds and optional public participation.
Obtain remote addresses from native Git.
Keep machine settings in the [runtime home](organization.md#machine-local-runtime).
Before Git delivery reconcile numbered sponsor allocations and affected acknowledgements. [Sponsor numbering and anonymity](public-support.md#number-and-acknowledge-sponsors)

Use the respective formats for local human keys and external repository and person correspondences. [Local people](../material-format.md#local-human-registry) · [External identities](../material-format.md#local-external-identities-and-correspondence)
Keep both sides of external correspondences coherent after rereading the affected files.
Establish identity from actual evidence.
Interpret captured external numbers within their own repository and translate necessary associations on transfer.
Reuse this repository's returning originals in place and preserve selected distinct external contributions.

## Allocation and concurrency

Reserve numbers in the actual namespace under the [format](../material-format.md#material-family-allocation-state).
Preserve the largest issued bound even after retirement or a failed write, subject to the [verified tail-strategy reuse rule](strategies.md#retiring-and-reusing-a-strategy-address).
Establish prior issuance before initializing an untracked namespace and give `--floor` the first permissible number.
For fresh reservations, use [allocate.py](../../scripts/readme.md#allocate-a-number) and verify the returned address before direct authoring.
A new physical revision preserves its established family.
Use the [draft rule](records.md#identity-and-versions) when retiring or reusing a D address.
Use the [strategy rule](strategies.md#retiring-and-reusing-a-strategy-address) when retiring an S or reusing its address.

Before final delivery or retry, compare actual new issuances and necessary earlier allocations on both sides, including unpublished fixed or committed material.
Distinguish reuse from independent issuance even with an empty retired path, equal counters or a clean merge.
Keep the larger affected bound when the requirements for a lower strategy bound are unresolved or there is a competing issuance.
Check actual family occupancy and use a distinct permitted position for a genuine collision.
Preserve both sides' authorship, exact reviewed inputs, scope, source provenance and adoption.
Resolve references only after establishing their intended object.
Use the [conflict procedure](#collaboration-maintenance-and-conflicts) where mathematical evidence conflicts or report an unresolved scope.

Reread current registries and declarations immediately before direct edits and preserve concurrent and unrelated entries.
Coordinate changes to the same decision history or selector and reconsider prepared edits if the predecessor changed.
Shipped writing scripts use the short `repository/.lock`. [Tool options](../../scripts/readme.md)

<a id="submission-checks"></a>
## Git delivery

Authorized repository writing includes ordinary scoped commit and push to the applicable project remote by default, subject to actual capabilities and explicit limits.
Use this rule for framework development, maintenance, installation, upgrades, copying and research writing.
Read-only work retains its scope.
Before research writing or delivery in a Git-managed research project confirm its chosen name and worktree binding.
Select the actual project remote and branch under the [integration rule](#shared-repository-updates-and-integration).
Honor local-only, commit-only, offline, deferred synchronization and other publication limits.

Deliver a coherent authorized batch with truthful status and each contribution's attribution.
Share useful progress during the round where it affects collaboration, including exact evidence for new results, gaps and decided routes.
Preserve unrelated work and keep [private and local content](organization.md#machine-local-locators) outside public delivery.
Commit when a deliverable exists.

<a id="push-preparation"></a>

Use current branch facts before finalizing a remote batch's new numbers, versions and fixed references.
Complete necessary integration and resolve affected issuance and reference consistency. [Allocation](#allocation-and-concurrency)
Reuse applicable work-start or push preparation facts, including the relevant board topics when enabled.
An authorized first push can proceed when a fresh check confirms the target branch is absent.
First installation also applies its [empty-target conditions](../agent-actions.md#first-install-empty-target).
Defer affected publication when the branch or integration remains unresolved.

Coordinate the selected worktree batch, index and tip serially.
Preserve unrelated staged work and inspect actual files, effective author and committer, the whole outgoing chain, and the resulting commit and navigation.
Reuse relevant construction checks and repeat the scope affected by a repair or changed input.
For a plain delivery instruction, verify the actual delivery scope rather than launching unrelated research checks.

Publish an already committed pending batch first in that authorized delivery sequence.
Handle a concrete delivery blocker with the smallest necessary committed repair.
Before push, verify the outgoing tip contains the current target.
If the target advances or fast-forward delivery is rejected, retrieve and integrate it preserving history and repeat the affected reference, allocation and delivery checks.
Confirm the remote tip after authorized push.
Handle other failures under the actual host or platform requirements. [Workspace permissions](workflow.md#workspace-boundaries)

Use established repository destination and visibility.
Obtain authority covering distinct operations such as remotes or visibility changes, PR or release creation, branch-protection changes, history rewriting and force-push.

<a id="shared-repository-updates-and-integration"></a>
### Project remote updates and local integration

Use native Git to identify the actual project target, normally the current branch's upstream unless the human selects another.
When the upstream is absent, use sufficient actual instructions and Git facts.
Clarify a decisive ambiguity and distinguish project targets from reference-only, intake and official sources.
Follow the [work-start trigger](workflow.md#shared-repository-work-starts) and actual offline, read-only and fixed-input limits.
An actual fetch can establish fresh branch facts and obtain necessary commits.
A fixed selected source stays at its assigned revision.

If the project tip is already included, proceed with applicable work.
Apply the [integration capability and delegation rule](workflow.md#integration-capability-and-delegation) to required integration judgments and result checks.
When integration is needed, fast-forward if possible or merge normally preserving both histories.
Routine authorized integration includes a necessary local merge commit limited to its actual scope.
Before changing the working copy, inspect incoming changes against active writes, reads, verification and prepared inputs.
Protect pending edits, unrelated index entries and contributor attribution.
Pause only affected work when needed to preserve consistency, and defer integration if it cannot be coordinated safely.
Apply this at work start, delivery preparation and retry.

Read affected current rules, contracts and evidence before using integrated changes.
Check actual identity, input correspondence, review and dependencies under [prepared-input applicability](workflow.md#prepared-work-and-input-applicability) and the [conflict rule](#collaboration-maintenance-and-conflicts).
Use explicit consumer adoption for changed inputs and preserve actual Task authority, stops and allowances.
Same-repository collaboration uses Git integration. [Intake scope](intake.md#scope-and-routing)
On a concrete failure, use [connection recovery](workflow.md#connection-recovery) where applicable and report the scope that still cannot proceed.

### Explicit material checks

Select the affected files and working or fixed Git view.
Use the checker within its stated scope. [check.py](../../scripts/readme.md#check-selected-files)
For an index or commit check, materialize the intended bytes and required inputs with native Git.
For a registry change inspect actual counterparts, occupied positions and consumers of affected correspondence.
Read necessary incoming references and source evidence in their own repository and version.
Use the [format and responsibilities table](../material-format.md#explicit-checks-during-construction) and [selected-source check](literature.md#selected-source-checks) for the applicable mechanical and content work.
Report actual findings and limits.
