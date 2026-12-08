# Human Identity and Numbering

## Git and GitHub connection checks

The agent establishes the actual target, relevant account or authentication channel and authority for the intended remote operation.
Choose relevant connection checks using the actual transport and current evidence; an environment-local skill, gh login or a fixed preflight sequence is optional.
Reuse adequate evidence while the target, account, channel and execution context remain applicable; recheck after a relevant change, an actual failure or when fresh remote branch state is needed.
The authorized read itself may supply connection evidence.
A gh authentication check concerns that gh account, an SSH Git operation uses its actual SSH channel, and an anonymous public HTTPS read needs neither gh authentication nor a repository remote.
When useful, git ls-remote targets the selected remote or explicit URL, without assuming origin.
Check the actual behavior of any diagnostic described as read-only; avoid silently refreshing credentials or changing configuration.
On a connection failure, apply the [common recovery responsibility](workflow.md#connection-recovery) using actual environment and channel evidence, preserving credential confidentiality.
A sandbox's lack of credential access does not establish expired credentials.
Preserve higher-priority permissions and existing task authorization, asking only for a remaining decisive gap in facts or authority.
Connection success establishes the access actually exercised.
Determine authority for remote changes from the current human instruction and the applicable activity rules, including the [common delivery default](#submission-checks) for authorized repository writing.
Local reading, edits, checks, commits and file copying require no per-operation network preflight; a repository task in a Git working copy with a configured remote still applies the [work-start update](workflow.md#shared-repository-work-starts) before substantive work.
The [daily metadata read](../versioning.md#official-version-check) retains its bounded public HTTPS endpoint, cache and separately authorized upgrade boundary.

When SSH private keys or other Git/GitHub authentication material are actually needed and not already supplied by an adequate connection or explicit private configuration, use the [common private-setup and lookup rule](organization.md#machine-local-locators).
Repository-managed credential files default to `profiles/<author>/secrets/`, using the responsible human's actual profile key rather than a Git signature or remote login.
Reuse adequate SSH agents, native SSH configuration, credential stores and host-managed authentication without exporting or duplicating secrets; this conditional lookup is not a mandatory login or per-operation private-file preflight.

## Stable keys and local attribution

Before first human setup, ask together for the author-selected local path key and the independently selected License attribution name, explaining both purposes.
Reuse values that the author explicitly supplied for this setup; ask for whichever value remains missing before registering, binding or adding that human's License credit.
For example, Alice-Smith is an ASCII path key used in local authored-material paths such as SourceKey/Alice-Smith_U001.md, while Alice Smith is the selected License name stored in display_name.
Keys use the existing letters, digits and internal-hyphen grammar without spaces or underscores, and retain collision and reserved-name checks.
For an invalid key, explain its concrete restriction and ask the author to choose another; never sanitize, transliterate or infer a replacement.
The attribution name is nonempty single-line text, may contain spaces and Unicode and is independent of Git/GitHub identities.
Use the existing id and display_name fields, preserving the exact supplied name and the permanent key.
Complete a missing project credit through a bounded edit under the [project-notice rule](#project-notices-during-setup); registration itself does not write LICENSE, and needs no License generator or extra signature field.
An authorless copy or clone of the official blank repository is valid preparation; collect both values at first actual registration, without renaming existing identities or relicensing existing repositories.
Personal use without Git may keep an absent or null repository name; Git research writing and delivery require the human's chosen or confirmed repository name under the [repository name rule](#repository-names-and-use-environments).
An existing shared-repository clone preserves its identity, registrations and materials rather than repeating fresh setup.
Use ordinary registration and, when Git is present, explicit checkout binding; copying files alone neither initializes Git nor binds a human.

repository/people.json registers permanent human IDs, display names, accepted Git name/email pairs and associated GitHub logins.
New human/repository registrations contain no administrative registration timestamp; retained obsolete values are removed from maintained metadata rather than converted or kept as compatibility facts.
Local-human registrations contain no registered_by field or replacement registrar history; remove that retired field from maintained entries while preserving their other facts and actual checkout binding.
Human/repository keys use letters, digits and internal hyphens; underscores separate identifier fields.
Registration checks keys and GitHub logins without regard to case, rejects duplicate Git signature assignments, and retains canonical spelling.
Display-name changes do not rename records.
Correct mappings through traceable framework maintenance; never reassign a human key to somebody else.

### Project notices during setup

After obtaining the official blank framework to establish a new research project, continue with the [installation and setup action](../agent-actions.md#install-the-framework), reusing actual supplied answers and collecting only missing information.
An authorless copy remains preparation while the required human key or License name is missing; do not invent a name or replace an upstream notice.
Keep the root LICENSE in place, including its complete license text and applicable ACME and third-party notices, original names and years.
The upstream Copyright 2026 Sheng Yin is an actual notice, not a replaceable project-author placeholder.
Append the chosen project's notice after the complete existing text as a separate statement limited to that human's original contributions or actual modifications in this research project, excluding the upstream ACME framework and other authors' contributions.
Do not clear the upstream name, refresh its year to the installation year or combine the project author's name into its copyright line.
This addition changes no Apache 2.0 terms, established other license choices or authorship; see the [license's redistribution and additional-statement provisions](https://www.apache.org/licenses/LICENSE-2.0).
No additional NOTICE file, relocated license, fixed notice syntax or new attribution field is required.

For example, an actually supplied name and project-establishment year may yield this independently scoped addition after the full license:

```text
Additional project copyright notice

Copyright 2026 Alice Smith

This notice applies to original contributions made by Alice Smith
in this research project, excluding the upstream ACME framework.
```

Use the new project's actual current establishment year by default and preserve the independently supplied name exactly, including its supported spaces and Unicode.
Do not infer the attribution name from the upstream author, path key, Git signature or GitHub login, or produce an empty-name notice.
Reuse an existing notice for the same actual human and contribution scope; a matching name alone establishes neither identity nor that scope.
Preserve existing notices and historical years during repeated setup, collaboration, cloning, upgrades and calendar changes rather than duplicating or refreshing them.
An existing research-repository clone retains its actual project identity, registrations, materials and notices; reuse the actual human's registered identity, supplement only genuinely missing information or an applicable notice and bind that new checkout when Git is used.
Framework upgrades and copying merge any changed LICENSE text while retaining destination project notices and other applicable content, without repeating initial registration.
Official-source inspection, backup, review, upgrade preparation and maintenance of the official framework itself do not select a new research project or require an additional project notice.
The agent judges actual purpose, identity and contribution scope and inspects the final people.json, LICENSE, necessary configuration and binding; tools validate their explicitly supplied fields and mechanical writes without deciding copyright ownership or completing attribution on the agent's behalf.
Installation, registration, attribution and binding create no Task, E, profile shell or source store and grant no research-start or publication authority.

## Repository names and use environments

Determine Git management from the selected folder's actual .git marker, including a Git worktree file, rather than executable availability or an enclosing checkout.
Without Git management, one explicitly registered local human may research locally with an absent or null repository name, without uploading or publishing local research content.
Authorized reads of the official framework and identified public research sources retain their actual instruction, offline and version-check conditions.
No environment flag, placeholder repository name or second identity registry is needed.

For a newly prepared unnamed personal configuration, use repository: null in repository/config.json while retaining necessary settings and human registration.
Do not derive a repository name from a folder or author key.
When enabling Git, register the human-chosen or explicitly confirmed repository name and explicitly bind the actual checkout before research writing or delivery, preserving existing content, allocation bounds and Task/E conditions.
An existing actual named project needs no repeated first-project registration.
Read-only material inspection and necessary setup or configuration repair remain available before registration.
Repository names use ASCII letters, digits and internal hyphens without underscores or spaces; validate that choice separately from the independent human path key.
Ask the human for an invalid choice's replacement rather than sanitizing it.

A new project copied or cloned from the official blank source must distinguish the official acme name from its own registration.
After identifying the actual new-project purpose, prepare repository, repository_display_name and repository_abbr as the project's actual human choices or null in both downloaded and Git-cloned blank copies, before treating them as project registration.
An inherited valid acme key does not establish a human choice; the same key is permitted when the human explicitly chooses or confirms it, without an official-name detector or reserved-name ban.
Without Git, retain a supplied repository key or null when unnamed; in a Git project, obtain the human's repository name before research writing or delivery, while independent reading and setup remain available.
The actual official repository retains its name, and an existing research-project clone preserves its registered identity and materials.
Determine that purpose from the human request and actual contents, without resetting existing project configuration or materials or using an empty registry alone as a fresh-installation signal.
Source inspection, backup, framework maintenance and project upgrades retain their actual source or target identity and do not repeat new-project registration.
An actual name registration or human-chosen update changes the repository key and its direct current consumers, without automatically changing independently chosen display settings or the README heading.
Preserve the ACME framework name, human keys, material identities and historical source facts.

repository_display_name and repository_abbr in repository/config.json hold the human-chosen project display name and abbreviation, independently of the repository key, human display_name, Git signature and remote address.
Each known choice is nonempty single-line text, may contain spaces or Unicode and retains the human's actual spelling; missing choices are null.
Reuse established project choices or collect the missing choices during actual setup, without deriving them from a folder, author, remote or official framework title.
When both are known, the agent maintains the root readme.md heading as `# <repository_abbr>: <repository_display_name>` by ordinary bounded editing, escaping Markdown as needed to render the chosen text faithfully and retaining the remaining contents.
Changing a display choice updates that current heading, without rewriting the ACME framework name or historical source facts.
Missing choices retain null and the existing heading while independent authorized setup, reading and work continue; ask only for the missing choices when forming the project heading is needed.
Report the missing title choices explicitly; a retained template heading is not a selected project name or completed display setup.
A new research project copied or cloned from the official blank source starts with its own choices or null, rather than inheriting the official project's display settings.
An existing shared-project clone retains its actual settings and heading, and personal-folder use needs no Git or remote setup for these choices.
The optional init helper supplies null display defaults; ordinary configuration and README edits suffice, without new initialization arguments, a heading generator or synchronization mechanism.

Git use supports local research and native versioning without a GitHub account or remote.
An existing Git-managed checkout keeps its Git and binding requirements if the executable becomes unavailable, without falling back to a personal-folder operator.
Individual local Git operations require no repeated network preflight; a task in a Git working repository with a configured remote still applies the [work-start update](workflow.md#shared-repository-work-starts), while the daily public-version read and actual remote delivery retain their own scope.

When first establishing the actual GitHub project remote, after a relevant target change or for a remote operation needing fresh facts, compare the selected remote's repository name component with the registered local name.
An official framework source, intake source or reference-only upstream is not automatically that project remote, and a GitHub login selects no repository.
A difference permits a non-blocking suggestion to update the local repository key; keep the local name unless the human chooses the change, and maintain independent display settings only under their own choices.
The mismatch alone blocks neither local research nor an otherwise authorized remote operation.
Do not automatically rename the remote repository, derive a local choice by sanitizing the remote name or rewrite remote configuration to remove a mismatch.
Use the actual target address, account/channel and authority independently of name matching, reusing still-applicable evidence without a reminder registry or comparison on each local read.

### GitHub Topic during project initialization

Use the exact GitHub repository Topic `acme-math` as the common discovery label for declared use of this framework, without versioned labels, owner-specific variants or alias handling.
When the human requests help setting up or initializing the project's GitHub remote repository, adding this Topic to that actual selected project is part of the same authorized initialization work.
This includes creating and connecting the chosen project remote or completing requested initialization with an existing GitHub repository, without a separate routine Topic confirmation, permission sentence or adoption record.
Honor explicit limits such as local remote configuration only or no GitHub metadata changes; a direct instruction to add the Topic to a selected existing project supplies its actual maintenance scope.

Establish the actual project target, account or channel and initialization scope under the [connection responsibilities](#git-and-github-connection-checks).
An official source, reference-only upstream, intake source or another repository owned by the account is not automatically the target.
Authentication or SSH-only assistance without a project-initialization assignment selects no Topic write.
Ordinary reading, cloning, framework copying or upgrade, fetch, merge, commit and push do not themselves select initialization, an account-wide scan or a recurring Topic check.
Other hosting platforms retain their actual setup behavior without emulating GitHub Topics or moving the project to GitHub.

Use adequate actual Topic information from initialization or an appropriate read to preserve every existing Topic and add `acme-math` only when absent.
Reuse an already present Topic without rewriting the set or adding another label.
Choose an adequate available GitHub connector, API or browser capability; GitHub CLI and a new helper are not prerequisites.
The REST [Topic replacement operation](https://docs.github.com/en/rest/repos/repos#replace-all-repository-topics) replaces the whole set and needs appropriate repository-administration capability, so supply the retained set with `acme-math` included when choosing it.
Successful Git transport alone establishes no Topic-administration permission through another channel.

Preserve the selected visibility, owner, name, branches, description and protection settings.
Under [GitHub's Topic behavior](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics), Topic names are public even on private repositories, while private-repository discovery depends on actual access.
Keep a private repository private; public discovery filters grant no access or publication authority.
The freely chosen label supplies neither exclusive ownership of its name nor complete discovery, certification, mathematical authorship, correctness, proof review, intake acceptance or Task/E authority.
Adding it selects no research Task, creates no E and changes no effective execution condition.

Verify the actual resulting Topic set through an adequate write response or repository metadata/UI observation, without requiring immediate public-search appearance or using a search hit as the metadata verdict.
On a connection, permission or platform failure, apply [permitted recovery](workflow.md#connection-recovery), preserve other metadata and complete independent authorized setup or delivery work.
Report the concrete unfinished Topic step and useful human action in the ordinary setup reply, without claiming success, repeatedly seeking unchanged authorization or creating another worklist or registration account.
A missing Topic blocks neither ordinary research, material use nor Git delivery; retain actual host permissions and required human interaction without automatic privilege or credential changes.

## Checkout binding and personal operators

Each Git working copy binds research.actor and its worktree scope in Git's config.worktree, located with git rev-parse --git-path config.worktree.
Sessions in the same checkout read the same binding; linked worktrees bind independently.
identity-bind enables extensions.worktreeConfig and confirms only the selected checkout.
It removes the legacy shared actor after installing that explicit binding.
A new clone, a newly added worktree or a deliberately changed operator needs identity-bind.
Unbound, unknown and automatically copied bindings refuse research writes.
Ordinary folder use requires no Git installation or initialization; determine its operator from the currently explicitly identified human and existing human registration.
Without Git, the default supported use is one local human working personally on local files, without local multi-author collaboration, checkout arbitration or signature/history checks.
An authorless folder remains preparation until its actual first human is registered; the personal folder then uses that one registered human without inheriting an enclosing checkout's Git binding.
Retain external originals' actual attribution, necessary provenance and the same-human or separately authored correction boundary when receiving them.
Git binding, signature and delivery requirements apply to Git workspaces, and Git-dependent tools retain their actual prerequisites.
Worktree scope uses Git's administration identity, so moving a working directory does not by itself change its operator.
The global Git configuration is not changed.

Before enabling the extension, the binding tool preserves main-worktree-only core.worktree and core.bare=true settings in the main worktree configuration.
It refuses conflicting dormant settings and restores the original configuration if enabling fails.
It does not infer the former operators of other worktrees from a shared legacy value.

```powershell
python scripts/research.py identity-bind HUMAN
python scripts/research.py identity-add Another-Human --display-name "Another Human"
```

Binding changes the operator; it does not change the Git name or email.
Registration stores supplied Git signature and account mappings without configuring user.name or user.email.
The effective Git signature must identify the actual contributor through the registered name/email mapping.
Check it when a commit is actually needed, reusing correct settings and limiting any necessary changes to the selected checkout rather than global configuration.
The author key, License display_name, project display settings, checkout operator, effective Git signature and selected remote retain their separate responsibilities; optional init success does not establish that all have been set.
The identity-add example is not authorization to register a collaborator.
Supply their actual Git/GitHub mappings through the options when available.
Establish a source creator's correspondence before intake; matching display names alone are insufficient.

New local materials identify their actual registered human author.
Apply the [collaboration and maintenance boundary](#collaboration-maintenance-and-conflicts) to cross-author work.
Original imported authorship and exact source binding remain provenance through the receiving repository's registered external identities.
Git registration checks the current checkout operator without retaining a registrar history.
Acquisition and execution record their actual operator; reviews retain their actual checking relationship, and unknown historical attribution remains unknown.

<a id="collaboration-maintenance-and-conflicts"></a>
## Direct collaboration, maintenance and conflicts

Registered human collaborators use their own machines and local working copies of the shared research repository, synchronizing through GitHub or another Git hosting platform with push, pull and merge.
References to the shared repository and its existing checkout mean each human's own local working copy.
Different humans sharing one machine, operating-system account, physical working copy or private storage are outside the default supported scope.
Apply this scope without machine identification, isolation certification, private-file inventories or mandatory environment preflight.
Private settings and originals retain their [local-only boundary](organization.md#machine-local-locators).
The framework supports one working copy of a given repository per human author on each device.
The same author may use their own different devices, synchronizing tracked project work through ordinary remote push, pull and merge under the [work-start and integration rules](#shared-repository-updates-and-integration) and [delivery default](#submission-checks).
Using another device does not itself require retiring the first device's working copy or declaring a replacement.
Multiple research copies of the same repository on the same device, including extra clones or parallel research worktrees, fall outside the supported scope.
Distinct projects, source inspection, selected backups and upgrade preparation keep their actual purposes rather than automatically becoming another research working copy.
Preserve local E and known effective conditions during cross-device continuation under the [execution rule](execution.md#responsibility-and-version-boundary).
When a device or working copy is actually replaced, retire the replaced copy from research use and continue under the same rule's existing same-human handoff.
Judge the actual device and use context from current instructions and ordinary Git facts, without device identifiers, a device registry, an environment inventory, copy detection or cross-device locks.
Within each human's working copy, the actual operator binding remains shared by its chats and does not change another author's mathematical or manuscript choices.

Each collaborator maintains shared registration and derived navigation at their responsible scope.
Every canonical C/T/S/D/R/L/U/J material retains exactly one human author, including a joint Task.
An [explicit joint-writing assignment](writing.md#explicit-joint-writing) permits its named responsible writers to maintain the expressly shared manuscript/presentation sources and document-local writing records within that scope.
Its joined writing-container label creates no registered human or canonical material author, Task participation or E authority.
Each writer keeps their own working copy, actual operator binding and Git attribution, coordinating overlapping edits under the ordinary rules without a group account or recurring per-writer permission.
The assignment leaves unrelated documents, canonical mathematical materials, fixed evidence, source facts and private settings under their existing boundaries; the directory label alone grants no permission.
Initial intake preparation follows the [common adaptation rule](records.md#receiving-and-adapting-selected-content); later corrections to another human's document belong in the correcting human's own suitable material with exact references.
Substantive mathematics and general body/layout changes retain that author boundary.
A locator-only repair that preserves the actual object, mathematical meaning and adoption/review scope is shared maintenance under actual authorization, including corresponding references in another author's material.
Repair necessary downstream references together without inventing a mathematical version, decision, date or review; this exception grants no substantive author takeover or development-role permission.
Outside that bounded locator-only repair and the expressly shared writing sources and local records above, only the same established human may directly revise the body under actual authority and applicable version/evidence requirements.
For an external representation, an explicitly adopted local_human correspondence in the existing external-person record can establish that relationship; names, a write argument or changing the checkout binding alone cannot.
Do not take over another human's Task/E.
Shared administration needs no per-author approval, additional review or maintenance receipt.
Shared maintenance, erratum and messages entries retain separately attributed human contributions under the [coordination rule](records.md#shared-mathematical-coordination); their affected-author cleanup and sender archive boundaries grant no additional body-editing authority.
For sufficiently resolved local maintenance/erratum concerning an external original whose human author does not participate here, the actual responsible receiving human uses the [local disposition boundary](records.md#receiving-side-local-disposition), without inventing authorship or same-human correspondence; participating authors and message originals retain their own boundaries.
Existing activity-specific roles and publication boundaries retain their scope.

Classify an actual maintenance or integration conflict by its content into two kinds:

- Resolve administrative inconsistencies directly using the [core principles](../readme.md#core-principles-and-interpretation) and applicable topic rules.
  Act when they determine the choice; seek a human ruling only for a remaining decisive gap in intent, authority or facts, identifying the concrete competing content and missing choice.
- For a substantive mathematical conflict, identify the competing statements/evidence and affected materials, then obtain human approval for the scoped mathematical recheck before performing it.
  Preserve the competing evidence rather than silently selecting, combining or rewriting one side as a resolution.
  Reuse explicit approval already given for that same recheck scope without requesting it again.
  Approval for rechecking alone neither transfers authorship nor authorizes substantive editing of another author's material.

Reading enough to locate a difference does not establish a new mathematical verdict.
This conflict procedure adds no approval to routine maintenance, ordinary authorized research in each author's own materials or an already authorized review.
Same-human repairs in acquired material preserve necessary original mathematics and truthful acquisition provenance under the [in-place repair rule](records.md#in-place-maintenance-and-logical-repair); keep the actual input version separate from a receiving revision.
Distinct research repositories reuse material through intake; another author in this shared repository does not by itself create an intake operation.
That reuse covers permitted authored mathematics and bibliography, not either repository's private local literature documents or holding accounts.

## Identifier and repository identity

Local fixed material paths use `Author_Kind_F0001_v1.md`; rolling S/D omit `_vN`.
Imported C/T/R/L/J use receiving external identities such as `author3_repo2_C_F0001_v1.md`, with chosen local classification, line, serial and version and exact original per-unit source facts.
External T is restricted to a necessary joint contract, with no E; own personal import uses ordinary local identities.
J native files share their numbered group identity.
U uses its separate `SourceKey/Author[_repoN]_U001.md` source-key/unit placement contract without requiring an external-author number.
The human key identifies authorship, not a paper byline, ownership permission or an automatic right to alter an acquired original.

Each author/origin/kind/line has an independent numeric sequence: F0001 through F9999, F10000 and onward.
A Task-derived address inherits only the selected Task's line letter.
Keep the chosen research line except for an authorized local Task move under the [Task number reuse rule](tasks.md#task-number-reuse).
Issued C/T/R/L/U/J and continuing S identities remain unavailable for unrelated reuse, subject to that bounded exception for released locally authored Task numbers.
D is a working address, stable during its current use and reusable after retirement; a reused D inherits none of the earlier draft's content, scope, review or authority.
Choose families by the [core mathematical topic](records.md#mathematical-topic-families-and-necessary-versions), using necessary versions for variants within it and a new family for a distinct core question; pure logical repair does not issue either merely because an error was fixed.
Source-unit numbers have independent sequences for each citation key and human author, with necessary external origins distinguished, separate from research-line allocation.

repository/config.json stores this repository's actual key, separate project display name and abbreviation, necessary shared settings and the compact `material_next` map of next unissued material-family numbers.
For public participation, `public_support` points to the project's instructions and the optional `sponsor_next` holds the next unissued project sponsor number. [Public participation and allocation](public-support.md#number-and-acknowledge-sponsors)
Reconcile competing sponsor allocations and affected acknowledgements before delivery, including the first shared “Anonymous” entry.
Machine-local interpreters, OS versions, virtual-environment state and their mirrors do not belong in shared configuration; necessary nonsensitive choices use the [runtime home](organization.md#machine-local-runtime), with Git configuration and private resources at their existing responsible homes.
Determine project remote addresses from native Git configuration and the actual selected target under the current instruction and authority, without a project URL mirror in config.json.
It contains no global identity or local self-repository number.
repository/people.json registers local humans by unique readable names such as Alice, Bob and Alice2, with actual Git/GitHub mappings and no shared active-user setting.
Canonical external author numbers are reserved and cannot register or bind a local operator.

repository/repositories.json and repository/intake-people.json are the sole local homes for external repoN and authorN records.
Numbers begin at 1, increase without reuse and have no padding or underscores.
Maintain the selected repository's authors and author's source_repositories together under the existing short lock.
Names, addresses, foreign numbers and Git revisions alone do not prove identity or establish correspondence.
The agent prepares actual adopted source facts and explicit receiving correspondence, asking for a human ruling only for a real unresolved contradiction or collision.
See the [local external format](../material-format.md#local-external-identities-and-prepared-correspondence).

Acquired C/T/R/L/J retain the original source author name, path, line, family/version, selected anchor and fixed revision in provenance, while local filenames describe the prepared receiving content independently.
Repeated acquisition and later versions reuse the established receiving family.
Onward transfer translates selected original facts through explicit receiving correspondence; foreign repoN/authorN tokens never implicitly identify receiving records.
The immediate sender remains transport, separately from the original source.
Do not reacquire this repository's own returning originals or create a self entry to do so.
A distinct external contribution can use an existing local input through prepared exact correspondence without importing that input again.

U retains its exact original source path, author, fixed source revision and obtained scope in provenance, including a genuine old source version suffix.
Its current receiving content uses a rolling file and an independent source-key/author/origin namespace; different authors may each use U001 without sharing an upper bound.
Prepare precise declaration/reference edits, and validate affected final positions with unmoved siblings and all same-batch destinations.
Preserve an established original repoN/unit's receiving number through selected rolling updates; a newly occupied position fails without automatic renumbering.
Keep exact original/local paths, anchors, acquired scope, source/transport distinctions and availability at their existing provenance home.
An exact fixed source locator uses receiving repoN, revision, path and anchor under the [intake rules](intake.md).
Displayed names are informative facts, not automatic identity keys.

Readers accept canonical paths and actual anchors, with the selected Git view's own canonical registration tables.
A native J config.json is not a repository registration entrance.
Case-insensitive path collisions and conflicting selected original bindings fail without choosing the first match.
An explicit J refresh replaces only the same original repository and source J family/path, established from the occupied entrance and necessary native provenance.
Historical acquired J scopes remain recorded facts; selected current scope and actual current references have their own [intake checks](intake.md#homes-and-independent-reuse).

## Allocation and concurrency

Each actual human author allocates within the relevant kind/line sequence.
For C/T/R/L/J and continuing S, `repository/config.json` keeps one `material_next` entry per actual author/origin/kind/research-line namespace, with positive integer next unissued numbers only.
Local registered authors and receiving external authorN/repoN namespaces stay distinct; an original source serial or immediate sender does not replace the actual receiving namespace.
U uses the same compact map with its separate source-key/author namespace, including necessary external origin distinctions, under the [allocation format](../material-format.md#material-family-allocation-state).
D is outside this permanent counter because its retired working address can be reused.
Retiring a material, replacing it through another author or line, or leaving its namespace empty does not decrease the bound.
An issued fixed number remains unavailable for unrelated reuse except under the [release rule for locally authored Tasks](tasks.md#task-number-reuse).
No per-deletion entry, issue date, retirement log, reserved-file stub, hash or migration registry is required.

Before the first relevant allocation or retirement, initialize the affected entry from an agent-confirmed upper bound on previously issued family numbers.
Surviving filenames supply only a lower bound; if the actual used-number upper bound is unresolved, resolve that concrete initialization question rather than resetting the counter or reconstructing Git history automatically.
For ordinary allocation, re-read the stored bound and current occupation under the existing short mutation lock, issue a new family and advance the bound without decreasing it after deletion or failure.
Explicit reuse of a confirmed released Task number preserves the existing bound.
The destination remains exclusively created and an occupation conflict fails clearly; unused gaps are acceptable.
Direct agent authoring maintains this same current state instead of bypassing it.
Installing a new explicitly chosen receiving family or U position also advances its actual namespace bound; a fresh number below that initialized bound is not available even if no file occupies it.
An established imported family keeps its existing receiving correspondence across physical versions, and a next physical revision allocates no new family number.
Clean bootstrap starts with an empty map and inherits none of another repository's counters.

During [push preparation](#push-preparation) and retry, check the batch's new material identities against issuance on both sides in the affected allocation sequences.
Include unpublished issuances already fixed or committed, even if the incoming commits have already been integrated.
The counter bounds future issuance.
Use the known bounds, actual materials and relevant Git changes as needed to distinguish continued use of an existing family from independent issuance of the same number to different materials.
Check this distinction even when the bounds agree, retirement leaves the incoming address empty or Git merges cleanly.
Limit any history inspection to the changes needed to establish the affected issuances.

For each affected `material_next` entry, preserve the larger issued-number bound from both sides and advance it for any further issuance.
Keep addresses below that bound unavailable for fresh allocation even when empty, subject to the [confirmed Task-number release rule](tasks.md#task-number-reuse).
Check actual family occupancy across its possible paths, and check the current file, predecessor and relevant slots when preparing a physical version.

If incoming material serves the same purpose, reuse it after checking its mathematics, evidence and applicability to the intended use.
Give a distinct provisional topic or a candidate that needs a different namespace an available family number under the current bound.
For a same-family variant, use the next appropriate physical version when [separate retention is warranted](records.md#mathematical-topic-families-and-necessary-versions).
Apply the ordinary lock and exclusive creation rules where applicable, and use the address actually issued when a writer allocates it.
Repair affected paths, anchors and consumer references together with their necessary navigation.

When a collision affects already fixed or cited material, read its actual consumers before choosing a resolution, including consumers of an unstaged file or unpublished commit.
Preserve actual authorship and provenance, [fixed versions](records.md#identity-and-versions), exact source locators, decisions, bindings and evidence on both sides.
Keep reviews and adoptions tied to their actual versions and inputs.
Repair an affected reference within existing authority only after establishing its intended object, scope and evidence.
Use the [conflict rule](#collaboration-maintenance-and-conflicts) for address and counter maintenance and any necessary substantive recheck.
If the evidence or authority is insufficient to resolve a material conflict, preserve the competing work and report why the affected delivery remains pending.

Revisions and append/select operations protect the actual same-material read, predecessor/current-main check, modification and publication under the short lock.
Candidate appends preserve fresh history even when the selected decision is unchanged; stale selecting operations fail without silently retrying another predecessor.
Coordinate direct edits to the same material.
A duplicate L family at another home is an error, not a second allocation sequence.

Family-number issuance, coupled identity registration and intake/U allocation use the OS lock at `repository/.lock`, as do selected helpers for navigation or bibliography publication.
Ordinary bounded navigation, bibliography prose and explanatory edits coordinate their actual write scope and preserve unrelated and concurrent content without universally entering a helper's lock and publication protocol.
Wait at most 30 seconds by default; `--maintenance-wait SECONDS` configures the bounded wait and zero fails immediately.
Waiting is cancellable, uses monotonic time and emits one concise notice when contended.
Persistent lock-file existence is normal.
Re-read shared state after acquiring the lock; do not hold it across network retrieval, agent work, broad tests or long computation.

<a id="submission-checks"></a>
## Git delivery

An authorized repository writing task with an applicable project remote includes ordinary scoped Git commit and push of its deliverable by default, subject to explicit human limits and actual execution permissions.
Apply this default in single-author and collaborative repositories, including mathematical writing, manuscript and literature maintenance, material transfer, framework development, installation, upgrades and requested target copying.
The actual activity determines writing authority and content responsibilities, including the existing roles in framework development.
Read-only inspection, source browsing and discussion without an authorized retained write do not select delivery.

Select the actual project repository, remote and branch from the current instruction, existing arrangements and native Git facts under the [target-selection rule](#shared-repository-updates-and-integration).
The current branch's upstream normally supplies that target unless the human specifies another one.
Clarify only a decisive unresolved destination or publication-scope conflict.
An official source, intake source or reference-only remote supplies no project publication destination by itself.
A configured remote or successful connection alone supplies no writing assignment.
Without Git or an applicable project remote, complete the authorized local work within its actual scope.
Honor explicit read-only, local-only, commit-only, offline, postponed-synchronization and publication-scope limits.
Use the default to proactively complete necessary scoped commit and push for the current writing assignment without a separate first or recurring push grant, operation-by-operation request, mode adoption, permission sentence or authorization record.

Before research writing or delivery in a Git-managed research project, confirm its human-chosen registered name and actual operator binding.
The responsible main agent chooses a useful coherent batch and its delivery time from the actual assignment and work ready to share.
Share useful progress earlier when appropriate and assess remaining delivery at task or round closeout, completing the current deliverable within actual limits.
Include only authorized task changes, necessary integration and bounded repairs, preserving unrelated work, each contribution's authorship and necessary evidence.
When there is no in-scope change or pending deliverable, make no empty commit or ceremonial push.

<a id="push-preparation"></a>

When preparing an authorized batch for push, establish the selected project branch's state using fresh Git facts before finalizing the batch's new material numbers, versions or fixed references, including those prepared during round closeout.
Use the [project remote-update action](workflow.md#check-project-remote-updates) for an applicable fresh check, including authorized collection for assigned inboxes.
Reuse earlier applicable facts, including among agents coordinating the same batch in one working copy.
For an existing target tip, retrieve new commits and complete required integration under the [project integration rule](#shared-repository-updates-and-integration).
A target tip already contained in the local history needs no merge.
When a fresh query confirms the selected branch is absent, an authorized first push can proceed through the ordinary delivery checks.
For ordinary first installation, also apply the separate [empty-target rule](../agent-actions.md#first-install-empty-target) to the actual target repository.
A connection, permission or query error leaves the branch state unknown unless other current evidence establishes it.
If the branch state or necessary integration remains unresolved, preserve the prepared work, defer the affected finalization or push and continue independent authorized work.
Check affected issuances, allocations and references under the [allocation rule](#allocation-and-concurrency) before fixing or delivering the materials.
Apply this timing to actual push preparation under the explicit delivery limits above.

Research proceeds in parallel; Git delivery within one human's local worktree proceeds serially.
One responsible agent coordinates each intended batch, index and commit.
Preserve another agent's staged work; identify actual paths rather than a research-line glob.
Keep submitted files stable, inspect the exact index, and confirm the completed commit matches the intended deliverable.
Navigation in a commit must resolve within that same deliverable.
If relevant files or index change, repeat the affected delivery inspection.
Ordinary coordination does not establish a new lock, permanent role or research-wide pause.

Plain commit/push requests perform Git delivery.
Inspect intended scope, local actor, effective author/committer, actual outgoing commit identities, branch relationship and the intended tree.
Use native Git status, diffs, the index and commit information as useful aids rather than a compulsory command sequence or framework delivery gate.
Resolve concrete omissions, sensitive files or identity conflicts at their affected scope.
A draft or unfinished result may be committed with its truthful status.
Do not automatically run framework regressions, full material scans, recursive proof review or PDF-store hashing.
Reuse applicable construction/research verification; repeat it only for relevant changes, repaired failures or uncovered uses.

For public delivery that affects joint Task source addresses, include the affected outgoing commits under the [public joint Task rule](tasks.md#public-joint-task-addresses).
When a push is authorized by a direct instruction or an applicable activity rule, choose relevant checks for the actual target and account/channel under the [connection responsibilities](#git-and-github-connection-checks).
Apply the [host execution and access boundaries](workflow.md#workspace-boundaries) to any required permission request or execution failure.
Within an authorized remote-delivery sequence, a pending batch is its already committed, unpublished work for the selected repository, branch, destination and delivery scope.
Publish that batch before constructing the next delivery batch; a concrete blocker permits only the smallest committed repair and necessary references first.
Other unpushed commits do not create that sequence; a local-only commit needs neither push authority nor a network check merely because earlier commits remain unpublished.

Before pushing to an existing branch, confirm that the actual intended outgoing tip contains the current target tip.
For every authorized push, confirm that the affected material and its consumers agree in the committed tree.
Inspect the whole outgoing commit chain, including earlier commits the push would make reachable, and resolve concrete outgoing-scope conflicts before publication.
If the target advances during preparation or a push is rejected as non-fast-forward, retrieve and integrate under the [project integration rule](#shared-repository-updates-and-integration), then repeat the affected allocation, material and delivery checks.
For an already committed batch, preserve its history and make necessary corrections in the integration result or a bounded follow-up commit under the pending-batch rule above.
Preserve concurrent work and each contribution's authorship, and inspect the corrected committed tree and outgoing chain before retrying.
If the local tip changes, confirm the new committed tree and inspect the affected delivery again.
Push the authorized tip and verify the resulting remote tip.
Handle other rejections according to their actual cause and preserve the existing limits on retries and history rewriting.
Use the project's actual branch and contribution requirements, which may select its default branch.
When the platform requires a PR or blocks the selected branch, handle that constraint within the actual authority and report any remaining delivery limit.
Ordinary delivery uses the selected repository's existing destination and visibility.
Visibility changes, creating or redirecting remotes, PR creation, GitHub Releases, branch-protection changes, history rewriting and force-push require authority covering those separate operations.
A supplied login is not authentication, and an email or remote URL does not establish the logged-in person.

Let Git perform file merging, then inspect the actual affected result and resolve conflicts under the [maintenance rule](#collaboration-maintenance-and-conflicts).
Git's lack of a text conflict establishes neither mathematical agreement, source applicability nor permission to edit another human's body.
Inspect earlier versions only when the actual question needs them; no ordinary commit or merge requires every parent to contain a material, a BASE selector, preimage mapping or framework pass token.

<a id="shared-repository-updates-and-integration"></a>
### Project remote updates and local integration

A repository task in a Git working copy with a configured remote includes routine fetching and necessary local integration before substantive work, subject to explicit human limits, without a separate first-sync permission or repeated confirmation.
The responsible agent completes the needed retrieval, fast-forward or ordinary merge and any necessary authorized local merge commit under the [core autonomy principle](../readme.md#core-principles-and-interpretation), then verifies the applicable integration result.
Ordinary first installation first applies the [empty-target conditions](../agent-actions.md#first-install-empty-target), stopping and reporting known nonempty targets before this general integration path.
Apply the [common work-start timing and capability duties](workflow.md#shared-repository-work-starts) to single-human projects and all other covered activities, without requiring a joint Task or multiple authors.
Determine the actual repository, project remote, branch and work scope from the instruction and native Git facts, normally using the current working branch's upstream unless the human specifies another integration target.
Without an upstream, use sufficient instructions and Git facts to select the target; clarify only a decisive ambiguity, without skipping the update or hardcoding a remote or branch name.
Distinguish the project target from a reference-only upstream, external intake source and official framework download address; multiple configured remotes do not authorize integrating them all or changing remote, upstream or repository settings.
If only reference sources are configured and no applicable project target is established, explain that boundary or resolve the decisive target gap before dependent work.
An actual native Git fetch may establish fresh branch facts and obtain the needed objects together, without a fixed connection or account-probe sequence.
This authority includes a local merge commit needed for the authorized integration; it does not by itself authorize committing the task's other work or publishing remotely.
Authorized repository writing uses the [common delivery default](#submission-checks) for its actual deliverable.

Choose native Git retrieval and integration from the fresh commit relationship and actual target, without prescribing one command sequence, helper or whole-library check.
If the local history already contains the target tip, the required integration is complete.
When integration is needed, fast-forward if possible and use an ordinary merge preserving both histories when the branches have diverged.
Omit operations without applicable work rather than turn retrieval, integration, commit and push into a fixed command sequence.
This does not default to rebase, reset, forceful replacement or history rewriting.
Integration concerns branches and commits, rather than pulling only one Task's files; select the relevant changed content for inspection afterwards.
Protect uncommitted work, other sessions' staged contents and each contributor's authorship without requiring the entire worktree to be clean or defaulting to whole-tree add, stash, discard, overwrite or rebase.
Coordinate integration, index and commits serially in this working copy, choosing any necessary native saving or temporary arrangement for the actual state without another permanent role, lock or parallel-copy management system.
A necessary local merge commit contains the integration result without unrelated staged work or unfinished task changes.

Fetching can proceed while independent work continues.
Before a fast-forward or merge changes the working copy, compare incoming changes with known active write targets and current inputs in that working copy.
Under the existing [research coordination rule](workflow.md#research-coordination), protect pending edits and staged work and arrange for only conflicting writes or affected input uses to finish or pause before changing the working copy, including active reading and verification.
Work on unaffected targets and uses of fixed inputs outside the reach of the merge may continue within their existing scope.
If coordination cannot protect affected work, preserve it and defer the conflicting integration.
Apply this coordination whenever integration is needed at work start, during push preparation or on a retry.

Use an appropriately capable model and reasoning configuration for the necessary content judgments under the [delegation duty](workflow.md#integration-capability-and-delegation), preserving author and review authority.
After integration, recheck only affected materials and their necessary references, including the scope of fixed versions and the applicability of exact inputs and reviews, under the existing [conflict rule](#collaboration-maintenance-and-conflicts).
Keep prepared work tied to the inputs it actually used and check its applicability to the integrated material under the [prepared-input rule](workflow.md#prepared-work-and-input-applicability).
Reuse unaffected checks and inspect the full outgoing chain at [delivery](#submission-checks).
Resolve administrative conflicts within existing authority, preserve competing mathematical evidence, and reuse any applicable scoped recheck approval rather than requesting it again.
Read relevant incoming content and changed applicable rules under the work-start and [current-rule duties](workflow.md#proportionate-execution) before dependent use.
Ordinary same-repository integration creates no intake, exact-contract adoption, E activation or resumption, stop reset or fresh allowance.
Private settings, original literature, execution/, .venv/ and ignored outputs retain their local boundaries.
When project integration brings in the clearable-output rule, apply the [output adaptation](computations.md#adapting-outputs-in-an-existing-working-copy) to the receiving working copy's affected local dependencies.

Honor explicit offline instructions and postponed synchronization within their actual scope.
For strictly read-only or fixed-commit work, make only permitted remote queries, preserve the selected input and do not integrate into the inspected object merely to make it current.
An explicitly fixed installation, copying, intake or review source stays fixed when its source branch advances; project work-start updates do not select another source version.
Integrating project history may bring framework-file changes that require current-rule reading and adaptation; the separate daily official version query alone still authorizes no framework replacement.
Apply the [common connection-recovery responsibility](workflow.md#connection-recovery) to connection failures within the integration authority.
If a connection, permission or integration obstacle remains, report the concrete unconfirmed or unintegrated scope and its impact, defer dependent work and continue independently supported authorized work.
An explicit successful-synchronization requirement or effective execution stop takes precedence.
Do not manufacture success through repeated queries, force-push, history rewriting or overwriting local work, or create a failure queue or retry ledger.

### Explicit material checks

Use useful operation-local material, field, source and reference readers for the explicitly chosen question and actual working files or Git view.
These tools report their stated structural facts, without an aggregate submission verdict or automatic contribution/receiving-history reconstruction.
Address discovery validates the requested kind; creation validates its actual author/origin, kind and line sequence, and mutation validates the selected family and its versions/direct inputs.
Selected Strategy checks include actual ancestors, and an explicitly requested current-E check includes its selected Task decision.
Candidate enumeration does not validate unrelated namespaces or silently drop malformed candidates that could occupy the selected namespace.
Explicit full discovery or navigation regeneration retains its declared complete scope.
The agent judges actual receiving versus local revision, chosen originals, contributors and author permissions from the real materials and instruction under the [agent/tool responsibility](workflow.md#agent-and-tool-responsibilities).
Authored body changes retain the same-human and separately authored correction requirements, with the bounded shared locator-only maintenance exception above.
Keep fixed-version, source-preservation and actual-review duties at their responsible interfaces, reusing necessary existing evidence rather than replaying them as a commit audit.
An unstaged repair cannot cure a defect in another selected view.
Necessary intake identities and acquired-record facts use that same selected view as their materials, including explicit local-revision inputs and onward provenance under the [intake rule](intake.md#homes-and-independent-reuse).
Their recorded local paths are relative to the record's repository/view; current checkout aliases, links or availability supply no extra condition on fixed Git evidence.

Registration operations and agent-prepared external-table maintenance preserve affected rows, allocation constraints and necessary table-local counterparts, including both association entrances.
Before removing a registration or changing adopted source/author correspondence, the agent identifies necessary actual consumers and prepares their coherent repair from the provenance and current use.
Ordinary searches may locate candidates, but neither candidate discovery nor a table-check PASS establishes complete consumer coverage.
A registration change alone does not select unchanged material headers, source links, intake records or native configurations for checking.
Choose any needed reference check explicitly at its actual path/field scope, using the selected view's shared material-header, source-locator and JSON readers.
These selected checks report the owning path, field and inconsistent number without full material/proof or intake-object validation, historical J availability reconstruction, private-source inspection, background-origin traversal or automatic identity repair.

Apply the [common maintenance boundary](records.md#substantive-material-retention): valid J/E/intake maintenance, coherent moves and authorized reproducible-output cleanup add no generic changed-file reminder.
Concrete identity, reference, native-format, explicit-decision and review-binding errors remain observable; structural success supplies no mathematical review.
Choose ordinary public-reference and path checks for source notes and links, without treating them as an edition, availability or private-byte verdict.
An outgoing-link check does not discover unchanged incoming consumers or certify their coverage.
The agent identifies necessary incoming consumers through scoped searches and reading, then selects their actual files and target locators for checking in the chosen view.
Use the shared link and locator readers on that explicit scope, requiring exactly one occurrence for each selected Markdown anchor, including Strategy parents and navigation targets.
Registry outgoing checks may stay within changed blocks; an explicit incoming check uses the selected consumer's complete text and designated targets.
The agent chooses any needed [explicit source check](literature.md#selected-source-checks) in the actual requested view; selected source operations retain their own declaration and byte constraints.
The agent selects actual bibliography references in mixed text; a token search is neither an active-citation verdict nor a completeness certificate.
There is no aggregate research checker, automatic Git hook, publication certificate or verification registry.
Work-specific checking responsibilities belong to the [workflow](workflow.md).
