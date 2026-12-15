# Profile — Team wiki fed by work systems

For a team knowledge base fed by Jira, Confluence, GitHub, GitLab, incident tools or calendars. The trackers stay the system of record; the vault holds durable, de-duplicated knowledge distilled from them.

Every suggestion here is **inferred**: no working vault of this shape was measured. The nearest evidence is a product vault and an operations vault.

**Procedure label:** `process` or `runbook`.

## Suggested types

| type | kinds | definition | body sections | typical relations | fed by |
|---|---|---|---|---|---|
| `team` | — | An owning team: members, roles, on-call, areas | Mission · Members · Owns · Contacts | `part_of` organization | Confluence team space, CODEOWNERS |
| `service` | `component`, `repository` | A deployable unit with owner, runbook and dependencies | Purpose · Owner · Dependencies · Runbook · Pitfalls | `depends_on`, `part_of` team | repository README |
| `event` | `meeting`, `incident`, `release`, `milestone` | A dated occurrence worth keeping | per kind (see software-development profile) | `derived_from` source, `part_of` project | calendar, incident tool, release notes |

Base types this profile leans on:

- `decision` as an architecture decision record, with `supersedes` (from Confluence ADR pages or `docs/adr/`).
- `project` for epics and initiatives; `task` only for work that needs durable context.
- `reference` with kinds `spec` (RFC, design doc, threat model) and `glossary`.
- the procedure type for runbooks, SOPs and onboarding.
- `entity` with kinds `person` and `organization` (customers, vendors).

## Defaults

- Promote per **epic or release**, never one note per ticket: mirroring a tracker one-to-one doubles the vault and goes stale.
- Raw captures from each system land in `raw/<system>/` (`raw/jira/PROJ-123.md`); turn on branch `ingestion` and list each system in `source.kind` (`jira-issue`, `confluence-page`, `github-pr`, `github-readme`).
- Add `owner` to frontmatter; status vocabularies per type are mandatory here (tasks: work set; decisions: decision set; incidents: work set).
- Turn on branch `multi-writer-git`.
