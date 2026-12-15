# Profile — Operations and agent memory

For a vault that records verified facts about running systems and the work of agents operating them: environments, services, incidents, rules, handoffs. Fed mostly by observation, not by captures.

**Procedure label:** `runbook` or `workflow`.

## Suggested types

| type | kinds | definition | evidence | body sections | typical relations |
|---|---|---|---|---|---|
| `environment` | — | A host, cluster or storage environment and its verified state | operations vault (8 notes) | Role · Services (verified on date) · Plan · Follow-up | `part_of`, `depends_on` |
| `service` | — | A running service or integration | operations vault (9) | Purpose · Layout · Configuration · Pitfalls · Recovery | `depends_on` environment |
| `incident` | — | Post-mortem of a failure | operations vault (3) | Symptom · Root Cause · Fix · Lessons | `derived_from` evidence, `related_to` service |
| `constraint` | `policy` | A rule agents and operators must obey | operations vault (3 + 1 policy) | The Rule · Rationale · Examples · Who It Binds · When It Lifts | `supports`, `related_to` |

`environment` and `service` are promoted from `entity` kinds because each has its own skeleton. Base types this profile leans on: `task` shaped as a handoff (Why This Task Exists · Verified Facts · Requested Of · Boundaries · Progress · Still Open), `decision`, `reference` with kind `report` for dated audits, `entity` with kinds `person` (operators, agents) and `tool` (installed skills, as pointer notes).

## Defaults

- Turn on branch `task-lifecycle` (closed tasks move to `wiki/tasks/completed/`) and branch `memory-routing` when agents keep their own memory.
- Add an `operational` frontmatter block to the default template: `owner`, `verification` (how and when the fact was last checked), `expiry`.
- No `source` notes unless something is captured; provenance lives in `operational.verification`.
- Dated notes (tasks, incidents, reports, decisions) start with `YYYY-MM-DD-`.
