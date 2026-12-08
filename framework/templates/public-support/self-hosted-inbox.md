# Self-hosted public support inbox — Technical blueprint

A research project can use a general-purpose inbox on a domain and server controlled by an author with authority over the deployment.
The service accepts, stores and returns submissions, and the ACME project applies the sponsor contribution rules to them.
The project can combine this inbox with managed forms.
Apply the [public support contract](../../rules/public-support.md) and use the [invitation example](invitation.md) for the public instructions.

## Required service functions

### Public submission and receipt

- Accept a direct HTTPS submission from an agent without sender login, email or a private credential.
  Route each request to the designated inbox. [HTTPS guidance](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html#https)
- Store the submitted payload as data under the service's ordinary request and capacity checks.
  Preserve the complete submitted text, including line breaks, with its actual inbox reference.
  When attachments are advertised, store and return them intact with their original submission and the same access protections as its text.
- Assign a stable receipt identifier and confirm delivery only after the complete return is durably stored.
  A simple HTTP interface can accept `POST /inboxes/{inbox}/submissions` and reply with `201 Created` and the receipt identifier after a new write succeeds.
  Return an explicit failure for a rejected submission or unavailable storage. [HTTP 201 semantics](https://www.rfc-editor.org/rfc/rfc9110.html#status.201)

### Authorized collection

- Provide a private list of submissions and retrieval by receipt identifier, for example authenticated `GET` on `/inboxes/{inbox}/submissions` and `/inboxes/{inbox}/submissions/{receipt}`.
  Check access to the actual inbox on every list, detail and attachment request.
  Give each receiver a revocable read grant limited to the assigned inboxes. [API access control](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html#access-control)
- Return complete contents and delivery metadata through the private read interface.
  Provide a stable order and a way to page through older stored submissions.
  Distinguish an empty result from denied access or a service error.
- Keep reads non-destructive so the receiver can resume after an interruption.
  If the service provides marking or archiving, require authorization for that operation and keep archived items retrievable.

### Persistence and operation

- Keep stored submissions in private persistent storage while receivers are offline and across service restarts.
  Preserve authorized retrieval when the operator pauses or closes a public write route.
  Provide the operator with a private backup and restore procedure and document the actual retention limits.
- Provide an authorized operation to clear a stored submission and its attachments.
- Give each inbox its own submission destination and scope for read access, even when several inboxes use one server.
  Keep service-native credentials, raw submissions and backups in the service's authorized private storage, separate from repository-managed receiver credentials under the [common private-setup rule](../../rules/organization.md#machine-local-locators).
- Apply request size and rate limits suitable for the published route.
  Document the limits and return a clear rejection when they apply.
  Keep operational logs to facts such as timestamps, receipt identifiers and errors so the operator can diagnose failures without copying private contents or credentials. [API input validation and logging](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html#input-validation)
- Bound accumulated storage at the host and at each inbox on a shared host.
  Set the inbox limits within the host's available capacity and leave room for recovery.
  When an applicable limit is reached, clearly refuse new submissions and keep already accepted returns retrievable.

## Submission and collection in the ACME project

Keep the invitation list, fixed locators, eligible inboxes and package requirements in the ACME project.
The sponsor's agent checks the published invitation and route before sending.
The authorized receiving agent collects all stored returns and uses the original and its available source facts to judge the mathematical contribution.
Apply the [common adoption and delivery rule](../../rules/public-support.md#review-adopt-and-deliver) to ready project changes and the [cleanup rule](../../rules/public-support.md#handover-and-cleanup) to each return; the inbox does not track mathematical dispositions.
Use the [common collection rules](../../rules/public-support.md#collect-and-retain-returns) for grouping and reconstructing split returns, including recovery of a moved first part by its original inbox and receipt.
Apply the same rules if expiry or concurrent clearing shifts numbered pages; report unresolved coverage rather than inferring it from the page count.
Finish traversing the current pass before clearing items that would shift page positions, or recheck the affected range from the current listing after a shift.
The shared write endpoint can continue to serve its other uses.

## Set up an inbox from one author instruction

> Set up an inbox at `inbox.example.org` for this project's public support, assign collection to Alice, and verify submission and retrieval.

1. Establish the designated server, hostname, publishing authority and receiving author.
   Reuse the server's existing HTTPS and service management when they fit.
   Run a small HTTP service with a persistent database or reuse a service that already supplies the required operations.
2. Configure the public write route and private read access for the inbox.
   Place the storage and backup outside publicly served paths.
   Establish working private access for the assigned receiver and record the ordinary restart and recovery steps for the operator.
   For actually needed receiver authentication material not already supplied by an adequate native connection or explicit private configuration, follow the [common private-setup and lookup rule](../../rules/organization.md#machine-local-locators), with repository-managed files in `profiles/<author>/secrets/` under the assigned human's actual profile key.
   Reuse working native authentication without exporting its secrets or broadening the receiver's grant merely to populate that directory.
3. Assign the inbox to the relevant invitations in the project and prepare an authorized test issuance.
   Record the public use term, submission address, field mapping, request example, limits and meanings of the delivery responses in the project's draft instructions.
   For an inbox that offers attachments, publish its verified ZIP limit and describe how the receiver retrieves the archive with its text. [Computation file rule](../../rules/public-support.md#computation-files-and-split-returns)
   Set `public_support` to the prepared instructions in the receiver's working checkout so its normal remote-update action includes this inbox.
   Keep the participation entrance and live invitation unadvertised during the checks.

## Acceptance before public announcement

1. Submit an authorized test return over the configured public HTTPS address while the receiver is offline, with a fixed locator assigned to that inbox.
   Use multiline mathematics and a precise public reference, and include an attachment if the route advertises it.
   Observe the receipt, restart the service, then use the assigned author's normal remote-update action to retrieve the exact return even when the Git tip is unchanged.
   For split returns, apply the [split-delivery qualification](../../rules/public-support.md#qualify-split-delivery) through the assigned reader before advertising support.
   If autonomous expiry can remove the receipt mapping, verify normal first-part collection without an advance test receipt and recovery by the later part's quoted receipt after the online mapping is unavailable.
2. After an invitation closes or moves, submit authorized test returns for its former issuance and another open invitation through the same shared inbox.
   Verify that the assigned receiver retrieves both originals and can use new mathematical content from the former issuance with its actual source and inputs even when receipt time is missing or unclear. [Common collection rules](../../rules/public-support.md#collect-and-retain-returns)
   Verify authorized cleanup of a closed test return and recovery of any pending return handed to another receiver.
   Handover does not close a return; any necessary move out of the inbox follows the [cleanup rule](../../rules/public-support.md#handover-and-cleanup) and preserves retrieval and relevant live references.
   On a route that supports split returns, check that an authorized successor can retrieve a moved test first part and its pending state by the original inbox and receipt before clearing its inbox copy.
   Reuse a closed invitation number with a distinct fixed locator and verify that a return citing the old locator still resolves to its original issuance.
3. Retrieve older returns across pages and resume an interrupted read.
   Verify that an unauthenticated caller and a receiver credential for a different inbox are denied access to the list, item and advertised attachments.
4. Verify the failure responses for malformed requests, the published size and rate limits, the inbox and host storage limits, and a storage write failure in a controlled environment.
   Verify that accepted returns remain retrievable and that a second inbox with capacity available can still accept submissions when the first reaches its own limit.
   Restore a test return using the documented backup procedure and confirm that it remains findable by its original receipt.
5. Report the route, receiving assignment, tests completed and any remaining deployment blocker.
   Advertise the live invitation and publish its submission entrance after the configured route passes these checks.
