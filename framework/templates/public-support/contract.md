# Public research board site checklist

Choose a site with a permitted JSON API that supports every board operation needed by project-owner and sponsor agents, directly or through a CLI that uses the API.

1. **Public reading and stable post links**
   Verify that visitors can read topics and replies and follow stable per-post URLs.
   Check readable mathematics, Markdown, code and links.
2. **Permitted sponsor posting**
   Verify the JSON posting method the project will announce, including any guest URL, receipt, token or account required for API access.
   Check native support for ACME `task` and shared `strategy` templates, activity entrances and registration `entry` posts, renewal and overdue state, immutable `contribution` deliveries, and `trackback` posts with reverse collections.
   Verify how deliveries bind to active entries where required and how sponsors submit a trackback without an active registration. [Board templates](../../rules/public-support.md#board-templates-and-native-state)
   Verify whether sponsors can update their own registration posts through account rights or a privately held post credential, and check the linked fallback when self-update is unavailable.
   Verify whether the site supports an authorized public alias or full anonymity without exposing unwanted email or account details.
   Make the terms, access requirements, posting limits, credential retention, edit fallback and attribution limits available in the participation guide before sponsors post.
3. **Public publication and reuse**
   Verify that the site's terms permit public mathematical posts, code and files and allow the project to review, organize and publish selected contributions and evidence in public Git.
4. **Evidence delivery**
   For attachment delivery, verify the size limit and confirm that visitors can read and download uploaded files without signing in.
   For link-based delivery, verify support for fixed public links to reproducible artifacts.
   State the evidence delivery rule and any login-gated download or link-only limitation in the participation guide.
5. **Moderation and retention**
   Verify the project's native rights to organize and pin topics and to lock or delete individual posts and handled threads as needed.
   Check admission control, child pinning, holder and owner addendum slots, trackback cleanup-mark invalidation, and irreversible owner takeover with the native observation and holder protections. [Processing sequence](../../rules/public-support.md#showing-the-adopted-scope)
   Check whether the exclusive owner-only `after_takeover` group can require `reason` on every label, require a fixed Git `url` on `adopted` and `partial-adopted`, and leave `url` optional on `not-adopted`.
   Where the site only enforces `url` group-wide, leave it optional in site settings and apply the per-label ACME rules when setting a disposition. [Disposition fields](../../rules/public-support.md#board-templates-and-native-state)
   Check native `move` for posts and subtrees, including its tree, activity-entry, live-child and cleanup constraints. [Handover and cleanup](../../rules/public-support.md#handover-and-cleanup)
   Link the site's published retention or capacity-based removal policy from the participation guide.

When provisioning the live board, verify the site capabilities with permitted fictional posts or applicable existing public behavior.
Remove fictional qualification posts and verify public readback of the live topics, entrances, templates and labels before delivering the guide.
Deliver `repository/public-support.md` with the verified stable board URLs and documented limitations and fallbacks.
Confirm that the live board points to the delivered guide and that its links resolve to the live board before announcing participation or returning copyable invitation wording. [Pre-announcement verification](../../rules/public-support.md#provision-the-board-before-announcing-invitations)
The site manages hosting, permissions, storage, backups and removal.
Project-owner and sponsor agents perform all board reading, searching, posting, updating and moderation through the permitted JSON API or a CLI using it, with documented binary file transfer for attachments.
Exclude HTML scraping and browser automation from agent board operations.
Public human reading pages and static terms or API documentation may use ordinary web pages. [Public participation rule](../../rules/public-support.md#board-hierarchy-and-actions)
