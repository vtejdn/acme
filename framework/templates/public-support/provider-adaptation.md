# Adapt a Managed Form Provider for Public Contributions

Use the [public support contract](../../rules/public-support.md) and the [invitation example](invitation.md) to prepare the route and participation instructions.

## Commission a shared managed inbox

Identify the authorized provider account, selected form and receiving author.
Use one form for that inbox across its invitations and record the provider, form ID, public endpoint, receiving assignment, limits and delivery responses in the project guide.
Use the profile below to reuse or prepare the form under its available authority and verify that it accepts headless submissions.
Select or reuse the inbox's configured authorized reader for this form and make the draft guide available through `public_support` in the receiver's working checkout.
When the assigned receiver actually needs credentials not already supplied by an adequate configured reader or native connection, apply the [common private-setup and lookup rule](../../rules/organization.md#machine-local-locators), using that human's actual profile key for `profiles/<author>/secrets/`.
Do not export or duplicate host-managed OAuth credentials or change the configured reader or its grant merely to populate that directory.
Use an unadvertised test issuance and its fixed locator for the submission and retrieval round trip.
Verify retrieval of the complete original on an unchanged Git tip, scoped access, older returns and the applicable delivery responses.
For a route that offers ZIP delivery, verify its maximum compressed archive size and retrieve the original archive with the text through the assigned reader.
Use the assigned reader to collect all stored returns, including those referring to a closed invitation or reaching a former route.
Use the originals and available source facts to judge the mathematical contribution. [Common collection rule](../../rules/public-support.md#collect-and-retain-returns)
Check cleanup authority and which operation frees storage or quota.
Publish the verified route and keep shared forms in use while other open invitations still need them.

Retrieve from each assigned inbox through the receiver's authorized connection during the [project remote-update action](../../rules/workflow.md#check-project-remote-updates).
Use the [common adoption and delivery rule](../../rules/public-support.md#review-adopt-and-deliver) for the collection pass's ready Git changes, not a batch per inbox or submission.
Use the configured reader's actual paging controls and apply the [collection rule](../../rules/public-support.md#collect-and-retain-returns) on shifting pages, coverage limitations and split-part grouping.
For a moved pending first part, retain and verify recovery by its original inbox and receipt through the existing authorized handoff or recovery location before clearing the inbox copy. [Cleanup rule](../../rules/public-support.md#handover-and-cleanup)
For a full-content notification mailbox, establish the form from the configured delivery channel and keep its native item ID or mail Message-ID and the exact submitted text.
A notification containing only a link requires a verified private way to fetch the complete return.
Compare actual form, native references and original content when both email and the provider archive expose the same delivery.

## Forminit profile

> Set up the selected Forminit form for the shared sponsor inbox, assign collection to the authorized receiving author, and verify submission and retrieval.

[Prepare a Public Forminit form](#prepare-the-forminit-form) for the shared inbox and keep the numbered invitation list as the current source for its applicable issuances.
Verify that the configured authorized reader can retrieve the complete original.
Read-only Forminit MCP is the default option, including on Free where the effective grant and complete retrieval can be verified.
Reuse an already authorized, plan-supported submissions API or full-content mailbox when it can retrieve the complete original and any offered archive.
Keep that configured reader for enablement, authorized test verification and routine collection without requiring another connection or broader collection access.
Exercise two invitation locators and a malformed item in one page, then retrieve an older page.
Close one invitation while serving another on the same form and verify that the assigned receiver can handle stored originals from both.
Before offering ZIP delivery, verify one archive at the advertised limit with a source file and an input in a subdirectory.
Retrieve the corresponding text and byte-identical archive from the same authorized submission and confirm its member paths.
Apply the [split-delivery qualification](../../rules/public-support.md#qualify-split-delivery) before offering split delivery on the configured form.
Check that the sender's `submission.hashId` resolves to the exact first submission through the assigned reader, and apply the after-expiry recovery check if the actual route can lose that mapping.

### Prepare the Forminit form

Reuse a private Forminit MCP connection with effective access to the account or workspace the author assigned for form inspection or authorized setup.
Form-management authority does not require a change to the selected collection reader or its grant.
Use `forminit_list_forms` to locate the form and `forminit_get_form` to inspect its settings.
If setup is authorized, reuse a suitable form already assigned to the shared inbox or an unused form the author has made available for it.
Check the account's current allowance before creating a form, and check the form list before retrying a creation whose outcome is uncertain.
Forminit lists one form on Free. [Forminit plans](https://forminit.com/pricing/)
Use `forminit_create_form` if a new form is needed and `forminit_update_form` if the selected form needs an authorized change to its access mode or enabled state.
Read back the Form ID and settings after a change. [Forminit MCP tools](https://forminit.com/docs/mcp/#what-the-ai-can-do)
For authorized public admission, confirm that the form is enabled in Public mode and verify its submission endpoint before the delivery trial.
For ZIP delivery, configure an optional `file` block named `materials` that accepts ZIP archives and verify the actual upload and retrieval limit. [Forminit file uploads](https://forminit.com/docs/file-upload/)

In Codex, request `mcp:use` and `forms:read` in the private MCP entry's `scopes` and allow the two form read tools in `enabled_tools`.
For an authorized setup that needs changes, also request `forms:write` and allow the form write tools needed for that setup.
Reuse a sufficient existing grant for the actual setup without changing an unaffected collection reader.
When the requested scopes change, follow Forminit's reconnection procedure so the human account holder can approve the needed access in the browser. [Forminit OAuth metadata](https://api.forminit.com/.well-known/oauth-protected-resource/mcp) · [Manage Forminit access](https://forminit.com/docs/mcp/#manage-and-revoke-access)
Use `codex mcp login <server-name>` when a Codex login is needed, then reload the configuration as needed and check the available tools. [Codex MCP](https://developers.openai.com/codex/mcp)
Hand routine collection back to the inbox's configured authorized reader, reusing its already authorized, plan-supported submissions API or full-content mailbox when selected.
Use the [Codex-specific read-only setup](../../agent-actions.md#set-up-read-only-forminit-retrieval-in-codex) only when a Codex MCP connection is the selected reader.
If setup temporarily broadened that same collection grant, restore and verify its read-only scope before routine collection.
Leave an unaffected reader and its grant unchanged.

### Send a Forminit package

Prepare the [ACME package](invitation.md#sample-request) as UTF-8 JSON.
Use the fixed `invitation`, the full `result`, the `self_check` and the public `input_revision` actually used.
The fixed invitation reference can also identify the input revision when it identifies both.
Include exact fixed Git references for retrievable code and inputs, any useful earlier-return reference and only authorized optional acknowledgement fields.

Use a permitted HTTP client to POST once to `https://forminit.com/f/{formId}` with the selected Public form's ID.
Send without a sender block or API key. [Forminit submission API](https://forminit.com/docs/submit-form-api/)
The curl examples disable startup configuration, retries and redirect following to preserve that one attempt.
Disable automatic retries and redirect following in any other permitted client before sending.

For text-only delivery, prepare a UTF-8 `application/json` request body with one `text` block named `acme`.
Set the block's `value` to the complete serialized JSON package as a string.

```json
{
  "blocks": [
    {"type": "text", "name": "acme", "value": "<SERIALIZED_PACKAGE_JSON>"}
  ]
}
```

For example, save that body as `request.json` and use the curl executable (`curl.exe` in Windows PowerShell).

```text
curl --disable --retry 0 --no-location --include --header "Content-Type: application/json" --data-binary "@request.json" "https://forminit.com/f/FORM_ID"
```

For ZIP delivery, preserve relative paths in one archive and give its filename in the accompanying text and the package's `attachment` field.
Check the compressed ZIP against the selected inbox's published limit before sending.
Send one `multipart/form-data` request with the UTF-8 package text in `fi-text-acme` and the ZIP in `fi-file-materials`. [Forminit form blocks](https://forminit.com/docs/form-blocks/) · [File uploads](https://forminit.com/docs/file-upload/)

```text
curl --disable --retry 0 --no-location --include --form "fi-text-acme=<package.json;type=text/plain" --form "fi-file-materials=@materials.zip;type=application/zip" "https://forminit.com/f/FORM_ID"
```

The optional `forminit-send` helper makes the same requests.
Pass the selected Form ID and the same fixed locator as the package's `invitation` field.
Use `--zip` when sending an archive.
The helper records the ZIP filename in `attachment` and checks any existing declaration against that filename.

```text
python -X utf8 scripts/research.py forminit-send --form-id FORM_ID --invitation "FIXED_INVITATION" --file package.json
python -X utf8 scripts/research.py forminit-send --form-id FORM_ID --invitation "FIXED_INVITATION" --file package.json --zip materials.zip
```

The command checks the compressed ZIP against 25 MiB (26,214,400 bytes) by default.
When using the helper, supply `--max-zip-bytes` for a lower published limit.
Assess confirmed, rejected or unconfirmed delivery from the actual HTTP response, not the client's process exit status alone.
HTTP 200 with `success: true` and a `submission.hashId` receipt confirms delivery to that form.
An interactive challenge, unresolved redirect or lost or ambiguous response leaves delivery unconfirmed unless the response establishes rejection.
Keep the exact original and make no further attempt to send that submission through this or another route when delivery is unconfirmed.
Use a form advertised for split returns, wait for the usable receipt for part 1, and cite that receipt in the text accompanying every later ZIP.
Send one prepared package and ZIP per part. [Computation file rule](../../rules/public-support.md#computation-files-and-split-returns)
Before each send, keep the exact package or part, selected form and attempt recoverable in the existing session or handoff.
Report the observed outcome and keep it there with any receipt and the local original for rejected or unconfirmed delivery.
When using the helper, exit status `2` indicates a refusal before any request was attempted.
If the helper's normal output fails after an attempt, check the standard-error diagnostic for the JSON delivery result and receipt.
An attempt with no usable emitted result from the helper exits with `3` and follows the unconfirmed rule across all routes. [Sender results](../../../scripts/readme.md#forminit-public-contributions)
Apply the [delivery rule](../../rules/public-support.md#submit-and-confirm-delivery) to interruption with unknown delivery or a proven refusal before execution.

### Collect Forminit returns

During the [project remote-update action](../../rules/workflow.md#check-project-remote-updates), read stored submissions from the assigned form through the configured authorized reader.
On the default read-only Forminit MCP path, list returns with `forminit_list_submissions` and use `forminit_get_submission` when the list omits the full fields.
Follow the reader's page controls to reach older returns; a decoder's `next_page` or an unchanged page count does not establish traversal coverage after a shift.
Use the [common collection and coverage rule](../../rules/public-support.md#collect-and-retain-returns), and finish traversal before clearing items that would shift pages or recheck using the current listing after the shift. [Cleanup rule](../../rules/public-support.md#handover-and-cleanup)
Keep the form ID and provider item reference together.
For split returns, resolve the quoted `submission.hashId` in its original inbox and form or use a verified authorized recovery source tied to that inbox and receipt.
Where expiry can remove the lookup, confirm what the normal configured reader can obtain without a supplied test receipt, and preserve the exact association before expiry unless an equivalent authorized lookup remains usable.
A native item ID alone does not prove the mapping to `submission.hashId`; do not assume the list, mail or decoder supplies it. [Split-delivery qualification](../../rules/public-support.md#qualify-split-delivery)
Compare the declared result and other required grouping facts before treating the parts as one return. [Collection rule](../../rules/public-support.md#collect-and-retain-returns)
The receiver can handle the original directly or supply its actual item ID and stored `acme` block to the [optional decoder](../../../scripts/readme.md#forminit-public-contributions).
The decoder also accepts a selected submission or page from an authorized REST read. [MCP tools](https://forminit.com/docs/mcp/#what-the-ai-can-do) · [REST submission retrieval](https://forminit.com/docs/list-submissions-api/)
When service time is useful as source evidence, retain the native MCP `submitted_at` with the original or copy it to `received_at` in the decoder input.
An authorized REST read can supply its native service timestamp or an explicit `received_at`.
For mail, keep the Message-ID and notification date with the original text and any separately established service time.
Supply the mail date as `notification_date` or as `date` alongside `message_id`.
When normalizing a record that includes mail evidence, put separately established service time in `received_at`, including a native `date` established as service time.
Use the supplied locator and actual source facts to understand the return's context and assess its original mathematics. [Collection rule](../../rules/public-support.md#collect-and-retain-returns)

```text
python -X utf8 scripts/research.py forminit-decode --form-id FORM_ID --file selected-return.json
```

A provider receipt establishes delivery to its form. [Forminit text fields](https://forminit.com/docs/form-blocks/#text)
Each decoded return preserves its original text and supplied locator when present.
Before returning a parsed package, the decoder checks the item in a one-item page envelope with the CLI's indented JSON serializer and strict numeric serialization.
A finite original JSON number such as `1e400` that overflows Python float is an item-local representation problem, not invalid original JSON.
A recursion failure during that check is isolated as a serialization-nesting limitation, without declaring the original JSON invalid.
On a valid page, the existing `errors` entry gives its page, one-based position and available reference while other readable returns and `next_page` remain available with exit status `0`.
An unsupported selected item is refused with exit status `2` and its available reference.
Keep the exact affected original recoverable in its authorized source or private handling location.
The decoder does not replace an unsupported number with `null`, a string or an invented finite value, or add a numeric encoding.
The UTF-8 CLI emits standards-compliant JSON, preserving isolated surrogates as escapes while keeping other readable items and pagination available.
Retrieve a declared ZIP from the same submission through the configured authorized reader's supported attachment or full-content retrieval operation.
An authorized, plan-supported REST listing can supply the text and submission reference for this lookup. [Forminit submission fields](https://forminit.com/docs/list-submissions-api/#submission-object)
When the authorized record supplies file metadata, pass its `materials` name, available size and download reference in `blocks.materials` beside the original `blocks.acme` string.
The decoder associates that reference with the actual form and submission.
To check an archive already retrieved through that authorized path, pass the selected record with `--zip` and keep the original file in authorized private storage.

```text
python -X utf8 scripts/research.py forminit-decode --form-id FORM_ID --file selected-return.json --zip materials.zip
```

Use the missing-attachment error to identify the submission to revisit and keep any necessary incomplete parts pending.
Use the [recovery and adoption rules](../../rules/public-support.md#recover-retrieval-and-format-problems) when an extraction fails or the source evidence is incomplete.

## Adapt another managed provider

> Set up the selected managed provider for this invitation and verify submission and retrieval under the common contract.

### Prepare the form and receiving access

1. Establish the project, assigned receiving author, authorized provider configuration and exact invitation issuance or issuances.
   Read the provider's current submission, retrieval and limits documentation and inspect the actual form and account settings.
   Use a public write endpoint that accepts headless submissions without a sender login, email or intake credential.
2. Map the fixed invitation locator, public revision actually used, mathematical return, self-check and remaining gap to the provider's fields.
   Map exact references, the ZIP archive when offered, and any permitted optional earlier-return reference and public acknowledgement fields.
   Preserve multiline Markdown and LaTeX in retrieval.
   Make the common publication term, retention and acknowledgement terms visible before submission.
3. Use the fixed locator when preparing each sponsor submission and check the current published route before sending.
   During authorized collection, preserve available locators and actual sources and assess the originals under the common collection rule.
4. Configure private collection through the receiver's authorized MCP, read API or dedicated mailbox.
   Confirm working access scoped to the assigned inboxes before sending any test return.
   Choose a connection that can retrieve the full original contents, necessary files and older pending returns.
   A mailbox must receive the required original fields and files.
   Reuse existing HTTP, mail or MCP capabilities and add a small on-demand script only if the selected configuration needs one.
5. Prepare the exact request encoding, documented delivery responses and applicable request and storage limits in the participation instructions.
   Point `public_support` in the receiver's working checkout to these instructions and keep the live invitation and submission entrance unadvertised during the checks.
   Identify authorized marking and cleanup operations, whether clearing releases capacity, retention limits, and how to keep pending work and its references recoverable through closure or handover.

Choose the configuration after checking current plan limits, grant scope and spam controls.
Verify headless submission over the selected route and retrieve complete returns through the receiver's actual private connection.

### Verify before public announcement

1. Send an authorized test return with multiline mathematics and its precise public references without sender credentials.
   Include a necessary file when advertised and verify it is returned intact.
2. With the Git tip unchanged, collect the full return using the assigned receiver's normal remote-update action.
   Check older pages and confirm that a public submitter or a receiver for another inbox cannot read this return.
   If ZIP delivery is offered, verify the advertised size and byte-identical retrieval with its original submission.
   For split returns, apply the [split-delivery qualification](../../rules/public-support.md#qualify-split-delivery) through this receiver's normal collection path.
   If autonomous expiry can remove the first-part mapping, verify collection without an advance test receipt and later recovery after the mapping is unavailable.
3. Exercise definite rejection, unavailable collection and a lost response, recording the actual delivery or retrieval outcome for each.
   Verify that stored returns referring to a closed invitation or reaching a former route remain available for substantive handling and that other invitations can continue.
4. Report the checked route, receiving assignment, observed delivery and retrieval behavior and any remaining setup limitation.
   Advertise the live invitation and publish its participation entrance after the configured route passes these checks.
