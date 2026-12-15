# Branch — domain scripts

**Recommend when** the vault will need repeatable batch work specific to its domain: bulk capture parsers, manifest builders, extra checks (scope slug agreement, status/folder agreement for tasks).

## Adds

- `_system/scripts/` as the only home for vault tooling, next to `validate.py`.
- `_system/scripts/README.md` with one row per script:

```markdown
| script | does | reads | writes | run |
|---|---|---|---|---|
| validate.py | checks notes against SCHEMA.md | vault | nothing | `python _system/scripts/validate.py` |
```

## Rules

- Every script takes the vault root as an argument or derives it from its own location; none hard-codes a machine path.
- Scripts that write support `--dry-run` and are run dry first.
- A new script is a code change: it gets its own commit and, where the team has one, review.
- Scripts are written when a batch has actually recurred, not in advance.
