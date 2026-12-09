# Review R15 of SPEC-031 (music fonts, SMuFL and text), v0.1 Draft

| Field | Value |
|---|---|
| Specification | `specs/SPEC-031-music-fonts-smufl-text.md`, v0.1 (Draft, 8 Dec 2026) |
| Reviewer | session R15 (fresh agent, not the author), `sessions/2026-12-08-R15-review-SPEC-031.prompt.md` |
| Date | 8–9 Dec 2026 |
| Read | the commissioning prompt `sessions/2026-12-08-A-SPEC-031-music-fonts-smufl-text.prompt.md`; `CLEANROOM.md`; all of `inputs/` (owner files and `inputs/screened/feature-brief.md` §B, §C, §X, §AB, §Y); `FEATURE_INVENTORY.md`; `architecture/ARCHITECTURE.md`; `ROADMAP.md` (M05, catalogue); `DECISIONS.md` (DN-07, DN-24, D-005, D-009); `DEPENDENCIES.md`; `LEGAL_RISKS.md` (LR-06, LR-07, LR-09); SPEC-000; for interfaces SPEC-001 v0.4, SPEC-002, SPEC-010, SPEC-012, SPEC-900, SPEC-901 (the requirements SPEC-031 cites), and SPEC-050 v0.1 (Draft, under review R14: §5.1, §5.2, §5.10.3, §10.2) |
| Web | One fetch of the SMuFL specification was attempted; nobody was available to approve it, so no web source was read. Every standards statement below is from the reviewer's knowledge of the public standards, and the reviewer says how confident it is in each (§2). |
| Result | **0 Blocker, 8 Major, 17 Minor.** All 8 Major findings applied to SPEC-031 (now v0.2). Status set to **Reviewed (agent)**. |

## 1. Overall assessment

The draft is thorough, well reasoned and clean-room-clean. It covers every bullet of the commissioning prompt. It keeps every font, licence and library choice with the owner. Its main design ideas are sound:
- symbols are looked up by name, not by code point;
- fonts are validated once and cached by content hash;
- layout uses unhinted metrics in integer font units, with exact conversion and one rounding;
- the operating system's font fallback is never used;
- fallback is display-only, and stored references are never rewritten.

The Major findings are of four kinds:
- **two correctness errors that would have failed every real font:** the staff-height scale check (F-01) and the "every localised name must match" rule (F-04);
- **interface disagreements with SPEC-050:** the glyph scale (one rounding) in F-02, and the reverse lookup and outline provider in F-08;
- **a gap that bears on an owner-reported bug:** the size of music symbols in text, and the swing marking drawn too small (BUG-014), in F-03;
- **three points on provenance, outlines and DN-24:** F-05 to F-07.

## 2. SMuFL, OpenType and Unicode facts (C-031-01): what the reviewer is confident of

The author could not read the SMuFL specification and marked its structure `[confirm]`. The reviewer could not read it either (no fetch was approved). This is the reviewer's own assessment, from its knowledge of the published SMuFL 1.4, the OpenType specification and the Unicode Standard.

**Confident (the spec is correct; the `[confirm]` can be relaxed to "re-check at pinning"):**
- **Em convention.** 1 em = the height of the five-line staff = 4 staff spaces. Glyphs are registered with their origin at the left end of the baseline. Noteheads are centred on the baseline. Metadata values are in staff spaces, with y upwards.
- **Code points.** The recommended range is in the Private Use Area, U+E000–U+F3FF. Optional glyphs of a particular font are at U+F400–U+F8FF and are font-specific. Some glyphs also have an alternate code point in the Unicode Musical Symbols block. In `glyphnames.json`, a glyph has `codepoint`, optional `alternateCodepoint`, and `description`. `classes.json` and `ranges.json` exist as described.
- **Top-level keys** of the font-specific metadata: `fontName`, `fontVersion`, `engravingDefaults`, `glyphAdvanceWidths`, `glyphBBoxes` (`bBoxNE`, `bBoxSW`), `glyphsWithAlternates` (`alternates`: list of `codepoint` and `name`), `glyphsWithAnchors`, `ligatures` (`codepoint`, `componentGlyphs`, `description`), `optionalGlyphs` (`codepoint`, `classes`), `sets` (per `ssNN`: `type`, `description`, `glyphs` with `codepoint`, `name`, `alternateFor`, `description`).
- **Code points as strings.** In the metadata files, code points are written as strings of the form `"U+E0A4"`, not as numbers. The draft did not say this; see F-15.
- **Anchor names** as listed in R-18 item 5. These are the stem anchors (including the split-stem anchors), `nominalWidth`, `numeralTop`/`numeralBottom`, the four `cutOut*` anchors, the four `graceNoteSlash*` anchors, `repeatOffset`, `noteheadOrigin` and `opticalCenter`.
- **`engravingDefaults` keys** as listed in Appendix A, including `textFontFamily`. One exception: whether `hBarThickness` arrived in 1.4 or earlier is not certain; it is harmless, because unknown keys are ignored.
- **Glyph names used in §5.14:**
  - `brassJazzTurn` (the jazz turn, NOT-081);
  - `lyricsElision`, `lyricsElisionNarrow`, `lyricsElisionWide`;
  - the "Metronome marks" range: `metNoteQuarterUp` and similar, `metAugmentationDot`;
  - the "Beamed groups of notes" range for text: `textBlackNoteShortStem`, `textCont8thBeamShortStem`, `textTuplet3ShortStem` and similar;
  - the `csym*` chord-symbol glyphs: `csymDiminished`, `csymHalfDiminished`, `csymAugmented`, `csymMajorSeventh`, `csymMinor`, accidentals;
  - the dynamics combination glyphs.
- **OpenType facts:**
  - `fsType` values: 0 installable; 0x0002 restricted; 0x0004 preview and print; 0x0008 editable; bit 8 no subsetting; bit 9 bitmap only. When more than one of bits 1–3 is set, the least restrictive applies.
  - `fsSelection` bit 7 is USE_TYPO_METRICS.
  - Name IDs 0, 1, 2, 4, 5, 6, 13, 14, 16, 17 have the meanings used in R-03 and R-49.
  - `unitsPerEm` lies in 16…16 384.
  - `fvar` axis values are 16.16 fixed point.
- **Unicode facts:**
  - UAX #9: rules P1, P2/P3, N0 (paired brackets), isolates, L2.
  - U+FFFC is bidi class ON and line-break class CB.
  - UAX #14: NBSP and U+202F are GL; SOFT HYPHEN is BA.
  - The conformance files are named `BidiTest.txt`, `BidiCharacterTest.txt`, `LineBreakTest.txt` and `GraphemeBreakTest.txt` (the last two in the UCD's `auxiliary/` folder).
- **Libraries:**
  - HarfBuzz does no bidi and no line breaking, so a separate library is needed (R-125 is right).
  - HarfBuzz ships its own Unicode property functions and a subsetter.
  - FreeType's `FT_LOAD_NO_HINTING` and `FT_LOAD_NO_SCALE` exist.
  - SheenBidi is Apache-2.0, libunibreak is zlib, libgrapheme is ISC, FriBidi is LGPL-2.1.

**Still `[confirm]` (keep the markers):**
- The **exact metadata folder paths and file naming** for installed fonts. To the reviewer's knowledge these are:
  - Windows: `%COMMONPROGRAMFILES%\SMuFL\Fonts\<name>\<name>.json` (all users) and `%LOCALAPPDATA%\SMuFL\Fonts\…` (per user);
  - macOS: `/Library/Application Support/SMuFL/Fonts/…` and `~/Library/Application Support/SMuFL/Fonts/…`.

  The reviewer is *not* sure whether the folder and file names are the family name as written or in lower case. The applied text of R-15 now matches folder entries by R-09 instead of building a path, so either convention works (F-16).
- The **set `type` strings** (`opticalVariantsSmall`, `flagsShort`, `flagsStraight`, `timeSigsLarge`, `noteheadsLarge`, to the reviewer's knowledge).
- How **music text fonts** (Bravura Text and similar) are scaled and positioned under the "text-based applications" section: the default vertical position, and the staff-position control characters. R-77 and the new R-127 keep this `[confirm]`.
- Whether `fontVersion` is a number or a string in each font. The reader must accept both (F-15).
- The **current SMuFL and Unicode versions.** Unicode 17.0 was published in September 2025, so "Unicode 16.0" in §2 is out of date (F-21). Whether a SMuFL version after 1.4 has been published is not known to the reviewer.

## 3. Findings

Severity: **Blocker** (prevents "Reviewed (agent)"), **Major** (must be fixed before Reviewed; applied by this review), **Minor** (recommended; left to the author, or to the named document).

### 3.1 Major findings (all applied)

**F-01 (Major) — R-41 item 1: the staff-height check would reject every real font, including the reference font.**
- *Location:* R-41 item 1.
- *Problem:* The check measures the outline box height of `staff5Lines` and expects 4 sp ± 0.05 sp. But the box runs from the bottom edge of the bottom line to the top edge of the top line, so its height is 4 sp **plus one line thickness**. In typical fonts the line is about 0.1–0.15 sp thick, which already exceeds the tolerance. Every conforming font would be rejected as "not drawn at the standard size". Through R-43, the build would then fail for every bundled font. Separately, the notehead check is fine.
- *Fix (applied):* Item 1 now measures the **distance between the centre lines** of the outer staff lines. That is the `staff5Lines` box height minus the `staff1Line` box height (one line's thickness), or, if `staff1Line` is absent, minus the font's `staffLineThickness`. It must equal 4 sp within 0.05 sp, and the measured line thickness must lie in (0, 0.3] sp. When `staff5Lines` is absent, the check uses the notehead bound alone and lists the omission.

**F-02 (Major) — Glyph scale: SPEC-031, SPEC-050 and SPEC-901 describe it three different ways, which breaks "one rounding".**
- *Location:* R-76, R-98, R-99, R-100; SPEC-050-R-06 and R-11; SPEC-901-R-54.
- *Problem:* The three documents describe the glyph scale differently:
  - SPEC-031 converts metrics with the **exact** size factor *f*: q = round(v × 4096 f / upem).
  - SPEC-050-R-06 stores each glyph run's em size as the **integer** round(4096 × f) quanta, and draws the outline scaled by that integer.
  - SPEC-901-R-54 dumps a "scale (rational)", and R-76 claims the display list records "a single rational".

  So the box used by layout and the ink drawn come from two different scales. The relative error is up to 0.5/4096. For a 64 sp glyph that is about 8 q, close to the 1/100 sp (≈ 10 q) tolerance of G4g. It is also a second rounding of the same quantity, which SPEC-002-R-119 forbids.

  Two smaller disagreements in the same chain:
  - R-101 only says music glyphs SHOULD be rasterised unhinted, and allows hinting of score text on screen. SPEC-050-R-102 requires no hinting (MUST) for music *and* printed text runs.
  - R-104 offers outlines only in quanta. SPEC-050 needs them in font units, to scale by the em size.
- *Fix (applied):*
  - New **R-126 "One scale per glyph run"**. The **em size in quanta**, E, is computed once per (face, size): round(4096 × f) for music glyphs (SPEC-050-R-06), and round(S × 1024 / D) for text. E is the only scale used both for metrics and for drawing. Every font-unit value converts as q(v) = round(v × E / upem). Metadata values in sp convert as round(m × E / 4).
  - R-98 and R-99 now refer to R-126.
  - R-76 now says the display list records the scale as the integer E with the face's upem. The rational E/upem is what G3 dumps as "scale", which keeps SPEC-901-R-54 consistent.
  - R-101: unhinted rasterisation is now a **MUST** for music glyphs and for printed score text, in line with SPEC-050-R-102. Interface text on annotation layers is left to SPEC-050 and SPEC-091.
  - New R-129 gives the outline provider in font units (see F-08).
  - **SPEC-050 (R14) should confirm** that R-06's em size is computed exactly as R-126 states.

**F-03 (Major) — Size of music symbols in text is undefined; BUG-014 / PLY-085 (swing marking too small) is not covered.**
- *Location:* R-77, R-82; header "Inventory items covered"; Appendix C.
- *Problem:* R-78 gives a size rule only when a *music* font is used in text. R-77, the preferred path through a music text font, says the symbols are placed "at text size by its own design" and gives **no size rule**: no point size, and no relation to the run's size or to R-74's "music symbol scale".

  The inventory records the swing marking drawn too small in current Jubelle (BUG-014, PLY-085 "Swing marking drawn at metronome-mark size"). That is exactly a size-rule defect of this kind, and neither item is cited. R-82 says "the same size as a tempo mark" but does not say which size (the tempo text's point size, or the metronome equation's size).
- *Fix (applied):*
  - New **R-127**: a music-symbol run drawn with a music text font is set at the run's resolved point size × the style's music symbol scale (default 1.0, `[confirm]` by the owner's symbol-sheet check), with no other scaling, and positioned by the font's own design.
  - R-82 now says the swing equation takes the point size of the **tempo-text style** (the text part of the tempo mark), not the metronome equation's size. If the score has no tempo mark, it takes the tempo-text style's size.
  - BUG-014 and PLY-085 were added to the covered items and to Appendix C. T-031-18 was extended: the swing equation's black notehead height equals that of a tempo mark's beat-unit note at the same style, within 1 q.

**F-04 (Major) — R-09 requires every localised family name to match.**
- *Location:* R-09.
- *Problem:* "Every localised family name of a face MUST match" means that a face with an English and a Japanese family name could never match a reference to either name. Common CJK and other fonts would show as **missing** on open (false missing-font notices, wrong stand-ins), which contradicts ENG-104's intent.
- *Fix (applied):* A reference matches a face when its normalised family name equals **any** of the face's normalised family names (name IDs 16 and 1, in every language). Ties go to R-57.

**F-05 (Major) — Gootville's provenance is not flagged, while Leland's and MScore's are.**
- *Location:* §5.8 candidate table, "Gootville" row; Q-031-03.
- *Problem:* To the reviewer's knowledge, Gootville is an adaptation of Simon Tatham's Gonville that was **made and distributed by the MuseScore project** `[confirm]`. If so, it falls under the same provenance question as Leland and MScore. It may even fall under `DEPENDENCIES.md` R-02 / policy 3 ("MuseScore-derived material of any kind") if its SMuFL metadata or glyph adaptations came from that project. The draft lists it as "candidate if the licence is on the pre-approved list", which could lead to bundling without the owner's decision.
- *Fix (applied):* The row is marked **owner-flagged**, with the provenance note. Q-031-03 now names Gootville. Taking Gonville itself from its author's release is noted as an alternative, `[confirm]` its licence.

**F-06 (Major) — Outline bounding boxes: the "exact in rationals" claim is wrong for cubic outlines, and control boxes clash with the metadata checks.**
- *Location:* R-32; R-41 item 2; QT-031-01; SPEC-050-R-36.
- *Problem:*
  - For CFF/CFF2 (cubic) outlines, the curve extrema are roots of a quadratic, which are generally irrational. A tight box therefore cannot be computed "exactly in rationals".
  - The draft's default, the **control box**, can be larger than the ink wherever a font has off-curve points beyond the curve's extremes.
  - R-41 item 2 then compares that control box with the metadata box (which font tools usually compute as the tight box) at 0.05 sp. This produces false "measurement file doesn't match" warnings, or replacements and rejections.
  - SPEC-901-R-58 compares the *ink* (a tight box) with the metadata. If layout uses a fallback control box, layout and ink differ.
- *Fix (applied):* R-32 now defines the **outline box** as the tight box of the unhinted outline:
  - for lines and quadratic segments: exact rationals;
  - for cubic segments: each derivative root is found by a deterministic integer bisection to 1/64 font unit. The resulting extreme is rounded **outward** to whole font units.

  This is the same rule on every platform, and conservative by at most 1 fu. R-41's comparisons use this box.

**F-07 (Major) — DN-24 (ICU) must stay open, and Skia's own text stack is not excluded.**
- *Location:* R-89, R-112, R-124, R-125.
- *Problem:*
  - R-89 states as a MUST "not ICU, DN-24", which reads as deciding DN-24 for shaping.
  - Separately, Skia (D-31) has its own text-layout and shaping modules, which can bring ICU in and use their own bidi and line breaking. The draft does not exclude them. If the implementation used them, they would introduce a second shaping path and possibly ICU, without an owner decision.
- *Fix (applied):*
  - R-89's wording now says: HarfBuzz's own Unicode functions are used **because they are pinned with HarfBuzz and give D1**. It says explicitly that this does not decide DN-24.
  - New **R-128**: Skia (if adopted) is used only to draw glyph outlines and paths supplied by this layer. Its text-layout, shaping and Unicode modules MUST NOT be used for score text, and MUST NOT be linked into the product unless the owner approves under DN-24. Q-031-13 notes this.

**F-08 (Major) — Interface to SPEC-050: reverse lookup for dumps, and an outline provider in font units, are missing.**
- *Location:* R-26, R-103, R-104; SPEC-050 C-050-01, R-11 items 1 and 8, R-102.
- *Problem:* SPEC-050 asks SPEC-031 for three things the draft does not provide:
  - (a) glyph index → SMuFL name, for G3 dumps and diagnostics (SPEC-050-R-11 item 8 does not store names per glyph). SPEC-031 only goes from name to index. One glyph index may be reachable from several code points (standard, alternate, optional), so the reverse mapping needs a fixed rule.
  - (b) outlines in **font units** with `unitsPerEm` and outline bounds, for back-ends that scale by the em size. R-104 gives outlines only in quanta.
  - (c) the font reference with the full variation instance. SPEC-050-R-11 item 1 carries only a *named* instance, while R-07 also allows explicit axis values.
- *Fix (applied):* New **R-129 "Services to the display list"**, providing:
  - (1) the outline of (face key, glyph index) in font units, with upem and the R-32 box;
  - (2) a deterministic reverse name lookup. The name of the lowest step of R-22 that maps to the glyph wins: set entry, ligature, optional, standard, alternate. Then the lowest code point, then the name in code-point order.
  - (3) the face key, including explicit axis values.

  The review asks SPEC-050 to carry explicit axis values in its font reference, or to restrict instances to named ones (§4).

### 3.2 Minor findings (not applied; recommended to the author or the named document)

**F-09 (Minor) — R-41 item 3: the aspect check needs an absolute floor.** For very thin glyphs (barlines about 0.16 sp wide), a 0.003 sp difference already exceeds 2 %. *Proposal:* ignore the ratio test when both width differences and both height differences are ≤ 0.01 sp.

**F-10 (Minor) — G4g and R-41 tolerances for bundled fonts.** R-41 accepts metadata/outline differences up to 0.05 sp with a warning. G4g (SPEC-901-R-58), which R-43 applies to bundled fonts, demands 0.01 sp against the metadata. *Proposal:* say in R-43 that, for bundled fonts, any box difference above 0.01 sp fails the build, and that R-41's thresholds apply to user fonts.

**F-11 (Minor) — Robustness: helper-process isolation covers only V0.** Shaping with a hostile font's `GSUB`/`GPOS` happens later, in the main process. *Proposal:*
- V0 in the helper process should also run HarfBuzz's table sanitiser and shape a fixed probe string.
- A per-piece shaping time limit should be stated (proposed 50 ms, `[confirm]`).
- R-122 should be a MUST for system fonts once ARCHITECTURE confirms helper processes (X-031-10).

**F-12 (Minor) — R-17 and SPEC-002-R-130.** R-17 attributes its numbers to SPEC-002-R-130. They are this spec's own values (SPEC-002 delegates the values). It also omits R-130(c), memory bounded by a multiple of the limits. *Proposal:* reword, and add "peak memory ≤ 8 × file size" `[confirm]`.

**F-13 (Minor) — Last-resolved records (R-116).**
- *Model field:* X-031-01 does not ask SPEC-001 for a field to hold them.
- *Canonical form:* SPEC-002-R-185 says "nothing else MAY be excluded", so X-031-03 is a required change to SPEC-002, not a confirmation.
- *Privacy:* the records disclose which fonts (with version and hash prefix) were installed on the saving computer. That is mild, because only fonts the score uses are recorded, but the owner should know.

*Proposal:* add the field to X-031-01, and mention the privacy point in the owner summary.

**F-14 (Minor) — Synthetic emboldening (R-71).** "Outline offset by 2 % of the em" needs a stated, integer-exact algorithm, or it will differ between libraries and versions. *Proposal:* name a deterministic outline-offset method on integer font units, or drop emboldening and allow only oblique.

**F-15 (Minor) — Metadata value formats (R-17, R-20).** Code points in the metadata are strings `"U+XXXX"`. `fontVersion` may be a number or a string. *Proposal:* parse code points by a strict pattern (`U+` followed by 4–6 hexadecimal digits), reject the value otherwise, and accept `fontVersion` in either form.

**F-16 (Minor) — SMuFL folder lookup on case-sensitive volumes.** The *applied* R-15 text already matches folder entries by R-09; this is noted only for the record. A macOS volume can be case-sensitive, so building the path from the family name would miss a folder spelled differently.

**F-17 (Minor) — R-57: bundled-only candidates.** If a family is bundled in Regular only and the user has the Bold installed, the bundled-first rule hides the installed Bold. *Proposal:* the candidates are bundled faces first; if the requested style is not met within distance 0, the system faces of the same family are added.

**F-18 (Minor) — Inventory coverage gaps.**
- NOT-016's "images" should be listed as a non-goal (drawing is SPEC-050, storage SPEC-010).
- NOT-024 (percussion noteheads) and NOT-025 (tablature digits, chord-diagram text) are touched by tier 2 but not cited.
- NOT-027 and BR §3's "custom notation symbols and palettes" (user-made symbols, which could need user glyph sources or images) are not addressed. This is probably `[owner]` scope for a later spec.
- APP-020 (scalable text) does not apply to score text.

**F-19 (Minor) — Finale fonts' availability.** MakeMusic discontinued Finale in 2024 (public announcement; `[confirm]` whether the Finale fonts remain downloadable from MakeMusic). This affects R-50's help text and the owner's F1 wish list (ENG-105). *Proposal:* add to Q-031-04.

**F-20 (Minor) — HarfBuzz's licence name.** `DEPENDENCIES.md` lists "Old MIT", while the pre-approved list says "MIT". The coordinator should record that "Old MIT" is treated as an MIT-family licence, or ask the owner (a `DEPENDENCIES.md` item).

**F-21 (Minor) — Versions of the standards cited.** §2 cites Unicode 16.0 and OpenType 1.9. Unicode 17.0 (Sept 2025) and OpenType 1.9.1 exist. *Proposal:* cite "the version pinned with the libraries" and state it in `DEPENDENCIES.md` at pinning.

**F-22 (Minor) — ARCHITECTURE §5.7 wording.** "All music and score text is shaped with HarfBuzz" conflicts with R-25 (music glyphs are not shaped). ARCHITECTURE should say "all score text".

**F-23 (Minor) — Q-031-05 bundles three questions** (right-to-left text, CJK, and the system-font fallback default). *Proposal:* split it so the owner can answer each.

**F-24 (Minor) — R-15 and R-50: the user's own metadata.** A user who has installed a font without its SMuFL file gets the "no measurement file" result. Help text should say where publishers put the file, with wording reviewed for trademarks (LR-09).

**F-25 (Minor) — P-031-07 vs R-45.** A score that uses a not-yet-checked system music font opens with a stand-in and is then re-laid out (up to 3 s later). *Proposal:* state in §7.2 that this is visible as one re-layout, and that the notice says "checking", as R-45 already does.

## 4. Checks by topic (summary)

1. **Completeness against the prompt.** Every bullet is covered: SMuFL lookup and metadata, fallback, validation, candidate fonts, user-installed and embedded fonts, the text model, shaping, bidi, line breaking, measurement, caching, determinism, storage and reporting, performance and tests.
   - Gaps: BUG-014 and PLY-085 (F-03, applied); NOT-016 images, NOT-024, NOT-025, NOT-027 and custom symbols (F-18, open).
2. **SMuFL, OpenType and Unicode.** See §2. There are no factual errors in the metadata structure the author gave from memory. The errors are in how the data is *used*: F-01, F-06 and F-15.
3. **The "squished symbols" guard.** After F-01, F-02 and F-06 the chain is sound end to end:
   - the data checks (R-41) work on tight outline boxes;
   - there is one uniform scale per run (R-76, R-126), shared with SPEC-050's em size;
   - each value is rounded once from exact rationals (R-100, R-126);
   - metrics are unhinted, and so is rasterisation of music and printed text (R-101, SPEC-050-R-102);
   - G4g measures the ink (SPEC-901-R-58).

   Open: F-09 and F-10 (thresholds).
4. **Fonts and licences.** The candidates and licences are stated with appropriate `[confirm]` markers. The Finale Maestro/Broadway conflict is correctly raised (C-031-04). The reviewer's knowledge also has them reported as released under the OFL, unverified.
   - Gootville is now flagged (F-05).
   - Embedding, subsetting and fsType rules are correct (R-66 to R-70).
   - The new libraries (SheenBidi, libunibreak, libgrapheme) are all on the pre-approved licence list, and are still left to the owner (Q-031-13). The Unicode data licence question is correctly raised (C-031-10).
   - **No font, library or licence is chosen for the owner.** The "proposal meanwhile" column of §10.1 follows DN-07's existing development default (Bravura).
5. **Missing fonts, determinism and robustness.**
   - The original names are kept, and the last-resolved records are kept for missing fonts (INV-01, INV-09).
   - There is one notice per document.
   - The deterministic path uses no OS fallback (R-92 uses a fixed per-script list; system fonts are marked under SPEC-002-R-128).
   - For hostile fonts there are limits, quarantine and fuzzing (R-121 to R-123, T-031-17). F-11 is open.
6. **Testability and performance.**
   - Every requirement maps to a test.
   - The performance targets are measurable and stated relative to SPEC-900's budgets; X-031-05 asks SPEC-900 to adopt them.
   - The generated test fonts (JT-SMUFL-1, JT-SQUISH, JT-FSTYPE) make the metric goldens `verified` rather than characterisation.
7. **Clean-room hygiene.** Passed. No other program's internal names, structures or code appear. Statements about current Jubelle, Dorico and MuseScore-published fonts are black-box or publisher facts and are labelled. Algorithms come from public sources (CSS Fonts 4 matching, UAX #9/#14/#24/#29, Knuth–Plass) or are designed afresh, with reasoning.

## 5. Changes requested in other documents (not edited by this review)

| Document | Request |
|---|---|
| SPEC-050 (R14) | compute the em size exactly as SPEC-031-R-126; carry explicit variation axis values in a glyph run's font reference, or accept named instances only (R-129 item 3); take outlines and reverse names from R-129 (X-031-11) |
| SPEC-901 | G4g: say that for bundled fonts the 0.01 sp criterion is a build gate (F-10); add the R-126 consistency check to the G3 scan |
| SPEC-002 | R-185: add last-resolved font records to the variable fields (X-031-03; a required change, F-13) |
| SPEC-001 | a field for last-resolved font records (F-13); the new style settings of X-031-01 |
| ARCHITECTURE | §5.7 wording (F-22); the font helper process (X-031-10) |
| DEPENDENCIES / LEGAL_RISKS | "Old MIT" as MIT-family (F-20); Gootville provenance row (F-05); Unicode data licence (C-031-10); Finale fonts' availability after Finale's discontinuation (F-19) |

## 6. Status

**No Blocker.** All 8 Major findings are applied in SPEC-031 v0.2, which is set to **Reviewed (agent)**. Minor findings F-09 to F-25 are open, except F-16, which was applied together with R-15.

### Owner decisions arising (in addition to SPEC-031 §10.1)
- Q-031-03 now includes **Gootville** (provenance: reportedly adapted by the MuseScore project, `[confirm]`).
- Q-031-13 now includes **Skia's text modules** (R-128: never linked without approval under DN-24).
- Q-031-04 (Finale fonts): whether they can still be obtained from MakeMusic after Finale's discontinuation (F-19, `[confirm]`).
- The default music font (DN-07), the bundled fonts, and the bidi and line-breaking libraries remain the owner's decisions. None was made here.
