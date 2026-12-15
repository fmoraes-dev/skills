# Branch — large media

**Recommend when** captures include video, audio, installers or any file over about 50 MB, or the vault will be cloned over slow links. Two of four measured vaults committed large media with no policy and carry it in history permanently.

## Decide in the round

Where large files live: **local only** (ignored by git, recorded by checksum; default), **Git LFS** (only if the host supports it and the human wants it), or **external storage** (path or URL recorded in a manifest).

## Adds

- A managed block in `.gitignore`:

```gitignore
# --- large media (branch: large-media) ---
*.mp4
*.mov
*.mkv
*.webm
*.m4a
*.wav
*.iso
*.dmg
*.exe
# --- end large media ---
```

- `_system/external-assets/manifest.json`: one entry per file kept out of git, with `path`, `sha256`, `bytes`, `source_url` (when known) and `captured`.
- A `## Git scope for raw` section in `vault-editing.md`:

```markdown
## Git scope for raw

Large media listed in the `.gitignore` large-media block stay on disk only. Each one has an entry in `_system/external-assets/manifest.json` with its SHA-256; the capture note links the file by vault-relative path. Never commit a file over 50 MB; removing one from history later is a destructive operation.
```

- For Git LFS instead: `git lfs track` patterns in `.gitattributes`, and the `.gitignore` block omitted. Verify the remote accepts LFS before the first push.
- Transcripts of audio and video are text and are committed with their capture.
