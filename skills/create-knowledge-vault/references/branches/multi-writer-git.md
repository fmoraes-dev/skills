# Branch — multi-writer git

**Recommend when** more than one human or agent commits, a scheduled job commits automatically, or the vault is shared with a team.

## Adds

`_system/operating-contracts/git-and-commits.md` (and a row in `CONTRACTS.md`, "read before: any commit"):

```markdown
# Git and commits

## The rule

- **Who commits.** Each writer commits under its own identity:

  | writer | identity | commits what |
  |---|---|---|
  | <name> | <user.name> <user.email> | <scope> |

- **Stage explicit paths.** `git add <paths you changed>`; never `git add -A` while another writer may have work in progress. Check `git diff --cached --stat` before committing.
- **Messages.** Conventional Commits: `feat(capture): …`, `feat(wiki): …`, `fix(schema): …`, `chore(logs): …`. One logical change per commit.
- **Pushing.** <the human pushes | writers push after a passing validation>. Never force-push a shared branch.
- **Automation.** A scheduled commit job commits only when the validator passes and no run is in progress; it never commits a half-finished batch.
```

Fill the writers table from Step 1. Ask whether pushing stays with the human (default) or writers push after validation.
