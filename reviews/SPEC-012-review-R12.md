# Review R12 of SPEC-012 (MusicXML import and export), version 0.1 (Draft)

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-012-musicxml.md` v0.1, 5 Dec 2026 (Draft) |
| Commissioning prompt of the reviewed document | `sessions/2026-12-05-A-SPEC-012-musicxml.prompt.md` |
| Reviewer | R12, fresh agent (prompt `sessions/2026-12-08-R12-review-SPEC-012.prompt.md`), not the author |
| Date | 8 Dec 2026 |
| Read for this review | CLEANROOM.md; all of `inputs/` (user and screened); FEATURE_INVENTORY.md; architecture/ARCHITECTURE.md (§13.1, ARCH-R-38, ARCH-R-58); architecture/BENCHMARKS-AND-TESTING.md; ROADMAP.md (M04); DECISIONS.md (D-009, DN-04, DN-33, DN-35); DEPENDENCIES.md (policy, D-04, D-05, D-11); LEGAL_RISKS.md (LR-06); SPEC-000; SPEC-001 v0.4; SPEC-002; SPEC-010; SPEC-020; SPEC-021; SPEC-023; SPEC-141; SPEC-900; SPEC-901; the SPEC-013 skeleton as it stood during this review |
| Public sources consulted | W3C MusicXML 4.0 tutorial page "Compressed .MXL Files" (stored copy retrieved 7 Dec 2026); W3C MusicXML 3.1 announcement page and MusicXML 4.0 "Version 3.1" history page (stored copies, 5 Dec 2026); Library of Congress format description of MusicXML (media types). Five further fetches of MusicXML 4.0 element reference pages (`concert-score`, `part-transpose`, `time-modification`, `repeat`, the `system-relation` data type) were **blocked**: the permission request was not answered in time. Those points are judged from the reviewer's knowledge of the public reference and are marked `[confirm]` where confidence is not high (§3). |
| Not consulted | no source code, test files or sample files of any notation program or MusicXML library; nothing outside `/home/claude/jubelle-next-specs` on disk |

## 1. Summary

SPEC-012 is a thorough, well-reasoned draft. The reader pipeline (stages S0 to S7), the defensive XML profile (R-15), the limits table, the measure-local recovery, the import report and the "expressible subset plus projection P" definition of round-trip equivalence are sound designs, written from the public standard and from SPEC-001, with their reasoning shown. Clean-room hygiene is good: no other program's internals are used, and interoperability is confined to the public specification and future black-box observation.

The review found **0 Blocker, 13 Major and 28 Minor** findings. The Major findings are concentrated in five places:
- **MusicXML semantics** that the draft gets wrong or leaves undefined: pickups next to measure rests (M3); pairing of start/stop elements across voices (M4); voice numbers that can collide (M5); the encoding of two-note tremolos (M6); MIDI numbers in MusicXML are 1-based (M7); a `measure-repeat` region still contains the repeated music (M8); chord-symbol pitch on export (M9).
- **Round-trip claims that cannot hold as written**: layout-scoped items (M11); computed line breaks re-imported as stored breaks (M12); byte-identical idempotence with a date that changes (M13).
- **Owner expectations for arrangers**: system-level items (tempo, rehearsal marks, jumps) written only in the top part, so parts made in another program would lack them (M10).
- **The dependency claim C-12-02**: pugixml and zlib do not by themselves provide Unicode normalisation, windows-1252 decoding, cancellation inside a parse, or a usable partial tree after an XML error (M1).
- **An interface inconsistency with SPEC-010** on image limits (M2).

All 13 Major findings have been applied in SPEC-012 v0.2 (§6 below). With no Blocker remaining, the status is set to **Reviewed (agent)**. Minor findings are open, except two reference corrections (m3, m4) and the SPEC-001 version in the header (part of m1), which were applied with the Major edits (§6).

DN-35 stays open; nothing in this review or in v0.2 changes it.

## 2. Findings

Severity: **Blocker** (the specification cannot be implemented or would break an owner rule), **Major** (wrong or missing behaviour that would reach the owner or break a stated guarantee), **Minor** (clarity, consistency or a small gap).

### 2.1 Major findings

**M1 (Major). The claim that pugixml (D-05) and zlib (D-04) suffice (C-12-02) is incomplete.** *Location:* R-12, R-13, R-16, R-17, R-24, C-12-02.
From the public documentation of pugixml as the reviewer knows it (`[confirm]` against the pinned version): it parses a whole in-memory buffer in one call. It decodes only the predefined entities and character references, leaves other entity references as text, never fetches anything, and treats a DOCTYPE as skipped or as an opaque node. So R-15 is achievable with it. It reads UTF-8, UTF-16 and UTF-32 (by byte-order mark or first bytes) and Latin-1. Four things the draft relies on are **not** supplied by either library:
1. **Unicode NFC normalisation** (R-17 "normalised to NFC") and the "accent-insensitive" matching of R-38 need Unicode decomposition data. That data comes from ICU or the Unicode Character Database (Unicode License v3, which is not on the pre-approved list of DEPENDENCIES policy 1, so it needs the owner) or from OS services (Windows `NormalizeString`, macOS `CFStringNormalize`). OS services can differ between OS versions, which threatens the D1 determinism of import goldens on Windows and macOS (SPEC-901-R-31).
2. **windows-1252** (R-17 SHOULD) is not a pugixml encoding. It needs a 32-entry table of our own, written from a public mapping. The draft also rejects a declared `US-ASCII`, which generic XML tools write and which is a subset of UTF-8.
3. **Cancellation every 1 MiB and progress as a fraction of bytes parsed** (R-12, R-13) are impossible inside a single, non-incremental parse call. P-11 (cancellation within 100 ms) then fails for large files: parsing ORCH-40×300's export, or a file near L1, takes far longer than 100 ms.
4. **Partial recovery (R-24)** assumes the parser leaves a usable partial tree after a well-formedness error. Whether pugixml does so is not documented clearly enough to rely on.

*Fix (applied):* R-17 rewritten: valid Unicode is required, NFC is applied through a shared Unicode service once one is chosen (a coordinator or `[owner]` dependency question), the text is kept as given until then, US-ASCII is accepted, and windows-1252 uses our own table. New **R-129** makes cancellation user-visible within 100 ms by detaching the job, independent of the parser's granularity. Progress during S2 comes from the R-19 pre-scan. New **R-130** performs prefix recovery by truncating at the last complete measure that the pre-scan found and closing the open elements, without relying on the parser's partial tree. C-12-02 is updated.

**M2 (Major). Image limits contradict SPEC-010.** *Location:* R-100.
R-100 admits `credit-image` entries "within SPEC-010-R-100's limits (≤ 50 MB, ≤ 100 megapixels)". SPEC-010-R-100 governs *project-card* pictures. Images placed in a score are SPEC-010-R-103 assets: **25 MB per image, 250 MB per score**. An imported 40 MB title image would be accepted, then refused by the native save. *Fix (applied):* R-100 cites SPEC-010-R-103's limits (25 MB per image, 250 MB per score) and SPEC-010-R-100/R-120 only for the decoding limits (100 megapixels, decoded by OS services in a worker). An image over the limits is `skipped`.

**M3 (Major). Bar duration rule R-44 destroys pickups when other parts carry measure rests.** *Location:* R-44 ("a part whose measure is a single measure rest contributes *n*").
In an ensemble chart, the pickup bar is often filled by a whole-measure rest (`rest/@measure="yes"`) in every part except the one that plays the pickup. Under the draft, *d* = max(*n*, pickup length) = *n*. The pickup becomes a full bar, and the lead part's pickup notes land on the downbeat followed by spaces. That moves the music by up to a bar, silently in the score (with only a `repaired` entry). A measure rest's `duration` in such a bar is normally the pickup's length, but it may also be the full meter value: the public specification does not constrain it beyond "a rest lasting the whole measure". *Fix (applied):* measure rests are **neutral**: they do not contribute to *d* when any part has other content in that measure. When every part holds only measure rests, *d* is the largest of their stated durations, or *n* if none is stated or a stated value is invalid. Implicit and first-bar rules are unchanged. T-12-04 adds the case.
**M4 (Major). Ties are matched by time, but slurs, wedges, octave shifts, pedals, dashes, brackets and endings are matched "in document order".** *Location:* R-71, R-77, R-78, R-79, R-80, R-87; Appendix C C-16.
In MusicXML, a multi-voice measure is serialised voice after voice, separated by `backup`, so document order is not time order. Take a slur that starts in voice 2 on beat 1 and ends in voice 1 on beat 4 of the same measure, with voice 1 written first. The `stop` then precedes the `start` in the document, and document-order matching drops both (`MX-PAIR-UNMATCHED`) or, worse, pairs each with a wrong partner. This is ordinary piano writing (cross-voice phrasing). *Fix (applied):* new **R-131** sets one pairing rule for every numbered start/stop element: within its scope (part, or part and staff for wedges and octave shifts), events are ordered by (flow time, grace slot), with `stop` before `start` at equal time, then document order. A `stop` closes the most recent open `start` of the same number. R-71 and R-77 to R-80 and R-87 cite R-131.

**M5 (Major). Voice numbers written by the exporter can collide.** *Location:* R-111.
"`(staff − 1) × 4 + voice` for voices 1–4 and continuing for 5–8" gives staff 1 voice 5 the number 5, which is also staff 2 voice 1. A reader that treats MusicXML `voice` as a part-wide identity (which the public specification implies) would merge them into one voice that jumps between staves. *Fix (applied):* voices 1–4 of staff *s* are written as `(s − 1) × 4 + v`. Voices 5–8 of staff *s* are written as `4 × S + (s − 1) × 4 + (v − 4)`, where *S* is the part's staff count. Every number is unique within the part, and common files (four voices or fewer) keep the simple scheme. The words "a common convention" are removed, because they implied knowledge of other programs' files (see m16).

**M6 (Major). The encoding of two-note tremolos is undefined on export and mis-ordered on import.** *Location:* R-74, row `ornaments/tremolo start/stop`; R-47.
SPEC-001-R-062 stores two chords with the same notated value *V* in a container lasting *V*. The reviewer is confident that the public reference describes `time-modification` as showing "the cumulative, sounding effect of tuplets and double-note tremolos". So each member of a two-note tremolo is written with `type` *V*, a `duration` of *V*/2 and `time-modification` 2:1 (`[confirm]` the exact ratio orientation, `actual-notes` 2 and `normal-notes` 1, against the 4.0 reference). The draft defines no export form. On import, R-47's mismatch rule would fire before the tremolo is recognised, and would flag both members `irregularNotation` with an `approximated` entry. *Fix (applied):* new **R-132**. Recognition of two-note tremolos (S4) runs before R-47's duration checks. It accepts three encodings: (a) `time-modification` 2:1 with halved durations (the canonical form); (b) halved durations without `time-modification`; (c) full durations, which are repaired with a `repaired` entry because they make the bar overfull. Export writes form (a). The R-74 row cites R-132. C-12-11 keeps a `[confirm]`.

**M7 (Major). MIDI numbers in MusicXML are 1-based; the draft's General MIDI tables are not stated against that.** *Location:* R-38 (step 3 and export), R-94 ("36 → kick, 38 → snare…"; `midi-unpitched` = playback key).
MusicXML's `midi-program` and `midi-unpitched` use the range 1 to 128, and `midi-channel` uses 1 to 16 (the `midi-128` and `midi-16` data types; reviewer confident). General MIDI percussion key numbers such as 36 (bass drum 1) and 38 (acoustic snare) are 0-based MIDI note numbers. Read as written, R-94 maps `midi-unpitched` 36 (note 35, acoustic bass drum) to kick by luck, `midi-unpitched` 38 (note 37, side stick) to snare, and so on. Exports would be off by one for every percussion component. *Fix (applied):* new **R-133** states the conversions: `midi-unpitched` = MIDI note number + 1; `midi-program` = General MIDI program number in its 1-based printed form, which is program byte + 1; `midi-channel` 1–16. R-94's key list is restated as MIDI note numbers with the conversion. SPEC-001-R-025's "General-MIDI-style key number" is taken as the 0-based note number `[confirm]` with SPEC-001 and SPEC-013 (shared item S4, §4).

**M8 (Major). Bar repeats are exported as empty measures; the public specification requires the repeated music to be present.** *Location:* R-66 (export: "the derived repeated notes omitted… measure rest per the specification's convention `[confirm]`"); also the group size taken from `@slashes`.
The reviewer is confident that the public reference says the music being repeated must still be encoded in each measure: `measure-repeat`, `beat-repeat` and `slash` only change how it is *displayed*. The reviewer is also confident that the text content of a `measure-repeat` start is the number of measures repeated, while `@slashes` is the number of slashes drawn. The draft's export would make a receiving program play and show silence under the repeat sign, and its import reads the group size from the wrong attribute. *Fix (applied):* R-66 rewritten. On import, the group size *n* comes from the element's text (absent or empty → 1), `@slashes` is a display detail, and only *n* ∈ {1, 2, 4} become bar-repeat spanners. The written music in the covered measures is compared with the repeated source: equal → cells left absent, as SPEC-001-INV-051 requires; different → the written music is kept and the region is reported `approximated`. On export, each covered measure contains the derived repeated music, with `measure-style/measure-repeat` start and stop carrying *n*. R-65's slash regions likewise write the underlying notes. *(The `[confirm]` on the exact wording stays: the reference pages were not reachable.)*

**M9 (Major). The pitch of chord symbols on export is undefined.** *Location:* R-90 (export sentence).
Import converts `root`/`bass` from written to concert pitch with the part's transposition (`[confirm]` that harmony in a transposing part is written pitch; the reviewer believes it is, with medium confidence). Export says only "writes `harmony` with `root`…". The model stores concert pitch (SPEC-001-R-079), so a literal reading writes concert roots into a B♭ trumpet part that carries a `transpose` element. Receiving programs would show the wrong chord, and Jubelle's own round trip would shift every symbol by the transposition. For an arranger this is the most visible possible error in a rhythm-section or horn part. *Fix (applied):* export writes `root` and `bass` in the **same pitch mode as the notes of that part**: written pitch in transposed mode, by the instrument's spelled interval with the layout's written-key enharmonic policy (SPEC-001-R-111); concert pitch with octave transpositions removed in concert-score mode (R-55). T-12-06 adds chord symbols.

**M10 (Major). System-level items are written only in the top part, so parts made by another program lose them.** *Location:* R-83 (rehearsal export), R-84 (tempo export, no part named), R-88 (markers and jumps), R-81 (system text), R-80 (gradual tempo), R-85 (swing marking).
An arranger exports MusicXML so that another program, or a colleague, can print parts. If rehearsal marks, tempo marks, D.S./Coda signs and repeats-related text exist only in the top part, every other part made from the file lacks them. A pre-4.0 reader also ignores `@system`. The draft is also undefined for tempo, jumps and system text. *Fix (applied):* new **R-134**. Every system-position item is written **in every part** at its position. In parts whose staves are the layout's system-item staves (SPEC-001-R-112), which include the top part, it carries `@system="also-top"`; in all other parts, `@system="only-top"`. On import, identical system items at the same position in several parts merge into one item, and the parts with `also-top` or a visible copy (pre-4.0 files, Appendix C C-19) give the system-item staves. `[confirm]` the exact 4.0 semantics of `only-top` and `also-top` for extracted parts (the reference page could not be fetched; the values themselves are known with confidence). R-83's export clause now cites R-134.

**M11 (Major). Items with a layout scope are not covered: they are either written into the wrong layout's file or lost silently.** *Location:* R-102, R-107, R-124, Appendix A.
SPEC-001-R-064 gives every attachment a layout scope (`all`, `score-only`, `parts-only`, explicit layouts): for example "Solo" texts or cues shown only in parts. The draft does not say whether a full-score export writes a parts-only text, and P does not normalise scope. So either R-125 fails, or the item is lost without an entry in the export summary (MP5). *Fix (applied):* R-107 rules that an export of layout *L* writes exactly the attachments visible in *L* (scope includes *L*), as ordinary items. R-102 adds a row: items whose scope excludes the exported layout are omitted and counted in the summary, and the scope itself is not written. P (R-124 and Appendix A) resets every scope to `all` after removing the items not visible in the exported layout.

**M12 (Major). Computed line and page breaks come back as stored breaks, so the J→X→J guarantee fails and re-imported scores are frozen.** *Location:* R-98 (option "Include Jubelle's line and page breaks", default on, writes every *computed* system and page start), R-97 (import keeps every `new-system`/`new-page` as a break, default on), R-124 (P keeps "stored breaks"), R-125.
Once the layout engine exists, export(D) writes a break at every system start. import(export(D)) stores all of them as breaks, so P(import(export(D))) ≠ P(D) whenever D has computed breaks, which is nearly always. The owner would also find a MusicXML round trip through Jubelle locking every system. *Fix (applied):* a new round-trip hint `jubelle-stored-breaks` (R-106) lists the measure indexes and kinds of the *stored* breaks of the exported layout. When it is present and valid, the importer stores only those breaks and treats the other `print` breaks as computed layout (one grouped `info` entry). Without hints (files from other programs, or the option off), R-97 applies as before. T-12-14 adds the case.

**M13 (Major). The byte-identical idempotence claim cannot hold as written.** *Location:* R-127, R-108 (`encoding-date`), R-125/R-126.
R-108 sets `encoding-date` to the snapshot's last-modified date. import(export(D)) is a new, unsaved document whose last-modified date is absent or the import time ("creation and last-modified dates are not imported", §5.5.1). So export(import(export(D))) carries a different date, and R-127's "byte for byte" fails at the first line of `identification`. R-108 also does not say what is written for a never-saved document (it has no last-modified save stamp). *Fix (applied):* R-108 defines the date: the snapshot's last-modified date, else its creation date, else no `encoding-date` element; the test harness may supply a fixed date. R-127 is stated with the harness's fixed `encoding-date` and identical options and software version, which makes it a D1 golden check in SPEC-901's sense. R-125 and R-126 are unchanged (they already compare G1 in ID-agnostic mode and normalised MusicXML, which drops the date).

### 2.2 Minor findings

**m1 (Minor). Dependencies cite old versions.** *Location:* header "Depends on". SPEC-001 is now v0.4 (5–6 Dec: the R-048 variant property, the R-038 end-of-bar anchor); SPEC-023 is v0.3 or later; SPEC-900 v0.4 (B-CLIP). No requirement ID that SPEC-012 cites has changed meaning. *Fix:* update the header at the next revision (v0.2 updates SPEC-001 to v0.4; the others are left for the author, since their current version numbers were not all checked).

**m2 (Minor). Outcome names clash with stage names.** *Location:* R-10 (stages S0–S7), R-28 (outcomes S1, S2, P, F2, F3), R-34 ("Before S2"). "S1" and "S2" mean both a stage and an outcome, and there is no F1. *Fix:* rename the outcomes (e.g. `O-CLEAN`, `O-NOTES`, `O-PARTIAL`, `O-REFUSED`, `O-FAILED`) in agreement with SPEC-013 (§5 below), and say "before stage S2" in R-34.

**m3 (Minor, applied).** R-21 says "only the entries R-06 and R-89 name are inflated"; R-89 is lyrics. It should read R-100 (images). Corrected in v0.2.

**m4 (Minor, applied).** R-65 cites "M R-022, R-66"; SPEC-001-R-066 is articulations. It should read SPEC-001-R-085 (the slash-region spanner kind). Corrected in v0.2.

**m5 (Minor). Lyric verse labels and lyrics on rests.** *Location:* R-89. SPEC-001-R-075 already has a verse-label property on a line's first syllable, so the `[confirm]` can be settled: import moves a leading label matching `^\d+[.)]\s` on the first syllable of a line into the property; export writes it back at the start of that syllable's text. Otherwise J→X→J changes the data (label versus text). Lyrics on rests are permitted by SPEC-001 (SPEC-001-R-063 hosts lyrics on events; SPEC-001-INV-019 forbids attachments on spaces only), so that `[confirm]` can be closed.

**m6 (Minor). R-102 misses some rows, and P misses some normalisations.** *Location:* R-102, R-124, Appendix A. Missing: (a) the una corda pedal (exported as text, R-79); (b) text and image frames other than the page-1 title frame, and later-page items (SPEC-001-R-124); (c) SPEC-001 text kind `expression` versus `staff text`: MusicXML has one `words`, so P must map expression to staff text, or export must mark the kind in a hint; (d) the flow player set (SPEC-001-R-010, tacet players, NOT-076): a one-document export of several flows writes measures for every part, so the re-imported flows contain every player; P should normalise flow participation, or a hint should carry it; (e) left-hand pizzicato (SPEC-001-R-066) has no export row: `stopped` with `@smufl="pluckedLeftHandPizzicato"` is a candidate `[confirm]` against SMuFL.

**m7 (Minor). The key majority vote should ignore parts without pitched content.** *Location:* R-56. Unpitched percussion parts and parts with tablature staves only usually carry `fifths 0`. They would vote in the global key map and receive a "local key" with an `info` entry at every key change. *Fix:* exclude them from the vote and from local-key creation.

**m8 (Minor). Measure numbers on export.** *Location:* R-45. The `X` prefix for non-controlling numbers is uncertain (reviewer: low confidence that the 4.0 reference defines such a convention); `@text` was added in MusicXML 3.1 (confirmed from the public "Version 3.1" page, so the draft's "3.1+" is right). The draft does not say what `@number` a pickup gets. *Fix:* write `@number="0"` with `@implicit="yes"` for a pickup, and for other non-counting bars the derived number of the preceding bar with a suffix of our own design; drop the `X` rule unless the reference confirms it.

**m9 (Minor). Clipboard details to align with SPEC-023.** *Location:* R-117 to R-119, P-07, P-08. (a) SPEC-023-R-156 measures 8 bars × 18 staves on **RD-2** and "produced on request" (the deferred flavour of SPEC-023-R-107); R-119 and P-07 cite BB-18×200. (b) SPEC-023-R-117 proposes ≤ 2 000 000 objects for clipboard data, but L2 (50 000 000 elements) applies to clipboard reads as written; a clipboard element limit proportionate to L13 should be stated. (c) R-118 item 5 proposes to read plain text that contains MusicXML; SPEC-023 is normative that plain text alone is never music, so SPEC-023 governs until it changes (C-12-10). (d) The byte encoding of the Windows registered format (UTF-8 without BOM; tolerate a trailing NUL and UTF-16 text on read) is not stated. (e) Reading our own flavour back gives a fragment that starts at the bar start with leading spaces (R-116 pads with `forward`), which shifts a paste. Propose: on reading, trim leading time that is a space in every voice of every part.

**m10 (Minor). Batch import.** *Location:* §7.1, R-34. SPEC-010-R-97 requires "Import… MUST accept several files at once, with one summary at the end" (also FB §WRP 1.3). SPEC-012 describes one file at a time. *Fix:* say how per-file outcomes and reports combine (one summary listing each file's outcome and counts; each document keeps its own report, R-31).

**m11 (Minor). ZIP details.** *Location:* R-21, R-22, R-100. (a) Inflation must allocate incrementally and stop at the smaller of the declared size and L1, never pre-allocate a declared size, so that a header claiming 1 GiB costs nothing until the bytes arrive. (b) Entries with data descriptors have zero sizes in the local header, so SPEC-010-R-08's "local and central headers disagree" check needs a stated exception for bit-3 entries (compare with the descriptor instead). (c) `credit-image/@source` is relative to what? State that it resolves against the directory of the root file inside the archive, after which R-22's name rules apply.

**m12 (Minor). Memory at the limits.** *Location:* L1, L12, INV-03. At L1 (1 GiB), L12 allows a tree of over 4 GiB plus the input buffer and the staging score: a file within limits could exhaust memory on an 8 GB machine and end the process, which R-18 forbids. *Fix:* after C-12-04's measurements, set L1 by the 4× rule rather than at SPEC-010's part limit, and add a check of the estimated peak (from the pre-scan's element count) against available memory, with an F2 message.

**m13 (Minor). Fuzz oracles.** *Location:* T-12-31. SPEC-901-R-85 also asks, for readers with a writer, that a loaded document survives **native** save → load with canonical equality, and that every loaded document passes the full validator. T-12-31 lists the validator and a MusicXML music-equivalence oracle, but not the native oracle. Add it.

**m14 (Minor). Golden kinds.** *Location:* T-12-02, T-12-03. SPEC-901-R-38 requires each golden to state its kind. Mapping-row goldens should be `verified` (checked against the 4.0 reference row by row), not `characterisation`, because they are cited as evidence for R-35 to R-101.

**m15 (Minor, clean-room wording).** *Location:* Appendix C (C-12 "key/time only in the first part", C-19 "pre-4.0 practice", basis "(G) generic producer behaviour"); R-111 ("a common convention"; removed with M5). These phrases suggest knowledge of how particular programs write files, which the draft says it does not have (§10.3). *Fix:* label such entries "hypothesis, from what the specification permits; to be confirmed by black-box observation (R-121)", so that the provenance of each tolerance stays visible.

**m16 (Minor, SPEC-001 gap).** *Location:* R-67. `stem none` (stemless notes) has no model value: SPEC-001-R-048's stem direction is auto/up/down. SPEC-001 should add `none`; until then `approximated` is right.

**m17 (Minor). The concert-score export should follow the octave-transposition flags.** *Location:* R-55. SPEC-001-R-015 says per instrument whether the octave part of the transposition is kept in concert layouts. "Only octave transpositions in `transpose`" should be "the octave transpositions that the instrument's flag keeps".

**m18 (Minor). Export of player names.** *Location:* R-36, R-37. The export of `part-name` and `part-abbreviation` (full displayed name including the player number, e.g. "Trumpet 1") and of `@print-object` on names is not stated.

**m19 (Minor). "Play repeats after the jump" has a standard form.** *Location:* R-86, R-106 (`+` suffix in `jubelle-jump-playback`). The 4.0 `repeat/@after-jump` attribute (reviewer: medium confidence; `[confirm]`) could carry this flag for other programs too. Writing it, in addition to the hint, costs nothing.

**m20 (Minor). One faulty part can lengthen a whole bar.** *Location:* R-44 case 4. If one part's measure overflows by mistake while all others agree on *n*, every staff of the score gets a longer bar with trailing spaces. The report entry should at least name the part that caused it. Consider treating a lone overfull part as a repair inside that part when every other part with content agrees on *n* (owner-visible trade-off; `[owner]` if changed).

**m21 (Minor). The General MIDI percussion table is incomplete and has no owner.** *Location:* R-94. Common keys missing: 35 (acoustic bass drum), 37 (side stick), 39 (hand clap), 40 (electric snare), 53 (ride bell), 55 (splash), 59 (ride 2). The table belongs with the catalogue (C-12-06); SPEC-012 should cite it rather than list part of it.

**m22 (Minor, legal record).** *Location:* R-38. A table keyed by `sounds.xml` IDs uses specification data; record it under LR-06 and D-11 (bundling identifiers from the W3C file).

**m23 (Minor). Writer implementation.** *Location:* §5.11. Byte determinism (R-108) is easiest with a streaming writer of our own that fixes attribute order, escaping, number formatting and indentation; a DOM library's printer may change these between versions. State that the writer does not depend on a library's serialisation.

**m24 (Minor). Stop positions of octave lines and hairpins.** *Location:* R-77, R-78. Whether a `stop` is placed at the onset of the last affected note, or after it, is not settled in the draft (reviewer: not confident what the reference recommends for `octave-shift`). Both readings should be tolerated: an `octave-shift` stop at the onset of a note still covers that note. Add an Appendix C entry and a `[confirm]`.

**m25 (Minor, inventory coverage).** *Location:* header. Not listed: FIL-020 (batch export, which R-107 mentions); FIL-033 (graceful degradation of Jubelle-only data, which §5.10 effectively covers); NOT-076 (flow-level tacet, see m6 (d)); NOT-085 (harp pedals skipped; shape notes covered; percussion sticking has no MusicXML element and no row).

**m26 (Minor). The supported subset as the normaliser needs it.** *Location:* Appendix A; C-12-09. SPEC-901-R-62 restricts the comparison "to the element subset SPEC-012 declares supported". Appendix A states the subset in model terms. The normaliser needs a list of MusicXML elements and attributes with their defaults (the "expanding defaults" step). This can be generated from the RT column of the mapping tables; say so.

**m27 (Minor). P removes part layouts, which a valid document must have.** *Location:* R-124, Appendix A. SPEC-001-INV-042 requires one part layout per player. "Layouts other than the exported one removed" should read "reset to their defaults", so that P(D) is still a valid document for the G1 printer.

**m28 (Minor). Report locations by ID need SPEC-010 to change.** *Location:* R-31. SPEC-010-R-114 defines the entry's location as text for the user. R-31 keeps bar and staff IDs internally so that locations follow edits. SPEC-010-R-114 should add an optional structured location (bar ID, staff ID, offset) beside the text. This is a SPEC-010 change; it is not made here.

## 3. Correctness against the public MusicXML specification (C-12-11 and related points)

The author lost web access and listed unverified points in C-12-11. The reviewer's judgement, from knowledge of the public MusicXML 4.0 reference and from the pages that could be fetched (§ header). "Confident" means the reviewer would be surprised to be wrong; the `[confirm]` stays in the specification wherever confidence is not high, and every item should be re-read against the 4.0 reference before the implementation's mapping tables are frozen.

| Point (C-12-11 and others) | Reviewer's reading | Confidence | Status in v0.2 |
|---|---|---|---|
| `concert-score` (in `defaults`) | its presence means the file is in concert pitch; `transpose` elements may then carry only octave changes (and `double`), no diatonic or chromatic transposition | high | `[confirm]` wording kept, semantics as in R-55 |
| `for-part`, `part-clef`, `part-transpose` | `for-part` sits in `attributes` (per staff via `@number`) and holds an optional `part-clef` and a `part-transpose` describing the transposed part made from the concert score | high (structure); **medium** (whether `part-transpose` uses the same written→sounding sign convention as `transpose`) | `[confirm]` kept on the sign |
| nested tuplets' `time-modification` | **cumulative**: the reference describes `time-modification` as the cumulative, sounding effect of tuplets (and of double-note tremolos) | high | R-68 correct; `[confirm]` removed from R-68's parenthesis |
| two-note tremolo durations | members written at full `type`, half `duration`, with `time-modification` (2:1) | high that `time-modification` is used; medium on the exact ratio orientation | R-132 (M6); `[confirm]` on orientation |
| `octave-shift` type | 8va (notes printed an octave **lower** than their pitch data) is `type="down"`; the pitch data stays the true pitch | high | R-78 correct |
| `harmony` in a transposing part | written pitch, like the notes | medium | `[confirm]` kept; export made consistent (M9) |
| `@dynamics` reference | percentage of the default forte velocity, 90 for MIDI 1.0 | high | R-75 correct |
| `falloff`, `doit`, `plop`, `scoop` attributes | `line-shape` (straight, curved), `line-type` (solid, dashed, dotted, wavy), `line-length` (short, medium, long) | high | values correct; the wavy → rough mapping is a design choice, fine |
| 4.0 `@system` values | `only-top`, `also-top`, `none` | high (values); medium (behaviour in extracted parts) | R-134 (M10); `[confirm]` on parts |
| `@after-jump` | a 4.0 attribute on `repeat` | medium | `[confirm]` kept; m19 |
| `measure/@text` | added in 3.1 (confirmed from the public 3.1 history page) | confirmed | R-45's "3.1+" correct |
| non-controlling numbering with an `X` prefix | not known to the reviewer as a convention of the reference | low | m8 |
| DOCTYPE for 4.0 partwise | `-//Recordare//DTD MusicXML 4.0 Partwise//EN`, system identifier `http://www.musicxml.org/dtds/partwise.dtd` | high | `[confirm]` may be closed at the next reading |
| default of `score-partwise/@version` | "1.0" | high | R-01 correct |
| SMuFL `brassLiftShort`, `brassJazzTurn`, `brassValveTrill` | all three are SMuFL glyph names | high (first two); medium-high (third) | keep `[confirm]` against SMuFL 1.4 metadata (LR-06) |
| MIDI value ranges | `midi-channel` 1–16, `midi-program` 1–128, `midi-unpitched` 1–128 (1-based) | high | R-133 (M7) |
| `measure-repeat` | text content = number of measures repeated; `@slashes` = slashes drawn; the repeated music is still encoded in each measure | high | R-66 rewritten (M8) |
| `.mxl` first rootfile | "The MusicXML root must be described in the first `<rootfile>` element"; `media-type` absent means MusicXML (confirmed, public tutorial page, stored copy of 7 Dec 2026) | confirmed | R-06 consistent (it tolerates a non-MusicXML first rootfile, which is a reasonable deviation) |
| `mimetype` entry | first entry, stored, no extra field, exact string, US-ASCII (confirmed, same page) | confirmed | R-23, R-113 consistent |
| recommended UTIs (3.1) | the 3.1 pages state that recommended UTIs exist but list no values (confirmed again on two public pages); the values were not found | open | C-12-01 stays open |
| `transpose` semantics | what must be added to the written pitch to get the sounding pitch; `diatonic` and `chromatic` exclude `octave-change` | high | R-54 correct |
| `scaling` | `millimeters` per `tenths`, tenths of a staff space (40 tenths = one staff height) | high | R-97 correct; that `[confirm]` can be closed |
| `staff-tuning/@line` | line 1 = the bottom line = the lowest string | high | R-93 correct |

**Blocked fetches** (permission not answered in time; no retry was made): `https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/concert-score/`, `…/elements/part-transpose/`, `…/elements/time-modification/`, `…/elements/repeat/`, `…/data-types/system-relation/`. These five pages would settle the `[confirm]` items in the table.

## 4. Completeness

### 4.1 Areas of the commissioning prompt, mapped in both directions

Every area the prompt names has an import and an export rule tied to SPEC-001 requirement IDs: parts and players (R-36 to R-42), staves (R-40), voices (R-48 to R-50), measures (R-43 to R-45), divisions and durations (R-46, R-47, R-110), pitch and spelling (R-52, R-53), transposition (R-54, R-55), keys (R-56 to R-58), clefs (R-59), meters including additive and irregular (R-60, R-44), ties (R-70), slurs (R-71), tuplets (R-68, R-69), grace notes (R-72), chords (R-61), beams (R-73), articulations and ornaments (R-74), dynamics and wedges (R-76, R-77), text and tempo (R-81 to R-85), repeats, endings and jumps (R-86 to R-88), lyrics (R-89), chord symbols and fretboards (R-90, R-91), figured bass (R-92, skipped by decision Q-12-06), tablature (R-93), percussion (R-94), layout and appearance (R-96 to R-98), credits (R-99 to R-101), and Jubelle-only data (R-102 to R-106). The gaps found are export-side and are listed as M9, M10, M11, m5, m6, m18. No area is missing.

### 4.2 Inventory items

FIL-005, FIL-006, FIL-022, FIL-028, FIL-029, FIL-030, FIL-048, FIL-052, FIL-018 (shared), NOT-028 (shared), CND-057 are covered. Not cited although touched: FIL-020, FIL-033, NOT-076, NOT-085 (m25). FIL-004, FIL-021 and FIL-053 are correctly excluded.

### 4.3 Gaps in the SPEC-001 model that block a mapping, and which side should change

| Gap | Where SPEC-012 meets it | Which side should change |
|---|---|---|
| break origin `import` | R-97 | **SPEC-001** (add the origin value), or SPEC-012 keeps `user`; after M12 the need is smaller (only files without hints) |
| stemless notes (`stem none`) | R-67 | **SPEC-001** (stem direction `none`, m16) |
| guitar bends, hammer-on, pull-off, tapping (NOT-025 "guitar notation") | R-74 | **SPEC-001** (kinds needed for the owner's guitar parts); SPEC-012 keeps `skipped` until then |
| half-muted and harmon-mute kinds; breath mark "salzedo"; fermata over a barline | R-74, R-86 | **SPEC-001** if wanted, else SPEC-012's approximations stand |
| per-range staff hiding (`staff-details/@print-object` over a range) | R-97 | **SPEC-001** (SPEC-001-R-120 is per staff only) or accept the approximation |
| figured bass, Roman numerals, harp pedals content | R-92 | a future specification after the owner answers Q-12-06 (NOT-045, NOT-085) |
| simultaneous instruments in a non-percussion part | R-39 | SPEC-001 Q-06 (owner) |
| tuplets across barlines | R-69 | SPEC-001 Q-12 |
| mid-bar key changes | R-58 | SPEC-001 already allows them (SHOULD); **SPEC-012** should rely on them once layout supports them |
| polychords | R-90 | neither: MusicXML has no standard encoding; SPEC-012's approximation stands |
| `transpose/double` (octave doubling) | R-54 | neither for now (no model data; `skipped` is right) |
| lyric verse labels | R-89 | **SPEC-012** (the property exists, m5) |

### 4.4 Other documents that should change (not edited by this review)

- **SPEC-010-R-114**: an optional structured location (bar ID, staff ID, offset) in report entries (m28); the outcome model shared by SPEC-012 and SPEC-013 (§5); the foreign ZIP profile as a parameter, with the data-descriptor exception to the header-agreement check (C-12-03, m11).
- **SPEC-001**: the gaps marked "SPEC-001" in §4.3; confirm that SPEC-001-R-025's playback key is a 0-based MIDI note number (M7).
- **SPEC-023**: R-156's "on request" and RD-2 against SPEC-012 P-07; the clipboard element limit; the plain-text question (m9).
- **SPEC-901**: R-62's subset list generated from SPEC-012's RT column (m26); R-85's native oracle applied to the MusicXML targets (m13).
- **SPEC-900**: P-03's layer shares and the new rows P-06, P-08 to P-11 (C-12-08, unchanged).
- **DEPENDENCIES**: the Unicode normalisation service (M1); a build-time XSD validator (C-12-09).
- **LEGAL_RISKS LR-06**: note the `sounds.xml` identifiers (m22).

## 5. Ideas shared with SPEC-013 (MIDI files), which must agree

SPEC-013 was a skeleton during this review: its sections are empty, but its outline has the same Appendix B (report codes) and Appendix C (tolerated deviations). To keep the two importers consistent:
- **S1 Report and outcomes.** Use the same severities (`info`, `approximated`, `repaired`, `skipped`), grouping (R-29, R-33), summary order (R-30), persistence (R-31), canonical dump (R-32; SPEC-901-R-70, G11) and outcome set (R-28, renamed per m2). The outcome model is best moved into SPEC-010 §5.16, which both cite.
- **S2 Report codes.** Use distinct prefixes (`MX-` here; for example `MI-` for MIDI) and the same message-catalogue rules (SPEC-901-R-24).
- **S3 Limits.** Use the same structure (checked before allocation; F2 with a plain message naming the limit; the 4× rule against the C2 exports; SPEC-002-R-130 (c) memory multiple) and the same cancellation and progress rule (R-129).
- **S4 MIDI numbering.** SMF program-change bytes and note numbers are 0-based, while MusicXML's `midi-program` and `midi-unpitched` are 1-based (R-133). Both specifications must convert to and from the same model convention (SPEC-001-R-025 key numbers; the playback setup's program numbers).
- **S5 Duplicate detection, one transaction, no file written, new UUID, batch import summary.** These are the same (R-11, R-34; SPEC-010-R-97, R-114, R-116).
- **S6 Export summary of lost data.** Use the same form (R-104, R-105): one summary after the export, never a question before it.
- **S7 Round-trip definitions.** Use the same vocabulary: "expressible subset", "projection P", "sound-equivalent" (R-128), so that SPEC-901-R-35 and R-34 read alike.

## 6. Disposition

### 6.1 Applied in SPEC-012 v0.2 (by this reviewer)

| Finding | Change in SPEC-012 |
|---|---|
| M1 | R-12, R-13, R-17, R-19 (pre-scan now unconditional), R-24 amended; new R-129 (cancellation and progress), R-130 (prefix recovery independent of the parser); C-12-02 rewritten; P-11 restated; T-12-25, T-12-26 extended |
| M2 | R-100 limits from SPEC-010-R-103 |
| M3 | R-44: measure rests are neutral; T-12-04 extended |
| M4 | new R-131 (pairing order); R-71, R-77, R-78, R-79, R-80, R-87 cite it; T-12-08 extended |
| M5 | R-111 voice numbering |
| M6 | new R-132 (two-note tremolos); R-74 row; T-12-07 extended |
| M7 | new R-133 (MIDI numbering); R-38, R-94 amended; T-12-19 extended |
| M8 | R-65, R-66 rewritten; T-12-38 added |
| M9 | R-90 export pitch mode; T-12-06 extended |
| M10 | new R-134 (system items in every part); R-81, R-83, R-84, R-88 amended; T-12-35 added |
| M11 | R-102 row, R-107 scope rule, R-124 and Appendix A; T-12-36 added |
| M12 | R-106 hint `jubelle-stored-breaks`; R-97 amended; T-12-14 extended |
| M13 | R-108 date rule; R-127 restated; T-12-37 added |
| m3, m4 | reference corrections (R-21, R-65) |
| part of m1 | SPEC-001 cited as v0.4 in the header |

New requirement IDs added: SPEC-012-R-129 to R-134. New tests: T-12-35 to T-12-38. No existing ID was renumbered. Appendix B gains `MX-BREAKS-COMPUTED`, `MX-TREMOLO-REPAIRED`, `MX-BAR-REPEAT-DIFFERS` and `MX-MIDI-RANGE`.

### 6.2 Open

All Minor findings except m3 and m4: m1 (in part), m2, m5 to m28. They are listed in SPEC-012 §11 (change log) for the next revision.

### 6.3 Status

No Blocker was found, and every Major finding has been applied, so SPEC-012 is set to **Reviewed (agent)**, version 0.2. Under CLEANROOM §4 this permits provisional implementation; the owner's approval and the open `[owner]` questions (Q-12-01 to Q-12-08, DN-35) remain.

### 6.4 Owner decisions this review touches

- No new owner question is added. The default of the round-trip hints (Q-12-01) now also governs `jubelle-stored-breaks` (M12): if you answer "no hints", Jubelle → MusicXML → Jubelle will turn its computed line breaks into fixed breaks, unless you also switch off "Include Jubelle's line and page breaks" for that export.
- m20 (a single faulty part lengthening a bar) is a fidelity trade-off: it becomes an owner question only if the author proposes to change R-44's rule.
- DN-35 stays open.
