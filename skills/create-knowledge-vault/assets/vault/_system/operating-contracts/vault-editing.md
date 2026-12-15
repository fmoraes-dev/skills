---
id: "__UUID__"
title: "Vault editing"
type: reference
kind: contract
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "How notes are created and changed: smallest edit, evidence first, expand before create."
tags: [governance, contract]
domain: "__DOMAIN__"
---

# Vault editing

## The rule

- **Expand before create.** Add to the existing node that already covers the subject; create a new node only when none can hold the material.
- **Smallest edit.** Change the section that needs it; keep the rest of the note byte for byte.
- **Evidence first.** Every claim in `wiki/` traces to a source note, a raw capture, or a verified observation, named in `relations.derived_from` or `## Evidence / Source Notes`. A claim without support is written as an open question, not a fact.
- **Keep qualifiers.** Carry the source's conditions and limits into the note; never state a claim more strongly than its source.
- **Raw stays raw.** Captures in `raw/` are never edited; only their `processing_status` and folder change.
- **Placement.** A note lives in the folder of its `type` (see `_system/SCHEMA.md`); create the folder with the note when it is the first of its type.
- **Update metadata.** Every edit sets `updated` and adds a Timeline entry.

## Processing and promotion

Processing is bookkeeping: duplicate checks, source notes, lifecycle and provenance fields, validation. Promotion is knowledge growth: expanding existing nodes first, then creating new ones the evidence supports. The steps are in `_system/WORKFLOWS.md`.

## Timeline

- **__DATE__** | __ACTOR__ — Contract created at vault bootstrap.
