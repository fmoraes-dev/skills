# Branch — task lifecycle

**Recommend when** the vault will track work items (handoffs between agents, follow-ups, deliverables) and they need to close cleanly.

## Adds

- `wiki/tasks/completed/`, created with the first closed task.
- `owner` and `due` keys in the generated `_templates/task.md`.
- A `## Tasks` section in `_system/WORKFLOWS.md`:

```markdown
## Tasks

A task note uses the `work` status set: open → in-progress → done, or blocked, deferred, superseded. When it reaches `done`, `deferred` or `superseded`, it moves to `wiki/tasks/completed/` in the same change, with a Timeline entry saying why it closed. A task replaced by a newer one links it with `supersedes` on the new note. Task file names start with the creation date: `YYYY-MM-DD-<slug>.md`.
```

## Validator

C04 accepts `wiki/tasks/completed/` because deeper subfolders are allowed. Agreement between status and folder is checked by `vault-review`.
