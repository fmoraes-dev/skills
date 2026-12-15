# Branch — submodule

**Recommend when** the vault will be nested inside a parent repository (a collection of vaults, a monorepo), or will embed external repositories as raw resources.

## As a child of a parent repository

1. Create the vault as its own repository with its own remote first (Step 7).
2. In the parent: `git submodule add <vault-remote-url> <path>`, then commit the parent with `chore(<vault-slug>): add vault as submodule`.
3. Add to `_system/IDENTITY.md` under Repository: `Parent: <parent repo> at <path>; every vault commit that should be visible in the parent is followed by a parent commit advancing the pointer`.

## Embedding external repositories

Under `raw/resources/<name>/` via `git submodule add`. They are captured material: read, never edited. Record each in the ingestion table if branch `ingestion` is on.

## Caution

Submodules need `git clone --recurse-submodules` and break naive copy tools. Prefer plain directories unless the parent genuinely needs to pin versions.
