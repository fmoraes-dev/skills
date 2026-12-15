---
id: "{{id}}"
title: "{{title}}"
processing_status: raw-captured   # raw-captured | partial | failed | processed | promoted; must match the folder
captured: "{{timestamp}}"         # quoted ISO-8601
captured_by: "{{actor}}"
source:
  kind: "{{source_kind}}"         # a value from SCHEMA.md "source.kind"
  url: ""
  author: ""
  published: ""
attachments: []                   # paths under raw/assets/, each with its sha256
---

{{content}}
