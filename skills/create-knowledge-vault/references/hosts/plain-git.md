# Host — plain git

Use for any remote the agent cannot create itself: Bitbucket, Azure DevOps, Gitea or Forgejo, a bare repository on a server, or GitHub and GitLab without a logged-in CLI. Also use when the human wants no remote yet.

## Facts to check (Step 1)

- `git --version`, and `git config user.name` / `user.email` (the identity the first commit will carry).
- Whether the human already has an empty remote URL to use.

## No remote

Commit locally and stop. Record `Remote: none yet` in `_system/IDENTITY.md`.

## Remote created by the human

Give this checklist and wait for the URL:

1. In your hosting service, create an **empty** repository named `<name>` with visibility `<visibility>`. Leave every "initialize with README / .gitignore / licence" option off.
2. Copy its clone URL (SSH or HTTPS) and reply with it.

For a bare repository on a server you control:

```bash
ssh <host> 'git init --bare <path>/<name>.git'
```

Then, in the vault:

```bash
git remote add origin <url>
git remote -v
```

Update `Remote:` in `_system/IDENTITY.md` and amend nothing: record it in a new commit (`chore(identity): record remote`).

## Hand the human

```
git push -u origin main
```
