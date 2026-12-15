---
name: create-knowledge-vault
description: Use when creating a new Markdown knowledge vault (LLM wiki, second brain, team or project knowledge base) for agents and humans. Interviews the human in rounds, then scaffolds governance, taxonomy, templates, vault skills and git.
license: MIT
---

# Create a knowledge vault

Set up a new Markdown knowledge vault with the human: one git repository holding curated notes, raw captures, the rules that govern them, and the skills agents use to operate it. The vault behaves the same in Claude Code, Cursor, Codex or any other harness, because its model lives in files every harness reads.

## How to work

- **Facts are yours, decisions are theirs.** Look up everything the environment can tell you (filesystem, git, installed CLIs, auth state) yourself, using subagents for wide searches when the harness has them. Bring the human only decisions.
- **Rounds.** Put decisions in rounds. Number each question, give your recommended answer, and word it so "yes" accepts it. A question that depends on one still open waits for a later round.
- **Read-only until Step 4.** Until the human approves the plan, only read.
- **Secrets stay unread.** Leave `.env`, credential files and tokens alone.
- **Human-only steps become checklists.** When a step needs the human (creating a remote, granting access), give a short numbered checklist with exact URLs and values, then wait for their reply.
- **Evidence labels.** Every taxonomy suggestion says whether it is *evidenced* (seen in working vaults, with counts) or *inferred*.

## Step 1: Survey and identity

Collect the facts first:

- OS and shell; whether symlinks can be created in the target directory (try one in a temp dir).
- `git --version`, `git config user.name` and `user.email`.
- Host CLIs and their auth: `gh auth status`, `glab auth status`.
- Python: `python3 --version`, `python --version`, or `py --version` on Windows.
- Harness folders the human already uses (`~/.claude`, `~/.cursor`, `.agents`), and where their other repositories live.
- Whether the proposed target path exists and is empty.

Then ask, in the first round:

1. The vault's name and one-sentence purpose.
2. Where it lives (recommend a new directory beside the human's other repositories).
3. The language notes are written in (recommend English unless the human writes in another).
4. Who writes to it: solo or team, and which harnesses (recommend those found on the machine).
5. The host and visibility: GitHub, GitLab, another git host, or local only (recommend the host whose CLI is logged in, private).
6. Which systems will feed it (Jira, Confluence, GitHub, documents, meetings, videos, none yet). Recorded as planned sources; connecting them is a separate task.
7. In and out of scope, and any sibling vault it must stay separate from.

Done when every question is answered and you hold a facts table: OS, shell, symlinks yes/no, git identity, host CLI and account, Python command or none, harnesses, target path.

## Step 2: Taxonomy

Read [`references/taxonomy/base.md`](references/taxonomy/base.md). Present the twelve base types in one table. Ask the vault's focus, then read the matching profile and present its suggested types, each labelled *evidenced* or *inferred*:

| focus | profile |
|---|---|
| one person's research and learning | [`personal-research.md`](references/taxonomy/profiles/personal-research.md) |
| running systems, agent memory, operations | [`operations.md`](references/taxonomy/profiles/operations.md) |
| courses, programmes, learning communities | [`courses.md`](references/taxonomy/profiles/courses.md) |
| building software: product, codebase, engagement | [`software-development.md`](references/taxonomy/profiles/software-development.md) |
| a team knowledge base fed by work systems | [`team-wiki.md`](references/taxonomy/profiles/team-wiki.md) |
| anything else | [`other.md`](references/taxonomy/profiles/other.md) |

A vault may combine two profiles; merge their suggestions and keep one name per concept. Settle in rounds:

- the procedure type's label (`workflow`, `playbook`, `runbook` or `process`);
- each suggested profile type: in or out;
- the kinds of `reference`, `entity` and `index`;
- extra relation keys the profile proposes (`contradicts`);
- the `source.kind` values (default: `article, post, video, transcript, document, pdf, meeting, repository, conversation`, plus one per planned source system);
- `link_style`: `wikilink` (default) or `path` (when file names will repeat across scoped subfolders).

Done when every base and suggested type is in or out, each has a folder, kinds, status set and template, and the relation and `source.kind` lists are final. No folder is created for any type now: folders appear with their first note.

## Step 3: Optional branches

Each branch is a reference file with its trigger. Recommend on or off from Steps 1 and 2:

| branch | switch on when |
|---|---|
| [`ingestion`](references/branches/ingestion.md) | source systems were named, or captures arrive in bulk |
| [`semantic-curation`](references/branches/semantic-curation.md) | promotion runs at volume or unattended |
| [`scoped-subfolders`](references/branches/scoped-subfolders.md) | content splits into collections (courses, clients, topics) |
| [`large-media`](references/branches/large-media.md) | video, audio or files over about 50 MB |
| [`search-index`](references/branches/search-index.md) | over about 500 notes, or an external indexer reads the vault |
| [`unique-basenames`](references/branches/unique-basenames.md) | `wikilink` style with vault-wide name resolution |
| [`multi-writer-git`](references/branches/multi-writer-git.md) | several humans or agents commit, or a job auto-commits |
| [`memory-routing`](references/branches/memory-routing.md) | writing agents keep their own memory layers |
| [`sibling-vaults`](references/branches/sibling-vaults.md) | sibling vaults overlap in subject |
| [`prose-style`](references/branches/prose-style.md) | humans read notes as standalone documents |
| [`task-lifecycle`](references/branches/task-lifecycle.md) | the vault tracks work items |
| [`submodule`](references/branches/submodule.md) | the vault nests inside a parent repository |
| [`domain-scripts`](references/branches/domain-scripts.md) | repeatable domain batch work is expected |

Read a branch file before recommending it on, and settle any decision it raises ("Decide in the round") in the same round. Done when every branch is on or off and each switched-on branch's decisions are answered.

## Step 4: Agree the plan

Show:

1. The file tree to be created, with every file's source: an asset (`assets/vault/…`), a generated template, or a branch file.
2. The `## Note types` table exactly as it will appear in `_system/SCHEMA.md` (row format in `base.md`).
3. `AGENTS.md` with its placeholders filled.
4. The harness wiring from [`references/harnesses.md`](references/harnesses.md): which entry files, which skill links, and the copy fallback if Step 1 found no symlink support.
5. The git plan from the host file for Step 1's answer: [`github.md`](references/hosts/github.md), [`gitlab.md`](references/hosts/gitlab.md) or [`plain-git.md`](references/hosts/plain-git.md).

Settle open items in further rounds. Done when the human approves the tree, the type table and `AGENTS.md`.

## Step 5: Scaffold

Create the vault from `assets/`:

1. Copy `assets/vault/` into the target. Rename `gitignore` → `.gitignore`, `gitattributes` → `.gitattributes`, and `cursor-rule.mdc` → `.cursor/rules/vault.mdc` (only if Cursor is in use; drop `CLAUDE.md` if Claude Code is not).
2. Copy `assets/scripts/validate.py` to `_system/scripts/validate.py`. If this copy of the skill has no such file, skip this item and note it in the report.
3. Copy each folder of `assets/vault-skills/` to `.agents/skills/`, then wire `.claude/skills` (and `.cursor/skills` for Cursor) per `harnesses.md`.
4. Create `raw/`, `raw/processed/`, `raw/promoted/`, `raw/assets/`, `wiki/` and `logs/`, each holding an empty `.gitkeep` until its first file. No type folders under `wiki/`.
5. Generate `_templates/<type>.md` for each accepted type with its own body skeleton (rule in `base.md`; skeletons in `base.md` and the profile).
6. Apply each switched-on branch: its contract files, sections and rows. Contracts a branch adds take the frontmatter of `first-contact.md` (`type: reference`, `kind: contract`), get a row in `CONTRACTS.md`, and end with `## Timeline`.
7. Replace every scaffold placeholder outside `_templates/` — except `__DOMAIN__`, which is replaced in `_templates/` too:

| placeholder | value |
|---|---|
| `__VAULT_NAME__`, `__PURPOSE__`, `__FOCUS__`, `__LANGUAGE__`, `__VAULT_PATH__` | Step 1 answers; focus = the chosen profiles |
| `__DOMAIN__` | the vault's slug, used as the constant `domain` |
| `__IN_SCOPE__`, `__OUT_OF_SCOPE__`, `__BOUNDARY__`, `__WRITERS__`, `__PLANNED_SOURCES__` | Step 1 answers, as bullet lists |
| `__REMOTE__`, `__INDEX_INTEGRATION__`, `__BRANCHES__` | the plan (`none yet`, `none`, branch names) |
| `__TYPE_ROWS__`, `__SOURCE_KINDS__`, `__LINK_STYLE__`, `__EXTRA_RELATION_ROWS__` | Step 2 |
| `__EXTRA_LAYOUT_ROWS__`, `__EXTRA_WORKFLOW_SECTIONS__`, `__EXTRA_CONTRACT_ROWS__` | Step 3 branches, or an empty string |
| `__DATE__` | today, `YYYY-MM-DD` |
| `__ACTOR__` | your real identity: the human's name, or the agent or model actually running |
| `__UUID__` | a fresh v4 UUID **per file**, from a tool, never typed: `uuidgen`, `python3 -c "import uuid;print(uuid.uuid4())"`, `cat /proc/sys/kernel/random/uuid` (Linux), PowerShell `[guid]::NewGuid()` |

Done when every row of the approved tree exists on disk and a search for `__[A-Z][A-Z0-9_]*__` outside `_templates/` finds nothing.

## Step 6: Validate

1. Run `python _system/scripts/validate.py` (or `python3`, `py`). Without Python or without the script, walk the checklist in `_system/operating-contracts/validation-and-logging.md` over every created file.
2. Fix every error and re-run.
3. Write `logs/YYYY-MM-DD-vault-bootstrap.md` from `_templates/log.md`: the answers from every round, the files created, the branches applied, and the validator output summary. Validate the log too.

Done when the validator reports zero errors (or every manual check passes) and the bootstrap log exists.

## Step 7: Git and remote

1. `git init -b main` in the vault (skip if Step 1 found an existing empty repository).
2. Stage the created paths explicitly and commit: `chore(vault): bootstrap <vault name>`.
3. Create or connect the remote per the host file chosen in Step 4, or give the human its checklist and wait.
4. Record the remote in `_system/IDENTITY.md` with a second commit if it was not known at scaffold time.

Pushing is the human's call: hand them the exact push command.

Done when the commit exists, the remote is configured or explicitly deferred, and you have reported: the vault path, the commit hash, the remote, each approved tree row's outcome, the branches applied, anything skipped with its reason, and the push command.
