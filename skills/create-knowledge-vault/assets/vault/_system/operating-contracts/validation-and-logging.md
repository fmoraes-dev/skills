---
id: "__UUID__"
title: "Validation and logging"
type: reference
kind: contract
status: active
created: __DATE__
updated: __DATE__
schema_version: 1
summary: "What is checked before a change is reported as done, when a run is logged, and the report format."
tags: [governance, contract]
domain: "__DOMAIN__"
---

# Validation and logging

## Validate

Run `python _system/scripts/validate.py` (add `--changed` to check only files changed since the last commit). Where Python is unavailable, check by hand, for every file you touched:

1. The file exists and its frontmatter parses.
2. Required keys are present; `type`, `status` and other vocabularies match `_system/SCHEMA.md`.
3. `id` is a version 4 UUID and no other file uses it.
4. No `{{…}}` placeholder or double-underscore scaffold name is left outside `_templates/`.
5. Every link resolves, with exact case.
6. Every provenance path (`raw_file`, `derived_from`) exists.
7. The body has no `Relations` section and does not restate frontmatter.
8. `## Timeline` is the last section (logs are exempt).
9. A raw file's folder agrees with its `processing_status`.
10. No machine-local file (`.claude/settings.local.json`, absolute host paths) is staged.

A change is done when every check passes. Report `passed`, `partial` (with what failed and why), or `failed`; never `passed` on a check you did not run.

## Log

Write a log in `logs/YYYY-MM-DD-<slug>.md` from `_templates/log.md` when a run:

- moves a raw file between lifecycle folders,
- changes two or more files,
- touches `_system/` or `_templates/`,
- performs a destructive operation, or
- runs unattended (scheduled or automated).

A single-file edit outside those cases needs only its Timeline entry. The log lists every file created, updated or moved.

## Report

End every run with:

```
Outcome: passed | partial | failed
Created: <paths>
Updated: <paths>
Moved: <from → to>
Log: <path or "not required">
Commit: <hash or "not requested">
Open: <anything unresolved>
```

## Timeline

- **__DATE__** | __ACTOR__ — Contract created at vault bootstrap.
