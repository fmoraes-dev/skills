---
id: "__UUID__"
title: "Workflows — __VAULT_NAME__"
type: reference
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "The four vault operations: capture, process, promote and maintain. Each has a matching skill in .agents/skills/."
tags: [governance]
domain: "__DOMAIN__"
---

# Workflows — __VAULT_NAME__

Material moves through the vault in one direction: **capture → process → promote**, with **maintain** running alongside. Each stage has a skill in `.agents/skills/`; this file defines what the stage means, the skill carries the steps.

## Capture — `vault-capture`

Put external material into `raw/` exactly as received, plus provenance: where it came from, when, by whom, and a SHA-256 of any binary in `raw/assets/`. A capture is not edited afterwards. Set `processing_status: raw-captured`.

## Process — `vault-process`

Processing is bookkeeping, not synthesis. For each capture: check for duplicates in `raw/` and `wiki/sources/`, write one source note in `wiki/sources/` (summary, key claims, evidence boundary, candidate nodes), link it back to the raw file, set `processing_status: processed`, and move the file to `raw/processed/`. Candidates are proposals only.

## Promote — `vault-promote`

Promotion turns candidates into durable knowledge. Expand an existing node first; create a new node only when no existing node can hold the material and the evidence supports it. Each candidate gets exactly one disposition: **expand**, **create**, **already covered**, **defer**, or **reject**. Every new or expanded node cites its sources in `relations.derived_from`. When all candidates of a capture are disposed, set `processing_status: promoted` and move the raw file to `raw/promoted/`.

Moving raw files between lifecycle folders is not destructive.

## Maintain — `vault-validate` and `vault-review`

- `vault-validate` runs after every change: the validator, the log, and the report.
- `vault-review` is a periodic audit: stale notes, inbox `note`s to reclassify, orphans, drift between SCHEMA and disk, open questions that now have answers.

## Destructive operations

Defined in `operating-contracts/destructive-operations.md`. Ask, then wait for the human's answer in a later turn.
__EXTRA_WORKFLOW_SECTIONS__

## Timeline

- **__DATE__** | __ACTOR__ — Workflows created at vault bootstrap.
