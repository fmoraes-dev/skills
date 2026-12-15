# Branch — search index

**Recommend when** the vault will pass about 500 notes, or an external indexer (an embedding store, a graph tool, a RAG service) will read it.

## Adds

- One line in `_system/IDENTITY.md` naming the integration: `Index integration: <tool>, reads <paths>, rebuilt by <command or schedule>`.
- `_system/index/README.md` stating what builds the index, where its output lives, and that the index is derived: the Markdown files are the source of truth, and the index is rebuilt rather than edited.
- Generated outputs (`*.sqlite`, embeddings, reports) are ignored; the build script, if any, is tracked.

## Rule

The indexer reads the vault; it never writes canonical notes. Suggestions it produces (missing links, possible duplicates, candidate concepts) go into a report under `logs/` and become changes only through the normal workflows.

## Leaves out

Installing or configuring the indexer: that depends on the tool and is a separate task.
