# Adding a Profile to an Existing Family

Provisioning steps that surround the SOUL when a new sibling joins a multi-profile family. Do them in this order; each step names what goes wrong if skipped.

## 1. Design before scaffolding

- If a sibling handles research or design, brief it for design input (operating model, data access, hard limits, name candidates) before writing anything. Pass the operator's words verbatim, and record which sibling owns what in the brief (e.g. "the new profile owns drafting; the research profile is a content source"), because the designer otherwise assigns roles to itself.
- Name: offer 3-5 candidates in the family's naming style with a one-line meaning each; the operator picks. Record rejected names so they are not re-proposed.
- If the family keeps shared notes, record the design report and the operator's decisions there before building.

## 2. Create the profile by cloning the closest sibling

```bash
hermes profile create <name> --clone-from <sibling> --description "<display>: <role>"
```

- `--no-skills` is refused together with `--clone-from`; clone, then narrow `skills.external_dirs` afterwards.
- Messaging channels are deliberately not cloned (bot tokens would collide). The new profile has no bot until step 6.

## 3. Undo what the clone inherited (before anyone chats with it)

- **Memory provider bank:** the clone copies `hindsight/config.json` with the sibling's `bank_id`, tags, `retain_source` and assistant prefix. Rewrite them to the new name, or the new profile reads and writes the sibling's memory.
- **Native memory:** `memories/MEMORY.md` and `USER.md` are the sibling's. Replace them with a few compact facts relevant to the new role.
- **SOUL.md:** it is a byte copy of the sibling's (`cmp` to confirm). Write the new identity as `SOUL.proposed.v1.md`, then `cp` it over `SOUL.md` and `cmp` (the file tool refuses to overwrite a file it has not fully read).
- **profile.yaml:** add `display_name`.
- **Skills dirs:** drop external skill dirs that belong to the sibling's domain (e.g. a personal vault's skills) via `hermes -p <name> config set skills.external_dirs '[...]'`.

## 4. Enforce hard limits in config, not only prose

When a hard limit says "never drive a browser" (or similar), also set `hermes -p <name> config set agent.disabled_toolsets '["browser","computer_use"]'`. A config gate cannot be talked around; a SOUL line can. Back up `config.yaml` first.

## 5. Workspace and verification

- Create the role's workspace folders (inbox, logs, reports, drafts) under the profile's `workspace/`.
- Fresh-session test: `hermes -p <name> -z "No tools. From your identity file: name and acronym, <a role rule>, your memory bank, hard limit 1, and whether you have a browser tool."` This proves SOUL, memory bank and toolset gate in one call.

## 6. Wire it into the family

- Add a row to the shared routing guideline (owner column and vault write-access column) and a change-log line; commit.
- Sibling SOULs that say "one of three profiles" go stale. With operator approval, patch only the count and add one ownership bullet per sibling (back up each, then a fresh-session check on each). The routing guideline keeps them correct meanwhile.
- Messaging bot for the new profile: create a separate bot account on your messaging platform, never reuse a sibling's token. Restarting a gateway that spawned board workers kills them; wait for them to finish first.
