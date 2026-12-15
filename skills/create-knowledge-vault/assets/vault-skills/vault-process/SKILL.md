---
name: vault-process
description: Use when raw captures in this vault need source notes. Bookkeeping only — duplicates, source note, provenance, lifecycle move.
---

# Vault process

Processing is bookkeeping, not synthesis. Read `_system/WORKFLOWS.md` § Process, `_system/operating-contracts/vault-editing.md` and `_templates/source.md` first.

For each capture in `raw/` with `processing_status: raw-captured` (or the ones the human named):

1. **Duplicate check.** Search `wiki/sources/` for a source note on the same material. If one exists, link the capture to it instead of writing a second.
2. **Source note.** Write `wiki/sources/<slug>.md` from `_templates/source.md`: summary, key claims as the source states them, the evidence boundary (what it does not show), and candidate notes as proposals. Set `source.raw_file` to the capture path and `relations.derived_from` to the capture.
3. **Lifecycle.** Set the capture's `processing_status: processed` and move it to `raw/processed/`, updating `source.raw_file` to the new path. Moving raw files is not destructive.
4. **Validate and log.** Run `vault-validate` on every touched file.

Done when every capture in scope has exactly one source note, sits in `raw/processed/` with `processing_status: processed`, and validation passes. Writing or expanding wiki nodes is `vault-promote`.
