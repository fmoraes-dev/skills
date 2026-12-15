# __VAULT_NAME__ — Agent Entry Point

This repository is a Markdown knowledge vault, not an application codebase. __PURPOSE__

## Read first, in order

1. `_system/IDENTITY.md` — purpose, scope, boundary, writers
2. `_system/INDEX.md` — layout and wiki taxonomy
3. `_system/SCHEMA.md` — frontmatter, types, vocabularies, link and naming rules
4. `_system/WORKFLOWS.md` — capture → process → promote → maintain
5. `_system/operating-contracts/CONTRACTS.md` — then the contract for your task
6. The template in `_templates/` for the note you are about to write

## Core rules

1. Search `wiki/` before creating a note; expand an existing node before creating a new one.
2. Every note carries the frontmatter in `_system/SCHEMA.md`; relations live in frontmatter only.
3. Raw captures live in `raw/` and keep their original content; their lifecycle is in `_system/WORKFLOWS.md`.
4. Every wiki note ends with `## Timeline`; see `timeline-entries.md`.
5. Confirm before any destructive operation; see `destructive-operations.md`.
6. Validate what you touched and log the run; see `validation-and-logging.md`.
7. Write in __LANGUAGE__.
8. Commit with Conventional Commits; the human pushes.

## Skills

Vault procedures are packaged as skills in `.agents/skills/` (mirrored into `.claude/skills/`): `vault-capture`, `vault-process`, `vault-promote`, `vault-validate`, `vault-review`. The `_system/` files above are the source of truth; the skills are the procedure.
