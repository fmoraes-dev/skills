---
id: "{{id}}"
title: "{{title}}"
type: source
kind: ""                     # optional
status: draft                # draft | active | reviewed | deprecated | superseded | archived
created: "{{date}}"
updated: "{{date}}"
schema_version: 1
summary: "{{summary}}"
aliases: []
tags: []
domain: "__DOMAIN__"
priority: normal             # low | normal | high | critical
confidence: medium           # low | medium | high
authorship:
  created_by: "{{actor}}"
  contributors: []
  ai_assisted: false
source:
  kind: "{{source_kind}}"    # a value from SCHEMA.md "source.kind"
  url: ""
  author: ""
  published: ""              # YYYY-MM-DD when known
  captured: "{{date}}"
  raw_file: "{{raw_file}}"   # vault-relative path of the capture
  sha256: ""                 # of the capture or its main binary
relations:
  part_of: []
  derived_from: []           # the raw capture
  supports: []               # nodes this source underpins, added at promotion
  related_to: []
processing:
  candidates: []             # proposed nodes; each gets a disposition at promotion
  dispositions: []           # "<candidate> -> expand | create | covered | defer | reject: <note>"
lifecycle:
  reviewed: false
  review_date: ""
---

# {{title}}

## Summary

## Key Claims

## Evidence Boundary

What this source does and does not show: missing data, conditions, the author's stake.

## Candidate Notes

## Open Questions

## Timeline

- **{{date}}** | {{actor}} — Source note written from `{{raw_file}}`.
