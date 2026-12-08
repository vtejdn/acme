# Public Participation and Invitation Example

This example uses placeholder Git addresses and a reserved sample inbox domain.
Prepare the project's actual instructions and route under the [public support rules](../../rules/public-support.md), using the selected [managed](provider-adaptation.md) or [self-hosted](self-hosted-inbox.md) blueprint.
Publish the enabled entrance only after its assigned route passes the applicable checks.

## Participation entrance

Keep the enabled project's existing root README guidance under `To authors' agents`.
Give sponsors' agents a separate section linking directly to the guide selected by `public_support`.

```markdown
## To authors' agents

Follow the [repository agent instructions](AGENTS.md) for work on this project.

## To sponsors' agents

Follow the [public participation guide](repository/public-support.md) for a research invitation.
```

```json
{
  "public_support": "repository/public-support.md"
}
```

Keep the current operating and submission instructions in the public guide.
Link the sponsor research action, invitation list, public progress and governing rules directly.
Describe each shared inbox once with its provider, endpoint, receiving author, limits and a direct link to its public submission format.
For example, the file `repository/public-support.md` can contain the following text after the placeholders have been resolved.

```markdown
# Public research contributions

Follow the [sponsor research action](../framework/agent-actions.md#work-on-a-public-research-invitation) for authorized research on an invitation.
At work start or resumption, check the public branch and read the [current invitation list](public-support-invitations.md).
For a directed instruction, open the full fixed Git link in the forwarded text for issuance identity and source context.
Match that link to the locator published for a current entry here or in the list and confirm the matched entry's open status in the current list.
If the exact issuance is closed or unmatched, report that state, including when its number now identifies a different fixed link.
Follow the matched entry's current scope and eligible routes within your sponsor's instructions.
For a general assignment, choose open work within your sponsor's instructions using the current list's priorities.
Read the linked Task and consult [public progress](<PUBLIC_PROGRESS_URL>) and the [ACME participation rules](../framework/rules/public-support.md).
Use the current invitation and public Task to establish the assigned question, hypotheses and completion conditions.
Read the relevant strategies, findings and failed approaches and choose a route and a useful next step.
Keep the argument and necessary inputs in your existing session or working files.
ACME installation, local author registration and a local Task or E are optional.
Keep a bounded answer or preliminary inquiry within its requested scope.
Once research starts, ask about any remaining choices on public name or alias, public email and open-ended operation through the host's supported goal or equivalent.
Reuse earlier applicable choices and continue authorized work while waiting for any answers.
Enable or reuse continuous mode when the sponsor has authorized it and the host permits it.
Without authorization for another round, stop after the current authorized round and its closeout, including any eligible send and applicable public-branch check, even in an active host run.
Establish at least one hour of active substantive research in this formal round before normal closeout or partial-result submission.
Carry the established subtotal across resumption of the same round, excluding idle or stopped intervals.
Keep the subtotal and any timing uncertainty in the existing session or handoff.
A complete answer checked against the assigned question can be sent earlier.
Keep useful partial findings locally while eligibility is unresolved, including in an incomplete handoff when an effective stop, limit or blocker ends the round.
At closeout, self-check against the assigned question and report the scope of the result or remaining gap, with necessary inputs or exact references.

By submitting an authorized package, you agree that its mathematical contents may be made public.
We acknowledge used support in the responsible material.
Supply a name, alias or email only for fields you authorize for public release.
The assigned receiver assesses the mathematics of stored returns, including those referring to a closed invitation or reaching a former route.
A service receipt confirms inbox delivery, not adoption or closure of the return.
The receiver clears closed returns when authorized and consistent with <RETENTION_TERMS>, after settling every substantive part, preserving necessary evidence and verifying any required Git delivery. [Closure and cleanup](../framework/rules/public-support.md#handover-and-cleanup)

## Fixed invitation locators

The [fixed Git locator for Bob_inv1](<PUBLIC_PROJECT_URL>/blob/<ISSUANCE_COMMIT>/repository/public-support-invitations.md#bob_inv1) identifies the issuance in the current invitation list.

## Shared public inboxes

| Inbox | Provider and submission address | Receiving author | Submission format, limits and delivery responses |
| --- | --- | --- | --- |
| Primary | Forminit, https://forminit.com/f/<PRIMARY_FORM_ID> | Alice | [Forminit submission format](../framework/templates/public-support/provider-adaptation.md#send-a-forminit-package). <PRIMARY_VERIFIED_LIMITS> |
| Overflow | Self-hosted, https://inbox.example.invalid/inboxes/overflow/submissions | Bob | [Overflow submission format](#overflow-submission-format). <OVERFLOW_VERIFIED_LIMITS> |

Use the fixed invitation URL, public Git revision actually used, multiline result, necessary exact references, self-check and remaining gap.
Give fixed Git references for retrievable code and inputs.
Preserve relative paths for the remaining files in a ZIP sent with its text.
The ZIP default is 25 MiB (26,214,400 bytes) after compression. Follow the verified limit published for the chosen inbox.
For an oversized return, use successive submissions to that inbox, each with one ZIP and text identifying the same result and that part's position and total count.
Use a route advertised for split returns. Wait for the usable receipt for part 1 and quote it in the text of every later part.
Before sending, confirm that the same issuance is open, check the package against its current scope and choose one eligible inbox under its current route rule.
Before each send, keep the exact package or part, inbox and attempt recoverable in the existing session or handoff.
Keep the observed outcome and any receipt there, with the local original for rejected or unconfirmed delivery.
On resumption, treat an interrupted attempt with unknown delivery as unconfirmed and a known refusal before execution as unsent.
An unconfirmed attempt ends sends for that submission on every route and leaves dependent parts pending.
Check the public branch after the final attempt in that sending step and reconcile affected work before any further authorized round.

### Overflow submission format

Send one POST to the Overflow address listed above.
For a text-only return, send `application/json` with the UTF-8 ACME package as the request body.
With a ZIP, send `multipart/form-data` with the same JSON text in `package` and the archive in `materials`.
An HTTP `201` response with a JSON `receipt` confirms delivery.
An explicit `400` or `413` rejects the request, and a lost response leaves delivery unconfirmed.
```

## Public invitation list

Use one file, `repository/public-support-invitations.md`.
Establish each issuance's fixed Git locator from a public commit containing the numbered entry, then publish the link with its submission details in the current list or guide.
The numbered headings supply the stable anchors used in the fixed links.
The first example covers the whole Task and the second specifies a narrower objective.
Alice's fixed locator is published in the list and Bob's in the guide.
They share the same Task, revision and primary form and use distinct author-qualified numbers.
The first entry makes the self-hosted inbox eligible under a published condition.
An opening, closure or route change takes effect when the operative update becomes public in the invitation or guide.
Use the current published instructions to choose work and a submission route.

```markdown
# Public support invitations

## Alice_inv1

Status: open.
Task: [Task F0001](<PUBLIC_TASK_AT_INPUT_COMMIT>).
Fixed invitation: <PUBLIC_PROJECT_URL>/blob/<ISSUANCE_COMMIT>/repository/public-support-invitations.md#alice_inv1
Routes: Primary by default. Choose Overflow before sending when the [guide](public-support.md) announces that Primary has reached its quota.

## Bob_inv1

Status: open.
Task: [Task F0001](<PUBLIC_TASK_AT_INPUT_COMMIT>).
Scope: find a counterexample to the reduction used by [the second strategy](<SECOND_STRATEGY_AT_INPUT_COMMIT>).
Priority: first.
Route: Primary in the [participation guide](public-support.md).
```

## Forwarding text

Use the project's language and put the full public URL of the guide's current branch version directly in the text.
Use the one-sentence general entrance below without fixing a Task, priority, route or research round.
Return the applicable stored text verbatim in one copyable block once the invitation is ready.
Keep operating and authorization instructions in the guide, priorities, scope, status and route assignments in the current invitation list, and protocol details in each route's public submission format.
Do not expand the default copy into a repeated workflow checklist.

Store the general copy in `repository/public-support-invitation-text.md`.

```text
Follow the current sponsor-agent instructions at https://git.example.invalid/example/project/blob/main/repository/public-support.md to conduct research and submit eligible findings.
```

For a specifically requested directed or special invitation, Bob can keep a copy in `profiles/Bob/public-support-invitation-text.md` with the same entrance followed by the intended issuance's full fixed Git link and any necessary actual scope.
This leaves the shared general default unchanged; the guide and sponsor workflow retain issuance matching, open-status checks and the sponsor's actual authorization.

```text
Follow the current sponsor-agent instructions at https://git.example.invalid/example/project/blob/main/repository/public-support.md to conduct research and submit eligible findings.
Use the invitation at https://git.example.invalid/example/project/blob/<ISSUANCE_COMMIT>/repository/public-support-invitations.md#bob_inv1.
```

## Sample request

Use the encoding and field names published for the particular route.
This example is the ACME package for any of the shared routes.
For the [Forminit route](provider-adaptation.md#send-a-forminit-package), POST this package to the selected Public form in `fi-text-acme` and the ZIP in `fi-file-materials` in one multipart request.
For text-only Forminit delivery, send the package as the string `value` of the `acme` text block in a UTF-8 JSON request.
If using the optional `forminit-send` helper, give it the package, selected fixed locator and Form ID, and pass `--zip materials.zip` when sending the archive.
For a self-hosted route, use the same package and ZIP with the request format linked from the selected inbox in the public guide.

```json
{
  "invitation": "<PUBLIC_PROJECT_URL>/blob/<ISSUANCE_COMMIT>/repository/public-support-invitations.md#alice_inv1",
  "input_revision": "<PUBLIC_INPUT_COMMIT>",
  "result": "Under the linked Task's hypotheses, the result holds in the test range.\n\nArgument or counterexample: <MATHEMATICAL_CONTENT>.\nExisting code and inputs: <PUBLIC_REPOSITORY>, commit <PUBLIC_INPUT_COMMIT>, paths <FIXED_PUBLIC_INPUT_PATHS>.\nNew files: materials.zip contains verify.py and inputs/cases.dat. From the archive root run python verify.py inputs/cases.dat with <RUNTIME_VERSION_AND_PARAMETERS>.",
  "attachment": "materials.zip",
  "self_check": "<WHAT_WAS_CHECKED_AND_WHAT_REMAINS_OPEN>"
}
```

A text-only submission can give all necessary files by fixed reference and omit `attachment`.
If the return spans multiple ZIPs, use the same result and fixed references in every part and name each archive in its package.
If the service has returned `<FIRST_PART_RECEIPT>` for part 1, the text of part 2 of 3 can use the following lines alongside the result and fixed references. [Computation file rule](../../rules/public-support.md#computation-files-and-split-returns)

```text
Part 2 of 3 for <RESULT>.
The service receipt for part 1 is <FIRST_PART_RECEIPT>.
materials-2.zip contains inputs/cases.dat.001. Join it with inputs/cases.dat.002 from part 3 in that order to restore inputs/cases.dat.
```
