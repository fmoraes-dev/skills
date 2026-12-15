---
id: "__UUID__"
title: "Destructive operations"
type: reference
kind: contract
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "Which operations need the human's confirmation first, and how to ask."
tags: [governance, contract]
domain: "__DOMAIN__"
---

# Destructive operations

## The rule

These need the human's explicit confirmation before they run:

- deleting any file,
- replacing the whole content of an existing note,
- moving or renaming a directory,
- reorganizing the taxonomy (merging, splitting or retyping types or folders),
- a batch that edits five or more existing wiki notes,
- anything that loses data or history (force-push, history rewrite).

## How to ask

State the exact operation, the files it touches, how to undo it, and what happens if the human says no. Then stop and wait: the confirmation arrives in a later turn, never in the same turn as the question. A confirmation covers the batch it named; a new batch is a new question.

## Not destructive

Creating notes, appending sections, fixing frontmatter, adding Timeline entries, and moving raw files between lifecycle folders proceed without asking.

## Timeline

- **__DATE__** | __ACTOR__ — Contract created at vault bootstrap.
