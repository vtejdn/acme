# ACME Framework Versions

The name is Autonomous and Collaborative Mathematical Exploration (ACME).
Repository names and research IDs remain independent.

The sole current framework release identifier is `framework_version` in [framework/version.json](version.json), whose only field is framework_version.
Use three nonnegative decimal integers, `MAJOR.MINOR.PATCH`, without leading zeros, a date prefix or a leading `v`.

## Scope and Compatibility

The version covers common rules, templates, tools and installation guidance as one framework.
Compatibility alone does not justify retaining non-substantive content, including administrative and authorization history; apply the [core principles](readme.md#core-principles-and-interpretation) and [content-retention rule](rules/records.md#substantive-material-retention).

Assess compatibility for repositories that already have ACME installed and are taking the relevant upgrade.
An upgrade is compatible when ordinary synchronization and bounded merges of local edits let those repositories continue using their existing materials and project setup without substantive maintenance.
An upgrade is incompatible when continued use requires substantive work such as migrating stored material, restructuring project configuration or adapting an existing integration to a removed supported interface.
A change confined to first-installation eligibility leaves installed repositories compatible.

During development before 1.0.0, MAJOR remains zero.
Increment MINOR for an incompatible upgrade and PATCH for other framework changes.

Historical compatibility obligations begin with formal releases starting at 1.0.0.
Development releases in the 0.x series do not promise continued support for their obsolete formats, readers or workflows.
Remove compatibility promises and adapters with no actual supported object.
A test can construct an older input without creating a support obligation.
A future formal release does not retroactively turn 0.x formats into supported protocols.

For formal releases from 1.0.0 onward, assess effects on actual supported releases and consumers and state the applicable compatibility or migration boundary.
This does not require keeping every old parser forever or certifying old mathematics under new rules.
Actual authorship, source assertions, mathematical decisions and recorded review scope remain truthful at every development stage.
Adopting this rule does not issue a release or advance the installed version.

Research content, manuscript revisions, local project choices and personal preferences do not by themselves increment the framework version.
Claim/Task `vN` labels and managed material `name_vN.md` versions keep their own meanings and compatibility checks.
A framework release neither proves a Claim nor certifies a manuscript.

Strategies remain rolling under their stable S identity.
Substantial progress or a local repair within the same mechanism does not require a successor; a genuinely distinct route records its actual lineage.
Fixed mathematical evidence and historical review scope remain separate.

A released identifier must not be reassigned to a different release.
A version number is not an exact byte identity or a review verdict.
Cross-repository intake follows the receiving installation's current rules for the actual selected fixed-source content under the [common adaptation rule](rules/records.md#receiving-and-adapting-selected-content).
Different sender versions, absent installation metadata or lack of current-format support alone do not forbid adequate receiving-side preparation or require changing the sender.
The receiving agent checks the selected mathematics and claimed state for its intended use, original authorship and sufficient fixed-source facts, and prepares a conforming local result with the existing evidence and provenance duties intact.

## Official version tags and upgrade notes

Each commit published to the official ACME repository has its own stable version tag, named exactly by that commit's three-integer framework_version without a leading v.
Preserve released identifiers and tag targets; different published contents require a new released version rather than reusing or retargeting one.
The tag identifies the official source commit, while the installed version metadata remains the sole local version authority.
The official repository and published branch retain the [existing metadata source](#official-version-check), and actual publication follows the [connection and authority rules](rules/identity.md#git-and-github-connection-checks).
This contract grants no commit, tagging or remote-publication authority by itself.

### Contents of an upgrade note

Each new official version ships `framework/upgrade/<target-version>.md` for the transition to that version.
A 0.x distribution carries its active transition note.
Retrieve older 0.x transitions at their official Git tags when needed.
Identify the target version, actual preceding published version, its fixed official source and any restriction on which installations can take the upgrade at the start of the note.
A draft identifies its working baseline and any pending scope until the target and shipped changes are verified at closeout.
The body covers two subjects.

1. **What changed.** Summarize the behavior, interface or file location that changed and identify the affected shipped paths, grouped by feature or by common handling.
   For a removed or moved path, field or call that requires local action, give its exact former name and any replacement.
   Use the predecessor and candidate Git differences to verify coverage of additions, modifications, removals and moves, including supplied human-document changes at their actual language and path scope.
   Link to the responsible installed rule or interface when the reader needs its full contract.
2. **Additional actions for this version.** State what an existing installation must do beyond the [ordinary upgrade procedure](#upgrading-an-installed-framework).
   For each action give the local condition that triggers it, what to change and preserve, any necessary order and the check that establishes completion of that particular adaptation.
   Include steps that must precede replacement, removal of an exclusion or advancement of the installed version when their order matters.
   When the usual synchronization and local merges suffice, say so explicitly.
   A duty first triggered during subsequent research belongs in the change summary.

Ongoing research and operating instructions belong in the responsible rules and tool documentation, and design rationale, construction tests and acceptance cases belong in development materials.
Read each needed transition note in `framework/upgrade/` from its fixed release tree so links resolve to the corresponding files.

## First installation

Select the actual project root and purpose before retrieval or setup.
Existing installed projects follow the [upgrade procedure](#upgrading-an-installed-framework) under an explicit upgrade assignment.
When joining a project, preserve its history, identity and materials and apply the [checkout and identity rules](rules/identity.md#stable-keys-and-local-attribution).

### Empty target

Before ordinary first installation, confirm that the local project root and any specified target remote are empty of project content and history.
Existing empty Git administration may remain.
Check local entries including untracked and ignored files, the index and Git history.
For a target project remote, use a read-only query under the [connection rules](rules/identity.md#git-and-github-connection-checks) to check actual remote refs and history.
This applies also when the local root has no Git setup.
A source or reference-only remote does not take part in the target check.
If a target is nonempty or a necessary check is unresolved, preserve it and report the concrete condition before installing.
With all applicable conditions confirmed, use the chosen project root and keep its existing Git setup.

### Copy and set up

1.
   Obtain the selected fixed version of the [official files](https://github.com/vtejdn/acme).
   Reuse available fixed content or stage it if needed in a creator-owned child of `.tmp/`.
2.
   Copy the common public framework files, including its entrances and complete LICENSE, to the actual project root.
   Retain the target Git setup and omit the source Git administration and history.
   Exclude the source's `.local/` and `.venv/` directories, personal and private profiles, local originals, temporary files, live mathematical worklists, development materials and project research.
   Apply the copying and source boundaries. [Private setup and local originals](rules/organization.md#machine-local-locators) · [Runtime and environments](rules/organization.md#machine-local-runtime) · [Worklists](rules/organization.md#material-maintenance-worklist) · [Temporary storage](rules/organization.md#temporary-storage)
3.
   For a new project, prepare `repository`, `repository_display_name` and `repository_abbr` as confirmed project values or null.
   Complete [identity and checkout setup](agent-actions.md#set-up-repository-or-human-identity) within the actual assignment.
4.
   Verify the selected version, files and entrances in the actual target and preservation of its Git setup.
   Report incomplete setup and clean up the operation's temporary source.
   Delivery uses the [ordinary scoped action](agent-actions.md#commit-or-push-requested-work) when authorized.

## Upgrading an installed framework

The [upgrade action](agent-actions.md#upgrade-installed-framework) is separate from daily metadata checking and [first installation of selected framework files](agent-actions.md#install-the-framework).
One explicit upgrade assignment covers ordinary retrieval, agent-selected adaptation and necessary checks; ask only for a decisive conflict, missing fact or operation outside that authority.

1. Identify the installed version and selected official target, obtain its source in a creator-owned child of root `.tmp/`, and fix the exact target commit.
   Verify the selected official source and agreement among target tag, version metadata and target-version note before preparing installation; a later moving branch tip does not change the selected source.
   Without Git, use available public tag/commit evidence and an archive or selected fixed-source files through ordinary authorized reads and copying, without Git initialization or a required local clone.
   For Git retrieval, acquire only the history and tags useful for that comparison; a shallow checkout does not establish availability of older contents.
   Unavailable necessary source or migration facts remain explicit limitations, without marking the target installed.
2.
   Read the applicable notes between installed and target versions, retrieving earlier 0.x notes from their official tags.
   Combine the affected paths and inspect the local files and necessary direct consumers.
   Resolve references within each note's fixed release source when the current candidate has moved or retired the referenced interface.
   The upgrade includes synchronizing the selected official target's user manuals, human request guides and instruction examples in all actually affected existing languages, including body changes rather than only version literals and links.
   Where there is no local adaptation, use the target's actual content without rewriting unchanged parts, inventing missing translations or executing installed examples.
   When using earlier notes, apply the selected target's common contract to ordinary human-document handling and carry forward the concrete adaptations required by each original transition.
   Use final target files directly, ordering intermediate adaptations only when their actual dependencies require it, without serial complete installations of skipped versions.
   Retrieve older tagged sources when needed to understand local changes or incomplete guidance, without assuming that installed local contents still equal the old official source.
   Resolve or report an unavailable necessary baseline or migration fact as a concrete gap, without assuming no adaptation or defaulting to a whole-library comparison.
3. Before writes, preserve unrelated work and a recoverable baseline of affected contents using ordinary recovery copies when Git is absent, or native Git and necessary temporary preservation when applicable, without requiring a clean worktree, automatic stash or preliminary commit.
   Select replacements and bounded merges from the actual affected files and their local responsibilities; a common file path alone does not authorize overwriting its locally maintained content.
   Read actual local document content and necessary entrances, preserving local additions, purposes and choices while merging applicable official changes.
   Protect committed adaptations, including files in a clean worktree, alongside staged and uncommitted edits; tracked status or comparison with local HEAD does not establish equality with earlier official contents.
   Use earlier official contents, the selected target and actual local text as needed through native Git or ordinary comparison, without deciding replacement from filenames, directory placement, version numbers or timestamps.
   An unavailable earlier baseline alone does not prevent adequate judgment from available facts; if a concrete missing fact or decisive intent conflict prevents a necessary merge, preserve that content, report the gap and finish independent authorized work without claiming a complete upgrade.
   Local adaptation does not freeze the whole file or require keeping obsolete framework usage; make necessary bounded command, path, rule-reference and explanation updates within upgrade authority while preserving the local purpose and choices.
   Preserve the actual named or unnamed configuration, human identities, allocation bounds, profiles, bibliography, source holdings, mathematics, manuscripts and effective Task and standing stop or allowance conditions.
   Exclude the source's `.local/` and `.venv/` and preserve both destination directories. [Machine-local runtime notes](rules/organization.md#machine-local-runtime)
   Exclude source private settings and preserve destination private setup under the [common private-setup rule](rules/organization.md#machine-local-locators).
   If relevant private paths are already tracked or staged, apply that rule's exact-path native Git handling without deleting local files or resetting unrelated index entries.
   Preserve the public participation settings and entrances that remain applicable under the selected upgrade note.
   Complete required collection, evidence preservation and handoff while authorized retrieval from the retiring route remains available.
   Preserve issued invitation numbers and their fixed Git locators when updating or withdrawing the offers.
   Keep the sponsor-agent guide and sole invitation list in `repository/public-support.md`. [Participation](rules/public-support.md#open-and-maintain-participation)
   Preserve reusable human-copyable wording in optional `repository/general-invitation.md` and personal outreach text in the author's `profiles/<author>/` under the applicable privacy rules. [Forwarding rules](rules/public-support.md#forward-invitations-to-sponsors)
   Preserve numbered sponsor credits, the `sponsor_next` bound, adopted mathematics and any active board worklist. [Public support rules](rules/public-support.md)
   Inspect mixed README, AGENTS, ignore and License contents before merging; retire a framework file only after judging its local role and necessary consumers, preserving authorship, original-source facts and actual decisions/review scope under existing rules.
   Read each affected publication page and its necessary entrances to determine whether it remains an example, presents local results or contains mixed content; filename, directory and upstream distribution role do not determine replacement.
   Preserve user-authored results, attribution, publication links and chosen page entrances, even when the page remains at `user-manual/publication-example.md`.
   Apply only necessary bounded framework adaptations within existing authority, retaining local content and entrance intent rather than restoring upstream example prose or resetting a publication entrance to an example.
   Unchanged examples retain their actual purpose and authorized maintenance scope; this does not freeze the entire `user-manual/` directory.
   Direct overwrites used when copying framework files into the blank official source do not govern ordinary research-repository upgrades.
   Synchronizing and merging already published official document bodies is ordinary upgrade maintenance and needs no additional routine body-editing approval.
   Framework-development limits on designing, authoring, translating or auditing those bodies do not restrict this installation work to mechanical edits.
   Independent human-document authoring, substantial rewriting beyond necessary synchronization and adaptation, and new translations follow their actual separate assignment.
4. Complete adaptation and checks at the affected scope before marking the target installed version or reporting success, and verify the final version metadata, files and required migrations agree.
   On failure restore this operation's affected changes while preserving foreign work; incomplete restoration requires a truthful state and remaining-limit report rather than a completed-upgrade claim.
   Preserve any still-needed recovery content before cleanup or handoff; a handoff cannot depend on recovery files held only in `.tmp/`.
   Reread newly applicable rules before affected work continues, preserving current assignment, stopped conditions and allowances; upgrading selects or resumes no research.
5. With an applicable project remote, deliver the verified upgrade and necessary adaptations through the [common Git delivery default](rules/identity.md#submission-checks) and [delivery action](agent-actions.md#commit-or-push-requested-work), then confirm the actual remote result.
   This applies both to an upgrade before starting the original task and to a separately assigned upgrade in a single-author or collaborative repository.
   Reuse existing identity, serial index, outgoing-scope, integration and delivery checks, limiting the batch to this upgrade and its necessary adaptations while preserving unrelated work and staged contents.
   Honor explicit local-only, offline, no-push or postponed-synchronization instructions.
   Without Git or an applicable project remote, complete the authorized local upgrade without creating either for delivery.
   On a connection, permission or integration failure, report local installation, any saved commit and unfinished push distinctly under the existing failure rules, continuing independently supported authorized work without claiming remote success.
   Upgrade delivery neither resumes research nor supplies unrelated publication authority.

After applicable delivery, report actual from/to versions, target commit, necessary adaptations, checks, actual Git delivery result and remaining limitations to the human author, then clean owned temporary work after its use and necessary diagnostics.

Apply the existing connection, [content-retention](rules/records.md#substantive-material-retention), review, [current-rule reading](rules/workflow.md#proportionate-execution) and [temporary-cleanup](rules/organization.md#temporary-storage) duties at their actual scope.
Ordinary agent reading, retrieval and prepared file operations suffice; this procedure requires no dedicated skill, mandatory installer, automatic semantic merger or generic migration engine.
An authorized personal-folder upgrade works without a Git executable, never initializes Git and updates the installed version only after required adaptation and checks succeed.

<a id="official-version-check"></a>
## Official version check and upgrade choice

The official starting repository's published main-branch `framework/version.json` supplies public release metadata.
Use [version-check.py](../scripts/readme.md#official-framework-version-check) or perform the same bounded GET to `https://raw.githubusercontent.com/vtejdn/acme/main/framework/version.json`.
Require that exact final URL, refuse redirects, use a ten-second timeout and read at most 256 KiB.
Validate the single `framework_version` field as a three-integer release and compare it with the installed version.
The [current-rule duty](rules/workflow.md#proportionate-execution) applies before affected work regardless of query outcome.
Continue using the installed rules.

At the [start of a work round](agent-actions.md#start-a-work-round), honor the repository Boolean `framework_update_check`, default true, and any explicit offline instruction.
An invalid setting is reported as a configuration error.
Reuse a valid same-UTC-day success or unavailable result without another request.
A main agent shares the actual result with subagents.
An explicit human recheck or the permission-granted recheck can force a new bounded read.
If host permissions prevent an enabled, non-offline metadata read, request the minimum network access and recheck once after it is granted.
If the request remains unavailable, report the limitation and continue independent authorized work.

The ignored `repository/framework-update-check.json` cache holds four fields.
`last_attempt_on` gives the UTC day of the attempt, `result` is `success` or `unavailable`, and `latest_version` is the verified version or null.
`notified_version` gives the last version actually presented to the human or null.
Publish the actual query result by atomic replacement under the short repository lock and preserve the notification field.
Run network access outside the lock.
A missing or malformed cache is unchecked.
Read or publish these same four fields directly when suitable under the same coordination.

When a verified newer version has not yet been presented, tell the human the installed and available versions and link the official repository.
Ask whether to arrange the upgrade and continue the current assignment.
Record the actual presented version afterward, using `--notified VERSION` or an ordinary scoped cache update that preserves the other three fields.
A reminder leaves upgrade authorization with the human.
An authorized upgrade keeps its selected fixed target and follows the [installed-framework procedure](#upgrading-an-installed-framework).
