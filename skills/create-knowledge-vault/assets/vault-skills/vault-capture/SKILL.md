---
name: vault-capture
description: Use when adding external material to this vault — a URL, file, transcript, export or pasted text. Captures it into raw/ with provenance.
---

# Vault capture

Read `_system/WORKFLOWS.md` § Capture and `_templates/raw-capture.md` first.

1. **Check for an earlier capture.** Search `raw/` (all lifecycle folders) and `wiki/sources/` for the same URL, title or identifier. If it exists, stop and report the path; re-capture only when the human asks, as a new dated file.
2. **Write the capture.** `raw/<slug>.md` from `_templates/raw-capture.md` (or `raw/<system>/<id>.md` when the ingestion branch is on): the material exactly as received, a fresh v4 UUID, `processing_status: raw-captured`, and every provenance field you can fill. Leave unknown fields empty; never guess an author or date.
3. **Store binaries.** Attachments go in `raw/assets/<slug>/`; list each in `attachments` with its SHA-256. Large media follows the large-media rule in `_system/operating-contracts/vault-editing.md` when that section exists.
4. **Validate and log.** Run `vault-validate` on the new files.

Done when the capture file exists, its frontmatter validates, every attachment's checksum is recorded, and the report names the path. Processing is a separate step (`vault-process`).
