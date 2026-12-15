# Branch — sibling vaults

**Recommend when** this vault has sibling vaults with overlapping subject matter, or its content may later be promoted into a broader vault.

## Adds

- A filled `## Boundary` section in `_system/IDENTITY.md` naming each sibling and what belongs there instead.
- When the routing is not obvious from one paragraph, `_system/operating-contracts/separation-boundaries.md` (row in `CONTRACTS.md`, "read before: writing a note whose subject a sibling also covers"):

```markdown
# Separation boundaries

## The rule

| subject | belongs in | how to refer to it from here |
|---|---|---|
| <subject> | <sibling vault> | name the sibling and the note title in prose; no links across vaults |

Facts are never copied between vaults silently. When material moves to another vault (promotion), the receiving note records its origin as text (vault and path at the time), and the original stays here unchanged.
```

## Why prose references

A link into another repository breaks for anyone who has only one of them cloned; a named origin still tells a reader where to look.
