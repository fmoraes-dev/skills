# Base taxonomy

Every vault starts with these twelve types declared in `_system/SCHEMA.md`, plus `log` for run logs. Declaring a type costs one table row; its folder appears only when its first note is written. Focus profiles (`profiles/`) add types on top; they never remove these.

## The twelve types

| type | folder | definition | use when | statuses | body sections (after `# Title`, before Evidence / Open Questions / Timeline) |
|---|---|---|---|---|---|
| `source` | `sources` | Summary and provenance of one captured artefact | One per processed raw capture or raw family | knowledge | Summary · Key Claims · Evidence Boundary · Candidate Notes |
| `concept` | `concepts` | Atomic explanation of one idea, term, model or mechanism | A standalone idea; not a procedure (→ procedure type) nor lookup (→ `reference`) | knowledge | Summary · Details · Caveats |
| `reference` | `references` | Stable lookup material | Consulted rather than argued: spec, glossary, cheatsheet, pointer, contract | knowledge | Summary · Details |
| *procedure* | *plural* | Repeatable procedure with preconditions, steps and verification | Anyone could execute it again | knowledge | Purpose · When to Run · Steps · Verification · Pitfalls |
| `decision` | `decisions` | An explicit choice with context, rationale and consequences | An alternative was rejected or a rule adopted | decision | Context · Decision · Rationale · Trade-offs · Consequences |
| `task` | `tasks` | Actionable work item with owner and closing lifecycle | Work that needs durable context; never a mirror of every ticket | work | What · Why It Matters · Owner · Due · Progress |
| `project` | `projects` | A bounded effort and its hub | One per initiative; children point `part_of` it | knowledge | Goal · Scope · Status (as of date) · Next Actions · Definition of Done |
| `entity` | `entities` | A named thing the vault reasons about, with identity over time | People, organizations, products, services, tools — one note per thing, with `kind` | knowledge | What It Is · Role / Ownership · Details |
| `pattern` | `patterns` | Recurring solution, heuristic or anti-pattern | Generalises across two or more sources; a one-off recipe is a procedure | knowledge | Summary · When It Applies · Why It Works · Limits |
| `question` | `questions` | Open question or knowledge gap | Unresolved and should outlive the session; closed by linking the answering note | knowledge | The Question · Why It Matters · Where It Surfaced · What Would Resolve It |
| `index` | `indexes` | Curated map that orders other notes | Eight or more notes share a topic, or a `part_of` parent needs a landing page | knowledge | Summary · Map |
| `note` | `notes` | Inbox for material that fits no type yet | Only with `status: draft`; reclassified at the next review | knowledge | free |

Plus the system row, which has no wiki folder:

| type | folder | definition | use when | statuses | body sections |
|---|---|---|---|---|---|
| `log` | *(none; lives in `logs/`)* | Run log | Written by `vault-validate` per `validation-and-logging.md` | log | Outcome · Changes Made · Validation · Issues / Anomalies · Follow-up |

## The procedure type

One concept, one name per vault. Ask which label the human uses and make that the type id and folder:

| label | folder | typical vault |
|---|---|---|
| `workflow` (default) | `workflows` | general, operations |
| `playbook` | `playbooks` | personal research, software development |
| `runbook` | `runbooks` | operations, on-call |
| `process` | `processes` | team, business |

The other labels become `aliases`, never parallel types.

## Kinds

`kind` is an optional governed sub-variant listed in the type's row. Default kinds:

- `reference`: `contract`, `spec`, `glossary`, `cheatsheet`, `pointer`, `report`
- `entity`: `person`, `organization`, `product`, `service`, `tool`
- `index`: `topic`, `hub`

Promote a kind to its own type only when at least one holds: it needs a **different body skeleton**, a **different lifecycle**, it is a **parent in a `part_of` chain** (course → module → lesson), or about **ten notes** of it are expected. Never keep both a kind and a type for the same thing.

## Templates

Ship a template only for a type whose body differs from `default.md`. From the base that means `source.md` and `log.md` (shipped as assets), and generated templates for the procedure type, `decision`, `task`, `project` and `question`: copy `default.md`, set `type`, set the status comment to the type's set, and replace the body sections with the row above. Every other base type points its `template` column at `default.md`.

## Relations

| key | meaning |
|---|---|
| `part_of` | belongs to a larger whole |
| `derived_from` | content comes from the target |
| `depends_on` | needs the target first |
| `supports` | is evidence for, or enables, the target |
| `preceded_by` | target comes immediately before in a sequence |
| `supersedes` | replaces the target |
| `related_to` | fallback only |

Optional, per profile: `contradicts` (research vaults that track competing claims). Never ship label-like keys (`tagged_with`, `authored_by`): topics go in `tags`, authors in `source.author`.

## SCHEMA row format

The rows written into the `## Note types` table of `_system/SCHEMA.md`:

```
| <type> | <folder> | <kinds, comma-separated> | <status set> | <template file> | <one-line description> |
```

Empty cells stay empty (no dash). The system row is always:

```
| log |  |  | log | log.md | Run log; lives in logs/, not wiki/ |
```

## Why this base

Measured across four working vaults (about 7,600 wiki notes): these are the types used in three or more vaults after merging synonyms, plus the four that are declared everywhere or heavily used in two. Twenty-two of seventy declared types in those vaults never received a note, which is why folders are lazy and profile types are opt-in.
