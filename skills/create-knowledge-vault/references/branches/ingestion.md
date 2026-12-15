# Branch — ingestion

**Recommend when** Step 1 listed planned source systems (Jira, Confluence, GitHub, a CRM, a feed), or captures will arrive in bulk.

## Adds

- `raw/<system>/` per source system (`raw/jira/`, `raw/confluence/`), created on first capture.
- One `source.kind` value per system in `_system/SCHEMA.md` (`jira-issue`, `confluence-page`, `github-pr`, `github-readme`, …).
- A `## Source systems` section in `_system/WORKFLOWS.md`:

```markdown
## Source systems

| system | raw folder | source.kind | captured how | promotion unit |
|---|---|---|---|---|
| <system> | raw/<system>/ | <kind> | <export, API, manual copy> | <per epic, per page tree, per release> |

A capture from a source system is a raw file with the item's identifier in its name (`raw/jira/PROJ-123.md`) and its URL in `source.url`. Re-capturing an item writes a new file with a date suffix; it never overwrites an earlier capture. The tracker stays the system of record: the vault promotes per promotion unit, never one wiki note per item.
```

## Leaves out

Connecting to the systems. Credentials, API clients and sync jobs are a separate task; record the intended method in the table and stop there.
