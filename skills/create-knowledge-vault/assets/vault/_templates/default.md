---
id: "{{id}}"                 # uuid v4 from a tool, never hand-typed
title: "{{title}}"
type: "{{type}}"             # a type from _system/SCHEMA.md "Note types"
kind: ""                     # optional; one of the type's kinds, or empty
status: draft                # knowledge: draft | active | reviewed | deprecated | superseded | archived (other sets in SCHEMA.md)
created: "{{date}}"          # YYYY-MM-DD
updated: "{{date}}"
schema_version: 1
summary: "{{summary}}"       # one or two sentences, self-sufficient
aliases: []
tags: []                     # topic labels only
domain: "__DOMAIN__"
priority: normal             # low | normal | high | critical
confidence: medium           # low | medium | high
authorship:
  created_by: "{{actor}}"    # the real session identity
  contributors: []
  ai_assisted: false
relations:                   # lists of links; keys from SCHEMA.md "Relations"
  part_of: []
  derived_from: []
  depends_on: []
  supports: []
  preceded_by: []
  supersedes: []
  related_to: []
lifecycle:
  reviewed: false
  review_date: ""
---

# {{title}}

## Summary

## Details

## Evidence / Source Notes

## Open Questions

## Timeline

- **{{date}}** | {{actor}} — Created.
