---
id: "__UUID__"
title: "Index — __VAULT_NAME__"
type: reference
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "Layout of the vault and the list of wiki folders. The folder list mirrors the type table in SCHEMA.md."
tags: [governance]
domain: "__DOMAIN__"
---

# Index — __VAULT_NAME__

## Layout

| path | holds |
|---|---|
| `AGENTS.md` | Entry point for every agent; `CLAUDE.md` and the Cursor rule point to it |
| `_system/` | Governance: identity, index, schema, workflows, operating contracts, scripts |
| `_templates/` | Note templates; one per type with its own body skeleton, `default.md` for the rest |
| `raw/` | Unprocessed captures (inbox) |
| `raw/processed/` | Captures that have a source note |
| `raw/promoted/` | Captures whose knowledge has been promoted into `wiki/` |
| `raw/assets/` | Binary attachments referenced by captures |
| `wiki/` | Curated knowledge, one folder per note type |
| `logs/` | One log per agent run that changed the vault, `YYYY-MM-DD-<slug>.md` |
| `.agents/skills/` | Vault procedures as skills; `.claude/skills/` points here |
__EXTRA_LAYOUT_ROWS__

## Wiki taxonomy

The authoritative list of types and folders is the **Note types** table in `_system/SCHEMA.md`; `ls wiki/` shows which exist today. A folder appears when its first note is written. A folder on disk that is missing from the SCHEMA table is drift: fix the table or the folder, never both silently.

## Timeline

- **__DATE__** | __ACTOR__ — Index created at vault bootstrap.
