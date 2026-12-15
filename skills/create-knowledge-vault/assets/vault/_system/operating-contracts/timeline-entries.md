---
id: "__UUID__"
title: "Timeline entries"
type: reference
kind: contract
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "Shape and rules of the Timeline section that ends every wiki note."
tags: [governance, contract]
domain: "__DOMAIN__"
---

# Timeline entries

## The rule

Every wiki and governance note ends with `## Timeline`. Logs are exempt.

```
- **YYYY-MM-DD** | <actor> — <what changed, and on what evidence>
```

- Oldest entry first; append new entries at the bottom.
- `<actor>` is the real identity of whoever made the change: the human's name, or the agent or model actually running the session.
- Write only what happened, on evidence; never invent chronology. Use `~YYYY-MM` when only the month is known.
- Never delete or rewrite an entry; correct it with a new one.
- Backfilling Timelines across five or more existing notes is a batch: see `destructive-operations.md`.

## Timeline

- **__DATE__** | __ACTOR__ — Contract created at vault bootstrap.
