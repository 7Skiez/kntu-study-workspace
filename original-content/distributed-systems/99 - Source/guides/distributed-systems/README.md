# Study guide source notes

Hand-authored source notes for the native three-phase study guide. These files are the
**only** place guide prose is written; `public/study-guide.json` is generated from them by
`scripts/build-study-guide.mjs` (Task 2) and is never hand-edited.

## Authorship and status

- These notes are **assistant-authored study material derived from Professor Khanmirza's
  lecture slides** (`public/slides/*.pdf`, indexed in `public/slides/index.json`).
- They are **subject to human review** and must not ship to the visible interface before the
  content approval gate in `.superpowers/sdd/2026-11-22-native-study-guide/` is recorded.
- They must **never be presented as professor-authored prose**. The app attribution line is
  `Study guide derived from Professor Khanmirza's lecture slides.` — no wording in these files
  or in the UI may imply that the professor wrote, endorsed, or reviewed this text.
- The archived student handbook (`99 - Source/handbook/original/**`, `public/handbook/**`) is a
  separate source artifact. Nothing here is copied from it; handbook prose stays byte-identical
  and out of the visible guide.

## Files

| File | Content |
|---|---|
| `schema.json` | JSON Schema (draft 2020-12) for a chapter note document, plus `$defs/aliases` for `aliases.json`. |
| `<chapterId>.json` | One note file per chapter; `chapterId` and `number`/`title` must match `public/course.json`. |
| `aliases.json` | `"chapterId:oldHandbookSectionId"` → `"chapterId:nativeEntryId"`, only where a real native counterpart exists. |
| `README.md` | This file. |

Per chapter the schema requires:

- `examSprint.ideas` — 3–5 ideas, each with `id`, `title`, `text`, `examCue`, `evidence`
  (optional `distinction` for commonly confused concepts).
- `studySheet.topics` — 8–12 topics, each with `id`, `title`, `text`, `prompt`, `answer`,
  `evidence` (the self-check pair).
- `lectureMap.groups` — at least 3 groups, in the deck's actual order, each with `id`,
  `title`, `text`, `evidence`.

Entry `id`s are stable native anchors and are unique across all three modes within a chapter.

## Evidence rule

Every content item carries one or more evidence records:

```json
{ "page": 23, "phrase": "physically distributed across multiple computers" }
```

- `phrase` is exact indexed text copied from `public/slides/index.json` for that chapter's deck.
- The phrase must occur **exactly once** in the whole deck (page text whitespace-normalized),
  and `page` must be the page where it occurs.
- Page numbers are therefore never invented: they are endpoints of verified phrase matches.
  If a phrase is ambiguous or missing, fix the phrase — never the page number.

## Validation

From the project root (read-only against the index):

```text
node <temp>/opencode/sg/sg.mjs validate
```

checks chapter set/ids against `public/course.json`, mode minimums, required fields, id
uniqueness, alias targets, and every evidence record's uniqueness and page. Expected result:
`VALIDATION PASS` with zero missing, ambiguous, or mismatched evidence records.

## Mode intent

- **Exam sprint** — high-signal distinctions and exam cues, ~one screen per chapter.
- **Study sheet** — explanations plus hidden-until-activated self-checks.
- **Lecture map** — complete grouping of the professor's deck in deck order with verified
  page anchors.
