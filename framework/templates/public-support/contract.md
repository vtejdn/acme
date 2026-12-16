# Public research board site checklist

Choose a site with a permitted JSON API that supports every board operation needed by project-owner and sponsor agents, directly or through a CLI that uses the API.

1. **Public reading and stable post links**
   Verify that visitors can read topics and replies and follow stable per-post URLs.
   Check readable mathematics, Markdown, code and links.
2. **Permitted sponsor posting**
   Verify the JSON posting method the project will announce, including any guest URL, receipt, token or account required for API access.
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
   Link the site's published retention or capacity-based removal policy from the participation guide.

Before announcing the board, verify these items on the selected site with permitted fictional posts or applicable existing public behavior.
Describe any concrete limitation, such as a required account or link-only evidence, in the project guide.
The site manages hosting, permissions, storage, backups and removal.
Project-owner and sponsor agents perform all board reading, searching, posting, updating and moderation through the permitted JSON API or a CLI using it, with documented binary file transfer for attachments.
Exclude HTML scraping and browser automation from agent board operations.
Public human reading pages and static terms or API documentation may use ordinary web pages. [Public participation rule](../../rules/public-support.md#board-hierarchy-and-actions)
