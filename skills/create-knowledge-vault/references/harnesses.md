# Harnesses

The vault works the same in every harness because the model lives in the files, not in harness settings: `AGENTS.md` and `_system/` are the source of truth, and every harness-specific file only points to them.

## Entry files

| harness | file | content |
|---|---|---|
| any that reads `AGENTS.md` (Codex, Copilot, Cursor, Gemini CLI, many others) | `AGENTS.md` | the canonical entry file |
| Claude Code | `CLAUDE.md` | the single line `@AGENTS.md` |
| Cursor | `.cursor/rules/vault.mdc` | always-applied rule pointing to `AGENTS.md` (asset `cursor-rule.mdc`) |

Create `CLAUDE.md` and the Cursor rule only for harnesses named in Step 1. Never copy rules into them: a second copy drifts (both measured vaults that kept full copies had contradictions within months).

## Skills

Canonical location: `.agents/skills/<skill>/SKILL.md`, read natively by Cursor, Codex, Copilot, Gemini CLI and others following the agentskills.io convention. Claude Code reads `.claude/skills/` instead, so it gets a link to the same directory.

Link the whole directory once, relative, from the vault root:

| OS | command |
|---|---|
| Linux, macOS, Git Bash with symlinks enabled | `mkdir -p .claude && ln -s ../.agents/skills .claude/skills` |
| Windows (cmd; needs Developer Mode or an elevated shell) | `mkdir .claude & mklink /D .claude\skills ..\.agents\skills` |
| Windows (PowerShell; same requirement) | `New-Item -ItemType SymbolicLink -Path .claude\skills -Target ..\.agents\skills` |

For Cursor, add the same link at `.cursor/skills` when Step 1 found Cursor: discovery of `.agents/skills` in Cursor has been reported unreliable, and the extra link costs nothing.

Verify: list `.claude/skills/` and see the five vault skills.

**When the harness refuses the link.** Some harnesses protect their own configuration folder from agent writes (Claude Code refuses to create `.claude/skills` from inside a session). Do not work around it: create everything else, then give the human the exact link command for their OS from the table above, and list the step as pending in the report.

**Fallback when links fail** (Windows without Developer Mode, filesystems without symlinks): copy `.agents/skills/` to `.claude/skills/`, and say in the report that the copy exists. The validator (C19) fails when the copy drifts from `.agents/skills/`; after editing a skill, re-copy.

**Git and Windows.** Git stores the link as a symlink. A Windows clone with `core.symlinks=false` turns it into a small text file; the fix after cloning is to delete that file and run the link command above (or the copy fallback). Note this in the bootstrap log when the human's team uses Windows.

## Harness folders in git

Track: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `.agents/skills/`, the `.claude/skills` and `.cursor/skills` links. Ignore: machine-local settings (`.claude/settings.local.json`, scheduled-task locks), already in the asset `.gitignore`.
