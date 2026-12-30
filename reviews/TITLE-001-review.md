# TITLE-001: imported title page (owner request OD-942)

| Field | Value |
|---|---|
| Session | A-TITLE-001 (`sessions/2026-12-30-A-TITLE-001.prompt.md`), fresh specification agent, ENV-A |
| Date | 30 Dec 2026 |
| Requirement source | OD-942: `inputs/user/2026-12-30 Owner request - Imported title page.md` (authoritative): "I think you should be able to add a custom title page into your score" and "You should be able to import a title page, and that replaces the one in the score." |
| Checked against | `CLEANROOM.md`; `DECISIONS.md` OD-942; `FEATURE_INVENTORY.md` (ENG title-page and frame rows ENG-020, ENG-055, ENG-068 to ENG-073, ENG-091, ENG-099; ENG-015, ENG-037, ENG-038, ENG-113; FIL export rows FIL-006, FIL-008, FIL-009, FIL-029, FIL-052, FIL-053); `ROADMAP.md` (M03, M04, M05, M08, §3); `architecture/ARCHITECTURE.md` (§5.7 rendering, ARCH-R-28, ARCH-R-61, §11, §12); SPEC-001 v0.6 (§5.13.8, SPEC-001-R-009, R-124, R-125); SPEC-010 v0.7 (§5.2.3, §5.4, §5.6, §5.13); SPEC-901 (G3, G9, §5.13 fuzzing) |
| Outputs | this review; rows ENG-115 to ENG-122 and FIL-054 to FIL-056 in `FEATURE_INVENTORY.md`; M03 and M08 changes in `ROADMAP.md`; SPEC-010 §5.13.5 (R-130 to R-133, INV-15, T-66 to T-69, C-29), additions only. All marked `(OD-942)`. |
| Sources not used | No web, no program source, no other notation program's behaviour recalled. Library names in §5 are given only as licence questions for the licensing review. |

## 0. Summary for the owner (plain language)

- **What you asked for:** you design a title page elsewhere (for example in a graphics or layout program) and import it. It then **replaces** Jubelle's own title page wherever the score is shown: on screen, in print, and in PDF and picture exports.
- **What was already planned:** M08 already builds Jubelle's own title pages: title, subtitle, composer and other text on the first page, aligned exactly (the alignment tools you approved), with a separate title page for each part, showing the instrument and doublings. None of that changes.
- **What your request adds:**
  - import a PDF page (the first page, or a page you pick), or a PNG, JPEG or SVG picture;
  - the full score gets it, and each part can get it too, a different file, or keep its own title page;
  - a PDF or SVG stays sharp in PDF export (vector, not turned into pixels);
  - if your page is a different size or shape from the score's paper, Jubelle fits it (or fills or centres it, your choice) and tells you. It never stretches or squashes it;
  - Jubelle's own title page and all your score information (title, composer and so on) are **kept**. "Remove imported title page" brings the original back in one step, and Undo works too;
  - the imported file is copied **into the score file**, so the score still works if you delete or move the original. The same file used for the score and all parts is stored once. Jubelle shows the original file name and the import date;
  - a file that is too large or broken is refused with a plain message, and your score is not changed. Anything "active" in a PDF or SVG (scripts, links, forms, attached files) is ignored and never runs;
  - MusicXML and MIDI exports don't change. They don't contain the picture, but they still carry the title, composer and other information.
- **Licensing:** showing PDF pages and keeping them sharp in export needs a PDF reading library, and SVG needs an SVG reader. These must be compatible with selling Jubelle as a closed product. That will be decided at the licensing review `[owner]`. If no suitable PDF library is approved, PNG, JPEG and SVG can still come first (question 1).
- **Effect on the plan:** this belongs in M08 (presentation), with small additions to the file format work (M03) so the file can hold imported pages from the start. No milestone moves and none changes size.
- **Four questions for you** are in §3, each with a recommended answer.

## 1. What is already planned

| Topic | Already in the documents | Where |
|---|---|---|
| Generated title pages | title frames on the first page with title, subtitle, composer, arranger and other text, using metadata tokens so that editing the score information updates every page | SPEC-001-R-009, R-124; FIL-029; ENG-091 |
| Alignment of title-page items | align and distribute, one undo step, positions only, part's title page separate from the score's, verified to a fraction of a millimetre | ENG-020, ENG-068 to ENG-073 (Impl-OV, owner-verified in current Jubelle) |
| Part title pages | instrument and doubling on each part's title page | ENG-099; M08 "Prepare parts" |
| Images in frames | image frames and image frame items referring to an image embedded in the score file by digest; PNG and JPEG, SVG and PDF graphics `[confirm]` (C-08) | SPEC-001-R-124; SPEC-010-R-103, R-104 |
| Safe image handling | operating-system image services only, limits checked before decoding, plain refusal message | SPEC-010-R-100, R-120 |
| Rendering and export | one display list feeds the screen, print, PDF, SVG and PNG; it already has an image primitive; PDF is vector with embedded font subsets | ARCH §5.7, ARCH-R-28, ARCH-R-61; ENG-015, ENG-037, ENG-113; SPEC-901 G3 `I` |
| Score information in interchange | title and other metadata exported to MusicXML and MIDI | FIL-006, FIL-008, FIL-029, FIL-052, FIL-053 |
| Milestone | "frames and title pages, with title alignment" | ROADMAP M08 |

## 2. What the request adds, and the gaps it exposes

| # | Addition | New row | Gap or dependency |
|---|---|---|---|
| A1 | Import a title page from a file: PDF (first or chosen page), PNG, JPEG, SVG | ENG-115 | PDF and SVG need a reader; SPEC-010-R-103 had left them `[confirm]` (C-08). Licensing §5 |
| A2 | Score and parts: per-part choice | ENG-116 | Q-TP-2 |
| A3 | Replaces the generated page on screen, in print, PDF, PNG and SVG page export, and the thumbnail | ENG-117 | none in the model; behaviour for SPEC-081 |
| A4 | Vector stays vector in PDF export (and in print and SVG where the output supports it) | ENG-118 | **the display list has no primitive for an embedded vector page**. SPEC-050 and SPEC-051 (M05) need an additive "embedded page" item; the coordinator should commission it before M08. A rasterised fallback would break the requirement |
| A5 | Page size and orientation mismatch: fit, fill, centre, with a warning, never distorted | ENG-119 | Q-TP-3 |
| A6 | Generated page and its data kept; one undo step to remove the import | ENG-120 | none: hiding is a layout setting; the frames stay |
| A7 | Score whose title is printed above the first system (no separate title page) | ENG-121 | Q-TP-4 |
| A8 | No scripts or active content | ENG-122 | specified for storage and reading in SPEC-010-R-132 |
| A9 | Embedded, deduplicated by content hash, source name and import date | FIL-054 | SPEC-010 already stores assets by SHA-256 (R-103, R-11); new R-130. **SPEC-001 has no object for the imported page yet** (see below) |
| A10 | Large or malformed files rejected safely | FIL-055 | SPEC-010-R-131, R-133; a fuzz target for SPEC-901-R-83's table (coordinator) |
| A11 | MusicXML and MIDI unaffected, title metadata still exported | FIL-056 | none: SPEC-012 and SPEC-013 export metadata, not pages |

**Model gap (for the coordinator).** SPEC-001-R-124 has image frame items but no record meaning "this layout's title page is replaced by this imported page". The behaviour needs one per layout: the asset digest, the format, the chosen PDF page, the fit mode, the source file name, the import date and a damaged flag. This session may change no specification except SPEC-010, so SPEC-010-R-130 states how the record is **written** and marks the member names provisional, `[confirm]` with the SPEC-001 revision. SPEC-001 is owner-approved (v0.5) with a v0.6 draft, so the record should be added as a small, additive SPEC-001 change with owner approval. It is a list of new fields, empty by default, of the kind approved in OD-936 and OD-938. It is not needed before the M03 format writer: no format is released before M22, so a new layout member added at M08 needs no migration. The asset rules are written now because they belong to the container and limits work of M03.

**Privacy note.** SPEC-001-R-220 deliberately never stores an import's source path or name. The owner asked for the source name here, so R-130 stores the **file name only** (never a folder path, satisfying SPEC-010-INV-03). Logs, crash reports and Report a Bug must treat it like a title, which ARCH-R-42 already removes.

## 3. Questions for the owner

| ID | Question | Recommended answer |
|---|---|---|
| **Q-TP-1** | Which file types at first? | **PDF (first page or a chosen page), PNG, JPEG and SVG**, all in M08. If the licensing review approves no PDF library in time, release PNG, JPEG and SVG first and add PDF when one is approved. A PDF is never quietly turned into a picture. |
| **Q-TP-2** | Do parts get the imported page too? | **Each part chooses**: in the import dialog, tick "Full score" (ticked) and any parts (none ticked at first, with Select all). A ticked part shows the same page, and a part can instead get its own file or keep its generated title page (with instrument and doublings, ENG-099). The full score and parts stay separate, as you approved for alignment (ENG-073). |
| **Q-TP-3** | If the imported page is a different size or shape from the paper, what is the default? | **Fit**: the whole page is shown as large as possible, centred, with white margins, plus a warning naming both sizes. Fill (crops edges, with a warning that says so) and Centre at original size are offered. Nothing is ever stretched. |
| **Q-TP-4** | Many scores have no separate title page: the title sits above the first system. What should an import do there? | **The imported page becomes a new page 1, the music starts on the next page, and the title block above the first system is hidden** (kept, and restored by removing the import). A tick box "Also keep the title above the music" is offered. |

## 4. Smaller points decided here or left `[confirm]`

- The imported page shows **no** Jubelle header, footer or page number. It counts as page 1 for numbering, as a printed cover page does `[confirm]` (SPEC-081).
- Two-sided layouts: the music follows the imported page by the same rule as a generated title page `[confirm]` (SPEC-081).
- A PDF that uses fonts not embedded in it: warn, and draw with a substitute only on screen. PDF export keeps the page's own font references `[confirm]` (depends on the PDF library).
- SVG text drawn with fonts installed on the computer: warn ("Convert text to outlines in your design program for an exact result").
- Colour: CMYK and colour-profile handling of imported PDFs follows whatever SPEC-051 settles for export `[confirm]`.
- Video export (PLY-101, PLY-103): whether the imported page appears as the first video page `[confirm]` (SPEC-053). Recommended: yes, as the existing generated first page does.
- Writing over Jubelle text on top of the imported page is **not** included. The owner said "replaces". It can be added later if wanted.

## 5. Licensing notes `[owner]` (for the licensing review; not legal conclusions)

- Any **PDF rendering library**, **SVG reader** or **image decoder** used for this must have a licence compatible with **proprietary (closed-source) distribution**, be recorded in `DEPENDENCIES.md` under the conservative policy (D-005) before use, and appear in `THIRD_PARTY_NOTICES` (ARCH-R-45; COM-013, COM-049). **Decided at the licensing review.**
- GPL and AGPL code is excluded by policy (ARCH §12). PDF libraries offered only under the GPL or AGPL, or only under a paid commercial licence, therefore need the owner's decision or are ruled out. Candidates are to be identified and their licence files checked at the pinned version by the licensing review, not here.
- Raster images: SPEC-010-R-120 already requires the operating system's image services (no third-party codec). The same rule is applied to imported PNG and JPEG pages.
- SVG: Skia, the recommended rendering engine (BSD, D-31), has an optional SVG module `[confirm]` (whether it is in the pinned build and covered by D-31). QtSvg is LGPL (ARCH §12.3) and belongs to the interface layer, not the engine.
- Bundled code inside a PDF or SVG library (font engines, decompressors, image codecs) needs its own register rows (ARCH §12.8, transitive dependencies).
- **Content licences:** fonts and artwork in a user's imported page are the user's responsibility. Jubelle copies them into the score and its exports unchanged and never extracts fonts from them for other use.

## 6. Hand-over

- **To the coordinator:** commission (1) the SPEC-001 additive record (§2), with owner approval; (2) the SPEC-050/051 "embedded page" display-list item (A4); (3) a SPEC-901-R-83 fuzz-target row for imported title-page files (SPEC-010 T-67); (4) SPEC-081 (M08) to carry the behaviour of ENG-115 to ENG-122.
- **Inventory:** 11 rows added (ENG-115 to ENG-122, FIL-054 to FIL-056), all category 5, target M08 (storage M03; interface M13, M15).


## Owner answers (30 Dec 2026, OD-943)
- Q-TP-1: PDF, PNG, JPEG, SVG (recommended).
- Q-TP-2: **Full score only**: parts keep their generated title pages; no per-part import. ENG rows for parts are to read accordingly.
- Q-TP-3: Fit and centre with a warning (recommended).
- Q-TP-4: imported page becomes page 1 (recommended).
