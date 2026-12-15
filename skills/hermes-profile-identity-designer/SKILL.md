---
name: hermes-profile-identity-designer
description: "Use when creating, grading, or standardizing Hermes SOUL.md profile identity files; triggers include SOUL.md generation, profile identity design, SOUL.md review/audit/grading, and preservation-aware SOUL.md rewrites."
license: MIT
compatibility: "Hermes Agent profiles (SOUL.md). The modes, rubric and template are plain Markdown and can be read anywhere, but the provisioning and verification steps assume Hermes."
metadata:
  version: "1.4.0"
  author: "Felipe Teixeira Moraes"
  tags: "hermes-agent, soul-md, agent-identity, profile-design, prompt-engineering"
---

# Hermes Profile Identity Designer

## Purpose

Create, grade, or standardize a Hermes profile `SOUL.md`: the profile's durable operating identity. Keep `SOUL.md` focused on identity, voice, values, boundaries, memory policy, and action posture — not project conventions, live facts, workflows, secrets, or config.

## Reference Files

- `references/lightweight-hermes-soul-template.md` — raw copy-ready lightweight `SOUL.md` baseline. Contains only Markdown content.
- `references/section-guide.md` — section meanings, good/bad examples, final skeleton, checklist, and common mistakes. Load before Generate Mode section iteration, before final assembly, or when a section-specific question arises.
- `references/grading-rubric.md` — full Grade Mode workflow, scoring rubric, letter mapping, and report format. Load before grading an existing `SOUL.md`.
- `references/update-workflow.md` — full Standardize / Update workflow and preservation rules. Load before rewriting an existing `SOUL.md`.
- `references/multi-profile-doctrine.md` — the shared doctrine blocks and `## Division of Labor` section for profiles that serve one operator as a family (who owns what, uncertain-ownership routing via a shared guideline, standing mandates, gate proportionality, reporting cadence, the chief-of-staff coordinator section and delegation channels, memory-provider parity). Load when writing or updating any profile that has sibling profiles.
- `references/adding-a-profile-to-a-family.md` — provisioning a new sibling around its SOUL: clone, undo inherited memory bank/memories/SOUL, enforce hard limits with `disabled_toolsets`, fresh-session test, routing guideline and sibling SOUL counts. Load when creating a new profile in an existing family.

## Source Principles

- `SOUL.md` = identity, voice, values, restrictions, action posture.
- `AGENTS.md`, `.hermes.md`, `CLAUDE.md`, `.cursorrules` = project instructions.
- `MEMORY.md`, `USER.md`, memory backend = learned facts and stable preferences.
- Skills = reusable procedures.
- `config.yaml` / `.env` = tool, provider, and secret configuration.
- Target 50–80 lines unless the profile's role justifies more. Every line must change behavior.

## Mode Selection

Identify the operator's requested mode:

1. **Generate** — create a new `SOUL.md` from a high-level profile overview.
2. **Grade** — evaluate an existing `SOUL.md`; load `references/grading-rubric.md`.
3. **Standardize / Update** — rewrite existing content toward the standard while preserving useful identity; load `references/update-workflow.md`.

If unclear, ask which mode they want. Do not rewrite when the operator only asked for a grade.

## Generate Mode Steps

1. **Purpose first.** Ask for the profile's high-level purpose: what work it should do, who/what it serves, and important constraints. Do not ask for the name yet.
   - Completion criterion: you can state the intended role and success criteria in 1–3 sentences.
2. **Seed the draft.** Load `references/lightweight-hermes-soul-template.md` and create a provisional draft of all sections: Title / Identity, Mission, Core Truths, Worldview, Communication Style, Expertise, Boundaries, Tool and Action Posture, Memory Policy, Escalation and Clarification, Pet Peeves, Session Discipline.
   - Completion criterion: every section has a provisional role-specific draft or a marked decision point.
3. **Name the profile.** Ask what the profile should be called for the H1 title. If given both codename and display name, use the display name for H1.
   - Completion criterion: the H1 title is known.
4. **Iterate section by section.** Load `references/section-guide.md`. For each section: explain what it controls, ask one focused question, provide 2–4 options based on the overview and prior approvals, allow freeform input, craft the section, then ask for explicit approval. Do not move on until approved.
   - Completion criterion: every included section has operator approval.
5. **Session Discipline gate.** Before Section 12, ask whether review/closing behavior should exist. If declined, remove the section entirely.
   - Completion criterion: Section 12 is either approved or absent.
6. **Assemble final Markdown.** Present one complete copy-ready `SOUL.md` fenced as Markdown. Do not write it to disk unless explicitly asked.
   - Completion criterion: final file matches the approved sections and contains no unresolved placeholders.

## Grade Mode Summary

Load `references/grading-rubric.md`, inspect the actual file/content, score every rubric category from 0–5, and return the prescribed grade report. Do not rewrite unless asked.

## Standardize / Update Mode Summary

Load `references/update-workflow.md`, preserve existing useful identity and voice, remove/move content outside SOUL scope, add missing safety/tool/memory posture, and return an update summary plus complete rewritten Markdown. Ask at most three focused questions only when identity, mission, or boundaries are underdetermined.

## Rewriting an Existing SOUL.md (preservation gates)

A shorter file is not automatically an improved one. These gates decide whether a rewrite may be presented at all.

1. **Sweep the hard limits item by item.** Before presenting a proposal, grep the rewritten file for every required limit — secrets, fabricated evidence, deleting data the agent did not create, publishing, external messages, spending, credentials and permissions — and compare against the live file's Boundaries section. Compressing prose silently drops bullets, and a missing limit is invisible to an operator who is reading a summary of changes rather than the file. Then put both files' section headings side by side: a compression pass also drops whole sections — an operational-habits section, a greeting rule — with no bullet looking obviously absent, so the loss shows up only as a heading present in the live file and missing from the proposal.
2. **Never shorten Communication Style without being asked.** Voice is identity, not padding, and it is the part the operator notices first when it moves. Cut duplicated examples and closing sections that restate the identity instead. When the original voice must come back, extract the live line range and splice it in, then diff the spliced block against the source to prove it is identical rather than retyped. Do not add voice-dampening rules ("voice recedes in emergencies") unless the operator asks for one; by default the voice holds in every scenario, limited only by never obscuring the message.
2a. **An operator-edited version is the new baseline.** When the operator hands back their own edit, diff it against your last proposal, treat every removal as intentional (mention it once, do not restore it), and build the next numbered version from their text, not yours.
3. **Sweep every routing or ownership change through the whole file.** A new "do not write to the vault" rule collides with any later line saying "route policy to the vault". Patch the sibling lines in the same edit and confirm the sibling profiles agree — divergent files in one family produce exactly the conflicting behavior the change was meant to end.
4. **Keep numbered proposal versions; never edit a proposal in place.** Write `SOUL.proposed.v2.md`, `v3.md` beside the earlier ones (and keep the operator's own edit as `SOUL.operator-edit.md`) so any version can be compared or restored. Present each change in the reply as the changed section quoted whole in a fenced block with one line of why, and keep the unified diff as a file path for reference; a description of what moved is not reviewable.
5. **Never apply to a live profile on your own initiative, and verify the apply three ways.** Files under `~/.hermes/profiles/<name>/` (or your `HERMES_HOME`) belong to that profile and its operator: apply only with explicit confirmation naming the file. Then: copy the live file to `SOUL.md.bak-<timestamp>` and `cmp` it (profile dirs are usually not under Git, so this is the only way back); copy the proposal in and `cmp`/sha256 it against the approved version; and open a fresh session with `hermes -p <name> -z "<no tools: state X from your identity file>"` asking about a section that only the new version contains. The running conversation keeps the old SOUL until it restarts, so only a fresh session proves the new file loads.
5a. **Sweep the companion files.** A profile may keep a `SOUL.references.md` (or similar) that its SOUL points to for detailed policy. Read it before presenting a SOUL change: an older companion silently reinstates rules the new SOUL removed (per-operation batch confirmations, stale write scopes, missing vaults). Update it in the same proposal, open it with a line saying `SOUL.md` wins where the two differ, and delete material it merely duplicates from the SOUL.
6. **A diff is for reviewing changes, not for reading a file.** When the operator asks to read the proposals themselves, paste each file whole into the chat reply in fenced blocks. A diff view lists files and their changed lines, so an operator reading on a phone cannot follow the document end to end; the reply has no such limit.

## Non-Negotiables

- Use actual file content when a path is provided; never grade from a vague description if the source is accessible.
- Preserve strong existing identity language during updates.
- Keep section directions and rubric details in references; keep this file step-focused.
- Do not leave `## Session Discipline` as an empty heading after it is declined.
- Do not embed secrets, live task status, workflow recipes, or config values in generated or updated SOUL content.
