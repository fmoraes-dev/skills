# agent-skills

[Agent Skills](https://agentskills.io) by Felipe Teixeira Moraes. Each skill is a folder under `skills/` that works in Claude Code, Cursor, Codex, Copilot, Gemini CLI and any other harness that reads `SKILL.md`.

## Skills

| skill | what it does |
|---|---|
| [create-knowledge-vault](#create-knowledge-vault) | Interviews you, then scaffolds a Markdown knowledge vault (LLM wiki) with governance, taxonomy, templates, vault skills, a validator and git. |
| [hermes-profile-identity-designer](#hermes-profile-identity-designer) | Creates, grades and standardizes `SOUL.md` identity files for [Hermes Agent](https://hermes-agent.nousresearch.com) profiles, including families of profiles serving one operator. Hermes only. |

## Install

Pick one method per agent; installing the same skill twice gives you two copies. Replace `<skill>` with a name from the table.

| agent | command |
|---|---|
| Any (Claude Code, Cursor, Codex, Copilot, Gemini CLI, …) | `npx skills add fmoraes-dev/agent-skills --skill <skill>` (omit `--skill` to choose interactively; `--list` lists them) |
| Claude Code (plugin) | `/plugin install <skill> --marketplace fmoraes-dev/agent-skills` (Claude Code ≥ 2.1.275); older: `/plugin marketplace add fmoraes-dev/agent-skills`, then `/plugin install <skill>@agent-skills` |
| GitHub CLI ≥ 2.90 | `gh skill install fmoraes-dev/agent-skills <skill>` |
| Manual | copy `skills/<skill>/` into `~/.claude/skills/`, `~/.agents/skills/`, or a project's `.agents/skills/` |

If your harness blocks reads outside the working directory (Claude Code's `blockReadsOutsideWorkingDirectories`, sandboxed agents), a symlinked install loads `SKILL.md` but not the skill's references and assets. Install a real copy instead (`npx skills add … --copy`, or the manual copy), or allow the skill's directory (`claude --add-dir <path>`).

## Layout

```
skills/<skill>/
├── SKILL.md          the procedure the agent follows
├── references/       read by the agent when a step points there
└── assets/           files the skill copies into its output, scripts
.claude-plugin/marketplace.json   one plugin entry per skill
```

## License

MIT, for every skill in this repository.

---

## create-knowledge-vault

Sets up a new Markdown knowledge vault with you: an LLM wiki, second brain, or team knowledge base kept in git, which humans edit in Obsidian or any editor and agents operate in any harness that reads `AGENTS.md`.

The agent interviews you in short rounds (each question comes with a recommended answer, so "yes" accepts it), reads only until you approve the plan, then scaffolds:

- **Governance**: `AGENTS.md`, `_system/` identity, index, schema and workflows, and operating contracts for editing, validation, timelines and destructive operations.
- **Taxonomy**: twelve base note types, plus types suggested for the vault's focus (personal research, operations, courses, software development, team wiki fed by Jira/Confluence/GitHub), each labelled as evidenced from working vaults or inferred.
- **Templates** whose frontmatter parses and carries its own vocabularies.
- **Vault skills** (`vault-capture`, `vault-process`, `vault-promote`, `vault-validate`, `vault-review`) in `.agents/skills/`, linked for Claude Code and Cursor.
- **A validator** (`_system/scripts/validate.py`, Python standard library only).
- **Git**: first commit, and a remote on GitHub, GitLab or any host. Pushing stays your call.

Thirteen optional branches cover what only some vaults need: source-system ingestion, large media, scoped subfolders, multi-writer git, search indexes, and more.

**Install:** `npx skills add fmoraes-dev/agent-skills --skill create-knowledge-vault`, or in Claude Code `/plugin install create-knowledge-vault --marketplace fmoraes-dev/agent-skills`.

**Use:** ask your agent to create a knowledge vault ("set up a knowledge vault for our platform team"). It surveys your machine, then asks its first round.

**Testing the validator:** the validator and its tests live in `skills/create-knowledge-vault/assets/scripts/`; a new vault receives only `validate.py`. From that folder:

```sh
CKV_ASSETS="$PWD/../vault" python3 -m unittest discover -s tests
CKV_ASSETS="$PWD/../vault" VALIDATE_NO_YAML=1 python3 -m unittest discover -s tests
```

Without `CKV_ASSETS` the tests that build a vault from the shipped assets are skipped.

---

## hermes-profile-identity-designer

Designs `SOUL.md`, the identity file of a Hermes Agent profile: who the agent is, what it protects, how it talks, when it uses tools, what it may remember, and when it stops to ask. It keeps project rules, live facts, secrets and procedures out of the identity, where they belong in `AGENTS.md`, memory, config or skills.

Three modes:

- **Generate**: asks for the profile's purpose, drafts every section from a lightweight template, then walks through the sections one at a time with your approval.
- **Grade**: scores an existing `SOUL.md` against a 13-category rubric and returns the highest-impact fixes, without rewriting.
- **Standardize / Update**: rewrites an existing `SOUL.md` into the standard structure while preserving its voice and hard limits, with gates that catch dropped limits and sections before you see the proposal.

For several profiles serving one operator, a doctrine reference covers division of labor, routing when ownership is unclear, standing mandates, gate proportionality, reporting cadence and a coordinator profile; another covers provisioning a new sibling (cloning, undoing inherited memory, enforcing limits in config, a fresh-session test).

**Install:** `npx skills add fmoraes-dev/agent-skills --skill hermes-profile-identity-designer`, or copy `skills/hermes-profile-identity-designer/` into `~/.hermes/skills/` (or a profile's `skills/`).

**Use:** in Hermes, "create a SOUL.md for a research analyst profile", "grade this SOUL.md", or "standardize this SOUL.md but keep the voice and hard limits". The output targets `~/.hermes/profiles/<profile-name>/SOUL.md`; the skill never writes to a live profile without your confirmation.
