---
id: "{{id}}"
title: "{{title}}"
type: log
status: passed               # passed | partial | failed
created: "{{date}}"
updated: "{{date}}"
schema_version: 1
summary: "{{summary}}"
domain: "__DOMAIN__"
log:
  actor: "{{actor}}"         # the real session identity
  trigger: ""                # human request | scheduled | follow-up
  started_at: "{{timestamp}}"
  completed_at: ""
operation:
  workflow: ""               # capture | process | promote | validate | review | bootstrap | other
  inputs: []
  files_created: []
  files_updated: []
  files_moved: []            # "<from> -> <to>"
  issues: []
  follow_up: []
---

# {{title}}

## Outcome

## Changes Made

## Validation

## Issues / Anomalies

## Follow-up
