# Profile — Courses and learning

For a vault built from courses, programmes or communities: video lessons, transcripts, materials, captured in bulk and organised as course → module → lesson.

**Procedure label:** `workflow`.

## Suggested types

| type | kinds | definition | evidence | body sections | typical relations |
|---|---|---|---|---|---|
| `course` | — | Map of one course: modules, capture scope, promoted knowledge | courses vault (10) | Summary · Modules · Capture Scope · Promoted Knowledge | `related_to` |
| `module` | — | Map of one module listing its lessons in order | courses vault (103) | Summary · Lessons | `part_of` course, `preceded_by` module |
| `lesson` | — | One class or chapter distilled; the atomic learning unit | courses vault (2,700) | Summary · Key Points · Demonstrations · Materials | `part_of` module, `preceded_by` lesson, `derived_from` raw capture |

`course` and `module` are parents in a `part_of` chain, which is why they are types rather than `index` kinds. Base types this profile leans on: `concept` and `pattern` scoped per course, `reference` with kinds `cheatsheet`, `glossary`, `troubleshooting`, `entity` with kind `tool`.

## Defaults

- Turn on branch `scoped-subfolders` with `course` as the scope: `wiki/<type>/<course-slug>/`, a `course.slug` frontmatter field equal to the path segment, and `_cross-course` for synthesis.
- A lesson carries its own `source:` block and links its raw capture through `derived_from`. Do **not** write a twin `source` note per lesson: in the vault this profile is drawn from, twin notes were 88% of the vault and half of them repeated the lesson's summary. Write one `source` note per course or capture batch instead.
- Ordered series use `NNN-` prefixes (`003-module-name/007-lesson-name.md`).
- Consider branch `large-media` when lessons arrive as video.

## Create on first use only

`lab`, `exercise`, `assessment`, `prerequisite`, `outcome`: declared and never filled in a video-first vault. Suggest them only when the course material actually contains them.
