# Profile — Software development

For a vault that supports building and running software: a product, a codebase, or a client engagement. Fed by meetings, briefings, design documents, code walkthroughs and tickets. Small, read by humans and agents, uncertainty written down explicitly.

**Procedure label:** `playbook`.

## Suggested types

| type | kinds | definition | evidence | body sections | typical relations |
|---|---|---|---|---|---|
| `event` | `meeting`, `incident`, `release`, `milestone` | Something that happened on a date and matters later | operator model; meetings in a product vault (2 notes); incidents in an operations vault (3) | meeting: Agenda · Key Decisions · Action Items · Open Questions; incident: Symptom · Root Cause · Fix · Lessons; release: Scope · Status · Notes | `derived_from` source, `part_of` project, `related_to` entity |
| `fact` | — | One atomic claim with provenance and confidence | operator model; product vault (4 notes) | Claim · Provenance · Context | `supports` decision, `derived_from` source |
| `constraint` | `policy` | A binding rule: who it binds, why, when it lifts | product vault (2); operations vault (3) | The Rule · Why It Exists · What It Means in Practice · Who It Binds · When It Lifts | `derived_from`, `related_to` |

Base types this profile leans on: `concept`, `decision`, `pattern`, `reference` (kinds `spec`, `glossary`, `pointer`), `task`, `playbook`, `project` (target, critical path, status as of a date), `question`, and `entity` with kinds `person`, `product`, `component`, `repository`.

## Defaults

- File names of `event` notes start with `YYYY-MM-DD-`; recordings and transcripts stay in `raw/`, the curated record lives in `wiki/events/`.
- `event` uses the `work` status set: incidents move open → in-progress → done; meetings, releases and milestones are written as `done` once they have happened (`open` while upcoming).
- `task` frontmatter gains `owner` and `due`; tasks capture work that needs durable context, not every ticket.
- `decision` notes use the `decision` status set and `supersedes` when a decision is revisited.
- Keep unknowns as `question` notes until resolved; never fill a gap with a guess.
