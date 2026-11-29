# 99 - Source — archived originals and provenance

Everything in this folder is an **archive of material fetched from the two public course sources**.
It is the evidence base for the study app: the app never talks to these sites at runtime.

## What was captured

| Source | Origin | Captured |
|---|---|---|
| Lecture decks (12 chapters) | `https://wp.kntu.ac.ir/h.khanmirza/ds.html` | 12 PDF files, 12,658,650 bytes total, each verified to start with `%PDF-` and to have a distinct SHA-256 |
| Course page | same origin | `99 - Source/professor/ds.html` (saved copy) |
| Interactive handbook | `https://distributed-systems-1.vercel.app/` | 14 HTML documents (the landing page, 12 chapter pages and the course map) plus 44 static assets (`_next` chunks, styles, fonts, images) |

`manifest.json` records, for every file: the original URL, the local path, the byte length, the
SHA-256 hash, and the source-page sections that were detected inside it.

## How the app uses this archive

- `scripts/build-handbook.mjs` mirrors the archived handbook into `public/handbook/**`, rewriting
  only asset and route prefixes so it runs from a same-origin path. The bytes of the original
  documents are preserved; the copy is regenerated on every build.
- `scripts/sync-course.mjs` (with `--offline`) rebuilds `manifest.json` from these files without
  touching the network.
- `scripts/verify-course.mjs` re-checks the archive: 12 decks, 12 chapters + the map, hashes, and
  the presence of the interactive content that the app depends on.
- `npm run verify:sources` runs that check; `npm run check` includes it.

## Caveats

1. **Redistribution permission is unresolved.** Neither source page exposes a licence permitting
   redistribution (`manifest.json` → `publicationPermission: "pending"`,
   `publicationBlocked: true`). Treat this folder as a private, local study pack. Public deployment
   stays gated behind the `PUBLISH_ALLOWED` repository variable until that is settled.
2. **Chapter 1 uses the conventional file name.** The professor's page links `01_intro_new.pdf`,
   which currently returns 404; the archived deck is `01_intro.pdf` from the same directory. Both
   URLs are kept in the manifest (`deckUrl` = linked URL, `downloadedDeckUrl` = archived URL) so the
   fallback stays visible.
3. **The Moodle snapshot cannot confirm folder contents.** The saved course page exposes an
   OS-review folder but not its members, so the completeness of `../01 - OS Review/` is asserted
   only against the supplied snapshot, not against a live authenticated session.
4. **Page numbers are never inferred.** The topic → physical page links in `public/course.json`
   come from exact-text matches in the extracted PDF text; each one carries its provenance string.

## Files

| File | Contents |
|---|---|
| `manifest.json` | machine-readable provenance for every archived file (URLs, sizes, hashes, sections) |
| `course-manifest.csv` | the Moodle course snapshot audit (original filenames, cleaned paths, hashes, matching limitations) |
| `professor/` | the saved professor course page |
| `handbook/original/` | the original handbook HTML and assets, exactly as published |

## Re-capturing

```bash
npm run sync:sources            # re-download both sources (network required)
npm run sync:sources -- --offline   # rebuild the manifest from the local archive
npm run verify:sources          # verify the archive without changing it
```

`npm run sync:sources` overwrites the archive; run it only when you intend to refresh the material.
