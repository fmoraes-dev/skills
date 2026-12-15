# Branch — unique basenames

**Recommend when** `link_style` is `wikilink` and the vault will be read by tools that resolve `[[name]]` vault-wide (Obsidian shortest-path links, most indexers). Not compatible with branch `scoped-subfolders` when file names repeat across scopes.

## Adds

`_system/operating-contracts/unique-basenames.md` (and a row in `CONTRACTS.md`, "read before: creating or renaming a file"):

```markdown
# Unique basenames

## The rule

Every Markdown file name is unique across the vault, in `wiki/`, `raw/`, `_system/`, `_templates/` and `logs/`. Before creating or renaming a file, search for the name. On a collision, add a meaningful qualifier (`-source`, `-2026`, `-<scope>`), never a random hash. Links use `[[basename]]` with exact case.

## Why it exists

A `[[name]]` that matches two files resolves differently in different tools, so a link that works in the editor points somewhere else for an agent.
```

## Validator

C10 already fails an ambiguous `[[basename]]`. This branch makes the rule proactive: names are checked when created, not when first linked.
