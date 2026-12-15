# Branch — memory routing

**Recommend when** agents that write to this vault also keep their own memory (native memory files, skills, session history, semantic recall), so the same fact could land in several places.

## Adds

`_system/operating-contracts/memory-routing.md` (and a row in `CONTRACTS.md`, "read before: saving anything durable"):

```markdown
# Memory routing

## The rule

Each kind of knowledge has one home:

| knowledge | home |
|---|---|
| Durable, sourced knowledge others will need | this vault (`wiki/`) |
| A repeatable procedure | a skill (`.agents/skills/` here, or the agent's own skills) |
| A compact fact the agent needs every session | the agent's native memory, kept short |
| What happened in a past session | the agent's session history; not copied here |
| Progress that will be stale within a week | nowhere durable |

The vault wins when it disagrees with an agent's memory: memory points to where to look, the vault note is the citation. When an agent finds its memory contradicts a note, it reports the conflict instead of silently picking one.
```

Fill the table's "home" column with the actual layers the writers use (Step 1).
