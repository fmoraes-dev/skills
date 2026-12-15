# agent-skills

[Agent Skills](https://agentskills.io) by Felipe Teixeira Moraes. Each skill is a folder under `skills/` that works in Claude Code, Cursor, Codex, Copilot, Gemini CLI and any other harness that reads `SKILL.md`.

## Skills

| skill | what it does |
|---|---|
| [create-knowledge-vault](#create-knowledge-vault) | Interviews you, then scaffolds a Markdown knowledge vault (LLM wiki) with governance, taxonomy, templates, vault skills, a validator and git. |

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
