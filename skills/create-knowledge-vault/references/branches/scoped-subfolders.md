# Branch — scoped subfolders

**Recommend when** the material partitions into discrete collections that each deserve their own subtree (courses, clients, projects, topics), or a type is expected to pass about 50 notes.

## Adds

- One scope level under each type folder: `wiki/<folder>/<scope-slug>/<note>.md`.
- A scope field in the default template, named for the axis (`course`, `client`, `project`, `topic`), holding at least `slug` and `title`. The slug **equals** the path segment.
- A `## Scopes` table in `_system/INDEX.md` listing every slug, its title and its status. `_cross-<axis>` (for example `_cross-course`) is reserved for notes that synthesise across scopes.
- `link_style: path` in `SCHEMA.md` when the same file name will recur across scopes (lesson names repeat across courses); otherwise keep `wikilink`.

## Rule text for `vault-editing.md`

```markdown
- **Scope.** A note in a scoped folder lives at `wiki/<folder>/<slug>/` and its `<axis>.slug` field equals `<slug>`. A new slug is added to the Scopes table in `_system/INDEX.md` in the same change.
```

## Validator

The scope field/path agreement is not checked by the stock validator; `vault-review` checks it by hand, or add a check through branch `domain-scripts`.
