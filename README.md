# create-knowledge-vault

An [Agent Skill](https://agentskills.io) that sets up a new Markdown knowledge vault with you: an LLM wiki, second brain, or team knowledge base kept in git, which humans edit in Obsidian or any editor and agents operate in Claude Code, Cursor, Codex or any harness that reads `AGENTS.md`.

The agent interviews you in short rounds (each question comes with a recommended answer, so "yes" accepts it), reads only until you approve the plan, then scaffolds:

- **Governance**: `AGENTS.md`, `_system/` identity, index, schema and workflows, and operating contracts for editing, validation, timelines and destructive operations.
- **Taxonomy**: twelve base note types, plus types suggested for the vault's focus (personal research, operations, courses, software development, team wiki fed by Jira/Confluence/GitHub), each labelled as evidenced from working vaults or inferred.
- **Templates** whose frontmatter parses and carries its own vocabularies.
- **Vault skills** (`vault-capture`, `vault-process`, `vault-promote`, `vault-validate`, `vault-review`) in `.agents/skills/`, linked for Claude Code.
- **A validator** (`_system/scripts/validate.py`, Python standard library only).
- **Git**: first commit, and a remote on GitHub, GitLab or any host. Pushing stays your call.

Thirteen optional branches cover what only some vaults need: source-system ingestion, large media, scoped subfolders, multi-writer git, search indexes, and more.

## Install

Pick one method per agent; installing twice gives you the skill twice.

| agent | command |
|---|---|
| Any (Claude Code, Cursor, Codex, Copilot, Gemini CLI, …) | `npx skills add fmoraes-dev/create-knowledge-vault` |
| Claude Code (plugin) | `/plugin marketplace add fmoraes-dev/create-knowledge-vault`, then `/plugin install create-knowledge-vault@create-knowledge-vault` |
| GitHub CLI ≥ 2.90 | `gh skill install fmoraes-dev/create-knowledge-vault` |
| Manual | copy `skills/create-knowledge-vault/` into `~/.claude/skills/`, `~/.agents/skills/`, or a project's `.agents/skills/` |

If your harness blocks reads outside the working directory (Claude Code's `blockReadsOutsideWorkingDirectories`, sandboxed agents), a symlinked install loads `SKILL.md` but not its references and assets. Install a real copy instead (`npx skills add … --copy`, or the manual copy), or allow the skill's directory (`claude --add-dir <path>`).

## Use

Ask your agent to create a knowledge vault ("set up a knowledge vault for our platform team"). It will survey your machine, then ask its first round.

## Layout

```
skills/create-knowledge-vault/
├── SKILL.md          the step-by-step procedure
├── references/       taxonomy, focus profiles, optional branches, hosts, harnesses
└── assets/           files copied into the new vault, vault skills, validator
```

## License

MIT.

## Testing the validator

The validator and its tests live in `skills/create-knowledge-vault/assets/scripts/`; a new vault receives only `validate.py`. From that folder:

```sh
CKV_ASSETS="$PWD/../vault" python3 -m unittest discover -s tests
CKV_ASSETS="$PWD/../vault" VALIDATE_NO_YAML=1 python3 -m unittest discover -s tests
```

Without `CKV_ASSETS` the tests that build a vault from the shipped assets are skipped.
