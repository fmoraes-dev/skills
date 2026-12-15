# Host — GitHub

Use when Step 1 found `gh` installed and `gh auth status` logged in to the right account. Otherwise follow `plain-git.md`.

## Facts to check (Step 1)

- `gh auth status` → account and host (github.com or an Enterprise host).
- `gh api user --jq .login` and, for an organization, `gh api orgs/<org> --jq .login`.
- Whether `<owner>/<name>` already exists: `gh repo view <owner>/<name>` (exit code 0 = exists).
- The organization's allowed visibilities (some forbid public, some require `internal`).

## Create the remote (Step 7, after the first commit)

```bash
gh repo create <owner>/<name> --private --source=. --remote=origin --description "<purpose>"
```

Use `--internal` or `--public` only as agreed in Step 1. Leave out `--push`: pushing is the human's call.

Verify: `git remote -v` shows `origin`, and `gh repo view <owner>/<name> --json visibility,url` matches the plan.

## Hand the human

```
git push -u origin main
```

## When the agent cannot create it

Organization policy, missing scopes or SSO can block creation. Give the human this checklist and wait:

1. Open `https://github.com/new` (or the organization's "New repository" page).
2. Owner `<owner>`, name `<name>`, visibility `<visibility>`; leave README, .gitignore and licence unchecked.
3. Create, then reply with the repository URL.

Then: `git remote add origin <url>` and verify with `git remote -v`.
