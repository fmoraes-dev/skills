# Host — GitLab

Use when Step 1 found `glab` installed and `glab auth status` logged in to the right host. Otherwise follow `plain-git.md`.

## Facts to check (Step 1)

- `glab auth status` → host (gitlab.com or self-managed) and user. For a self-managed host, `GITLAB_HOST` or the configured host decides where the project is created.
- The target namespace: the user's own, or a group (`--group <group>`).
- Whether the project already exists: `glab repo view <group>/<name>` (exit code 0 = exists).
- The instance's allowed visibilities.

## Create the remote (Step 7, after the first commit)

Run inside the vault:

```bash
glab repo create <group>/<name> --private --description "<purpose>" --defaultBranch main --remoteName origin
```

Use `--internal` or `--public` only as agreed in Step 1. Without a visibility flag, GitLab applies the instance default, so always pass one. Leave out `--readme`: it clones and would replace the local setup.

Verify: `git remote -v` shows `origin`, and `glab repo view <group>/<name>` shows the expected visibility.

## Hand the human

```
git push -u origin main
```

## When the agent cannot create it

Give the human this checklist and wait:

1. Open `<host>/projects/new` → "Create blank project".
2. Namespace `<group>`, name `<name>`, visibility `<visibility>`; untick "Initialize repository with a README".
3. Create, then reply with the SSH or HTTPS clone URL.

Then: `git remote add origin <url>` and verify with `git remote -v`.
