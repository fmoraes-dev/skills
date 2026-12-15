---
name: vault-promote
description: Use when processed sources in this vault have candidate notes to turn into wiki knowledge. Expand existing nodes first, create only on evidence.
---

# Vault promote

Read `_system/WORKFLOWS.md` § Promote, `_system/SCHEMA.md` (types and relations), `_system/operating-contracts/vault-editing.md`, and the semantic-curation contract if `CONTRACTS.md` lists one.

For each source note in scope, for each candidate in it:

1. **Search.** Look for existing nodes that already hold or could hold the candidate: titles, aliases, tags, and the folder of the likely type.
2. **Dispose.** Give the candidate exactly one disposition and record it in the source note's `processing.dispositions`:
   - **expand**: add the material to the existing node (smallest edit), cite the source in `relations.derived_from`, add a Timeline entry;
   - **create**: no existing node can hold it and the source supports it; new note from the type's template, folder created if it is the first of its type;
   - **already covered**: the existing node says it; add the source to its `derived_from` only if that strengthens the evidence;
   - **defer**: plausible but the evidence is thin; leave it as a candidate or open a `question` note;
   - **reject**: unsupported or out of scope, with the reason.
3. **Keep qualifiers.** A node never states a claim more strongly than its source; carry conditions and limits across.
4. **Close the source.** When every candidate has a disposition, add the source to `supports` on the nodes it underpins, set the capture's `processing_status: promoted`, and move it to `raw/promoted/`.
5. **Validate and log.** Run `vault-validate`; the log states the count of each disposition.

Ask before the run if it will edit five or more existing wiki notes (`destructive-operations.md`). Done when every candidate in scope has a recorded disposition, the counts add up, and validation passes.
