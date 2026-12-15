# Branch — semantic curation

**Recommend when** promotion will run at volume or unattended (scheduled agents, batches of tens of captures), so every disposition must be auditable after the fact.

## Adds

`_system/operating-contracts/semantic-curation.md` (and a row in `CONTRACTS.md`, "read before: any promotion batch"):

```markdown
# Semantic curation

## The rule

- **Evidence packet.** Before promoting, collect for each candidate: the source note, the exact raw passages that support it (quoted with file path), and the existing nodes it might expand (found by searching titles, aliases and tags).
- **One disposition per candidate:** expand, create, already covered, defer, or reject. Record it in the source note's `processing.dispositions`.
- **Expand first.** `create` is allowed only when the packet shows no existing node can hold the material.
- **No inflation.** A node states nothing its packet does not support; qualifiers and limits travel with the claim.
- **Four separate counts** in the run log: candidates seen, expanded, created, and deferred plus rejected. They must add up.
- **Drafts are proposals.** A helper or subagent may draft; only the curator writes to `wiki/`, after checking each draft against its packet.
```

## Validator

No new checks. The log template's `operation.issues` holds any count that does not add up.
