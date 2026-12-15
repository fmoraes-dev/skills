---
id: "__UUID__"
title: "First contact"
type: reference
kind: contract
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "What a writer does at the start of every session, before the first edit."
tags: [governance, contract]
domain: "__DOMAIN__"
---

# First contact

## The rule

Before the first write in a session:

1. Read `AGENTS.md` and the files it lists, in its order.
2. Run `git status`. Uncommitted changes that are not yours belong to another writer: leave them unstaged and mention them in your report.
3. Search `wiki/` for the subject you are about to touch (file names, `title`, `aliases`, `tags`).
4. Open the template for the note type you will write.

## Why it exists

Most vault damage comes from writing before looking: duplicate notes, overwritten work from a parallel session, and frontmatter that drifts from the schema.

## Timeline

- **__DATE__** | __ACTOR__ — Contract created at vault bootstrap.
