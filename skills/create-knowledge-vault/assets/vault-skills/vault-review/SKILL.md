---
name: vault-review
description: Use when auditing this vault's health periodically or on request. Report-first: finds drift, stale and orphan notes, and proposes fixes.
---

# Vault review

A review produces a report first and changes only what the human approves. Read `_system/SCHEMA.md`, `_system/INDEX.md` and `_system/operating-contracts/destructive-operations.md`.

1. **Mechanical health.** Run `python _system/scripts/validate.py` on the whole vault (or the manual checklist on a sample) and record the counts per check.
2. **Drift.** Compare `wiki/` folders, used `type`, `kind` and `status` values with the SCHEMA tables; list anything used but undeclared, and declared types still unused after a long time.
3. **Inbox and lifecycle.** List `note`-type drafts to reclassify, captures stuck in `raw/` or `raw/processed/`, and status/folder disagreements (closed tasks outside `completed/` when that branch is on).
4. **Graph.** List notes nothing links to (orphans), and `question` notes another note now answers.
5. **Staleness.** List notes with `updated` older than the review horizon the human sets (default: six months) whose subject is likely to change.
6. **Candidate types.** Where about ten notes share a shape their type does not describe, propose a `kind` or a type (rule in SCHEMA.md).
7. **Report.** Write `logs/YYYY-MM-DD-vault-review.md` from `_templates/log.md`: findings by section, each with the files and a proposed fix, marked "safe" (proceeds without asking) or "needs confirmation" per `destructive-operations.md`.

Done when the report exists and covers all six sections, each with counts. Apply the safe fixes only if the human asked for them; ask for the rest.
