# Review R16: combined re-review of the consistency passes A-XREF-1 and A-XREF-2, and the queued follow-ups of reviews R11 to R15

| Field | Value |
|---|---|
| Scope | Part A: the changes of commits `722df18` (A-XREF-1) and `bfeabe6` (A-XREF-2), read as diffs, with surrounding text only where needed. Part B: the follow-ups that reviews R11 (SPEC-906), R12 (SPEC-012), R13 (SPEC-013), R14 (SPEC-050) and R15 (SPEC-031) named for other documents, as listed in `PROGRESS.md` (8 and 9 Dec), plus the two leftovers of 6 Dec. |
| Reviewer | session R16 (fresh agent, not an author of any document reviewed), commissioned under the owner's decision OD-904 (`DECISIONS.md` Part 3) |
| Date | 9 Dec 2026 |
| Read | `CLEANROOM.md`; the two consistency prompts in `sessions/`; the two commits' diffs; `PROGRESS.md` (6, 8, 9 Dec); `DECISIONS.md` Part 3 and DN-38; the "other documents" sections of `reviews/SPEC-906-review-R11.md`, `SPEC-012-review-R12.md`, `SPEC-013-review-R13.md`, `SPEC-050-review-R14.md`, `SPEC-031-review-R15.md`; the requirements of the specifications that these cite, by search. Nothing outside the specification repository was opened; no past conversations or memory were consulted. |
| Web | None. No web page was fetched. |
| Result | **No Blocker.** Part A: 1 Major, 8 Minor (all applied), 3 checks with no change. Part B: 37 items (see §5). 13 proposed SPEC-001 changes for the owner (§3). 15 documents changed; all stay Reviewed (agent). |

Severity: **Blocker** (the document cannot keep its status), **Major** (wrong or contradictory; fixed here where the fix is mechanical), **Minor** (stale text, missing pointer).

## 1. Part A: re-review of A-XREF-1 and A-XREF-2

### 1.1 How the changes were checked
For each changed requirement: (1) is it what the prompt and the cited review asked; (2) is it correct; (3) does it agree with the other specifications as they stand on 9 Dec; (4) does it weaken anything silently. Every requirement ID cited by the changes was searched for and found (SPEC-002-R-63, R-177, R-178; SPEC-010-R-117, T-47; SPEC-020-R-21, R-22, R-33; SPEC-023-R-33, R-36, R-118, R-129 to R-131, R-164, R-165; SPEC-141-R-03 to R-107 as cited; SPEC-900-R-16 to R-21, R-33, R-33a, R-51, R-68a, R-76a, R-77, R-80a, R-81, R-82, R-87, PB-008, PB-048, PB-053, PB-054; SPEC-901-R-159). The PB-153 to PB-160 values match SPEC-141-R-87 to R-94 exactly.

**Overall:** both passes stayed within their prompts and their change logs list every change. No budget value or threshold was loosened. One Major defect was introduced (a duplicate requirement ID, A-01); the rest are stale cross-references that the passes left behind.

### 1.2 Findings

| # | Severity | Location | Finding | Fix | Applied? |
|---|---|---|---|---|---|
| A-01 | **Major** | SPEC-901 v0.3, new R-162 (A-XREF-1) | A-XREF-1 added "SPEC-901-R-162 Linked-passage overlays" although SPEC-901-R-162 "Claims cite runs" (review R7 F-12) already existed. Two requirements share one ID; T-901-06, T-901-19 and SPEC-906 (§5.8 and one later place) cite R-162 meaning "claims", SPEC-900 PB-156, PB-159 and Appendix C cite it meaning "overlays". (Also R11 m2.) | Keep R-162 for "Claims cite runs" (the older, reviewed one); give the overlay requirement the new ID **SPEC-901-R-163**, with a note; update every citation of the overlay meaning (SPEC-901 R-114 C2 row, C-901-21; SPEC-900 PB-156, PB-159, Appendix C row, C-17). | yes (SPEC-901 0.4, SPEC-900 0.5) |
| A-02 | Minor | SPEC-901 R-162 → R-163 (overlays) | The overlay groups use pitch relation `own`; SPEC-001 v0.4 (approved) stores the value as `independent` (its Q-26, naming only, is open). | Write `independent` (SPEC-141's "own pitches"). | yes |
| A-03 | Minor | SPEC-021 §22 preamble (A-XREF-1 rewrote the same sentence) | Still "reference machines of ARCHITECTURE §9.2 (`[owner]`)", while SPEC-001, SPEC-010, SPEC-020 and SPEC-023 now cite SPEC-900 §5.1 (prompt item 1 asked for the reference-score names; the machines were left behind). | Cite SPEC-900 §5.1. | yes (SPEC-021 0.6) |
| A-04 | Minor | SPEC-020 §10 preamble | Keeps "median of 10 runs" while ARCHITECTURE §9.2 and SPEC-010 §8 now follow SPEC-900-R-51 (a p95 over 10 runs is in effect the slowest run). | Repetitions and statistics per SPEC-900-R-51; limits unchanged. | yes (SPEC-020 0.6) |
| A-05 | Minor | SPEC-021-R-106 (A-XREF-1) | The restore-once rule copies SPEC-141-R-56 but omits its last rule: with `times = n` or Repeat selection, only the first copy can restore the link. Without it, R-106 read alone is ambiguous for a multi-copy paste (every copy is "the first paste" at the moment the transaction starts). | Add the sentence, citing SPEC-141-R-56. | yes |
| A-06 | Minor | SPEC-900-R-18 | Still marks the RD-2/RD-3 aliases `[confirm]` SPEC-001 and SPEC-901 and says SPEC-901-R-119 lists them as distinct; SPEC-001 v0.3 (now v0.4, approved) and SPEC-901 v0.3 R-119 adopted the aliases. Same for X-02 (RD-1 ensemble, done in SPEC-001 v0.3). | Mark both closed. | yes (SPEC-900 0.5) |
| A-07 | Minor | SPEC-900 PB-053 | "hence also ORCH-40×300 `[confirm]` SPEC-020": SPEC-020 v0.4 R-93 now names ORCH-40×300. | Close the `[confirm]`. | yes |
| A-08 | Minor | SPEC-900-R-17 | A-XREF-1 recorded that SPEC-901-R-159 defines the feature-coverage documents but kept the fallback "until SPEC-901 defines them, BB-DENSE MUST be BB-18×200 … dense". The fallback is now spent. | Note that the fallback applies only until R-159's parameter file is committed (not deleted: the generator may come later than the spec). | yes |
| A-09 | Minor | SPEC-023 and SPEC-141 headers ("Depends on") | Both still cite SPEC-001 v0.2 (Reviewed (agent)); SPEC-001 is v0.4, Approved (owner) (OD-901). A-XREF-2 edited both headers without updating this. | Update the version note. | yes (SPEC-023 0.4, SPEC-141 0.4) |
| A-10 | — (checked) | ARCHITECTURE §9.2 note-entry row; BENCH-T B-NOTE | "keypress → note visible" became "keypress → note ready to display (processing latency)". This narrows the measured end point, but it is explicit, follows SPEC-900-R-33/R-33a (Reviewed), keeps the value, and the end-to-end figure is still measured and reported. Not silent; no change. The owner may still want to know that the 16 ms figure no longer includes the display's own delay (SPEC-900 already raises this). | — | — |
| A-11 | — (checked) | SPEC-020-R-77 new row "Matches an earlier save"; SPEC-141-R-107 (new); SPEC-021-R-176 `copyLeader`, R-191 two methods | These are new behaviour written by consistency passes, but each was asked for by the cited review (R3 §4; R9 M5; SPEC-141 §20.3) and each open point is marked `[confirm]` or `[owner]` (SPEC-020 C-24; SPEC-141 C-141-08; SPEC-021 C-21-16). Checked for correctness and agreement: SPEC-141-R-107 agrees with SPEC-023-R-165 and SPEC-021-R-020; SPEC-021-R-106 agrees with SPEC-141-R-56 (apart from A-05). No change. | — | — |
| A-12 | — (checked) | SPEC-001 v0.3/v0.4 changes (R-007, R-008, R-038, R-048, R-131, R-166, R-171, R-198, R-209, §10.1, §10.2, INV-047) | Correct and consistent with SPEC-010-R-25, R-26, R-122, SPEC-020-R-115, SPEC-141 §6, SPEC-023-R-164 and SPEC-900 §5.9. The owner has approved v0.4 as it stands (OD-901), so nothing is edited; the naming question Q-26 and two items found here are in §3. | — | — |

## 2. Part B: queued follow-ups

Status: **applied** (in the named document and version), **[confirm]** (recorded as an open item, because it needs a design choice no review made), **register** (for the coordinator), **n/a** (no longer needed, or not for a document R16 may edit).

### 2.1 SPEC-900 (now v0.5) and SPEC-901 (now v0.4)

| # | From | Item | Status |
|---|---|---|---|
| B-01 | R12 §4.4, SPEC-012 C-12-08 | SPEC-012-P-03 layer shares; new rows for P-06, P-08 to P-11 | applied: PB-161 to PB-165; P-03 as layer targets in Appendix C; the first-page layout share is `[confirm]` C-19 |
| B-02 | R13 §4, SPEC-013 C-13-10 | rows for P-04 to P-13, benchmark B-MIDI-IMPORT, MP-BB document | applied: PB-163 to PB-168 (P-11 to P-13 shared with SPEC-012's), B-MIDI-IMPORT in the catalogue and the T0 set; P-06, P-07, P-10 held under PB-055, PB-056, PB-124; MP-BB's generator `[confirm]` C-19 |
| B-03 | R13 m9 | SPEC-013's parser ceiling L12 (≈ 1.3 GB) | [confirm] SPEC-900 C-19 (to be checked against PB-124 when measured; not a design choice for a reviewer) |
| B-04 | R14 §4, SPEC-050 C-050-09, m16 | T-03 per DPR; display documents of non-visible layouts; B-DL in the T0 set | applied: B-DL catalogue row and T0 set; Appendix C rows for SPEC-050 §8 with the DPR note (SPEC-050 §8 already states DPR 1 on RM-W0 and DPR 2 on RM-M); whether background layouts' display documents are evictable or counted under PB-114 is `[confirm]` C-19 |
| B-05 | R11 §5, m2 | SPEC-901: renumber one of the two R-162s | applied (A-01): the overlay requirement is R-163 |
| B-06 | R11 §5, C-906-16 | SPEC-901 R-137 item 8 → PV-01..PV-18; R-138 → SPEC-906-R-97; §10 SPEC-906 row | applied |
| B-07 | R12 m26 | SPEC-901-R-62: subset list generated from SPEC-012's RT column | applied |
| B-08 | R12 m13; R13 M8 | SPEC-901-R-85: native oracle for MusicXML and MIDI targets; MIDI Appendix A predicate as a test-side function | applied |
| B-09 | R13 C-13-14 | SPEC-901: Appendix A as MIDI's not-representable list; MP generator as C2 extension; T-13-20's test-side reader | applied (R-35) |
| B-10 | R14 §4 | SPEC-901: small-size glyph fidelity in G4g; `B`, `R`, printed-only, `@paper` in G3; no `selection` layer tag; T-050-17 at the M05 owner check | applied (R-54, R-58) |
| B-11 | R15 §5 | SPEC-901: bundled fonts' 0.01 sp as a build gate; R-126 check in the G3 scan | applied (R-58) |

### 2.2 Other specifications and the architecture

| # | From | Document (new version) | Item | Status |
|---|---|---|---|---|
| B-12 | R11 §5 (B1); OD-903 | ARCHITECTURE (0.5) | ARCH-R-60: "for example the coordinator" replaced by a dedicated verification session or person in a separate AI context | applied |
| B-13 | R11 §5 (m3) | BENCH-T (0.5) | §4 item 3: the scan reports "no match" (SPEC-906-R-97) | applied |
| B-14 | OD-902, OD-903, OD-904 | SPEC-906 (0.3) | Q-906-01, -02, -03, -12, -13 answered; Q-906-14 answered for A-XREF-1/2 (the general rule for later consistency revisions was not stated by the owner; the proposal stands provisionally) | applied |
| B-15 | OD-905 | SPEC-012 (0.3) | Q-12-01 answered; R-106 unchanged | applied |
| B-16 | R13 m14 | SPEC-012 (0.3) | R-28: outcome P defined generically | applied |
| B-17 | R13 m3 | SPEC-012 (0.3) | R-94 cites the catalogue's percussion key table shared with SPEC-013-R-48 (keys 35, 37, 40, 53, 59 added) | applied |
| B-18 | OD-906 | SPEC-013 (0.3) | Q-13-15 answered (dotted rhythms); R-48 and C-13-03 updated for B-16, B-17 | applied |
| B-19 | R12 §4.4 (m28) | SPEC-010 (0.5) | R-114: optional structured location (flow, bar, staff IDs, offset) | applied |
| B-20 | R12 §4.4, §5 S1 | SPEC-010 (0.5) | the outcome model shared by importers | applied as a citation (R-114 cites SPEC-012-R-28's set); moving the definition into SPEC-010 is [confirm] C-28 (an editorial choice no review made) |
| B-21 | R12 m11 (b), C-12-03 | SPEC-010 (0.5) | the ZIP profile as a parameter; data-descriptor exception to R-08's header check | applied |
| B-22 | R12 m9 (a)–(c) | SPEC-023 (0.4) | R-156 = SPEC-012-P-07 (RD-2 ≡ BB-18×200); clipboard element limit for MusicXML; plain text stays non-music | applied (limit itself `[confirm]` C-18, as SPEC-023's own figure was already `[confirm]`); (d) and (e) are SPEC-012's own open minors: n/a here |
| B-23 | leftover 6 Dec | SPEC-023 (0.4) | R-118 row 10's message differed from R-08's MUST and §7.2 | applied (row 10 now uses `S-ONE-FLOW`'s message) |
| B-24 | leftover 6 Dec; SPEC-141 C-141-08 (b) | SPEC-021 (0.6), SPEC-141 (0.4) | R-005 step 0 for a range Delete with the link category on | applied: **agreed** with C-141-08 (b), for the same reason as the Cut pre-step (otherwise the rests the Delete leaves in a leader would propagate, or be marked own in a follower, a moment before the passage leaves its group); which passages count (C-141-08 (a)) stays `[confirm]` |
| B-25 | R13 m5; C-13-08 | SPEC-021 (0.6) | recording to adopt SPEC-013 §5.7; compound-time tuplet ratios | [confirm] C-21-18: R-059 is a placeholder contract for a later revision, and rewriting it is that revision's design work |
| B-26 | OD-901 (Q-05, Q-02) | SPEC-021 (0.6), SPEC-141 (0.4), SPEC-012 (0.3) | specs citing SPEC-001 Q-05 as open (R-186, Q-21-12, SPEC-141 §0, R-32, §21) and Q-02 | applied; the bar-insertion half of Q-21-12 stays open |
| B-27 | R14 m12, C-050-08 | SPEC-002 (0.3) | tile-cache concurrency and GPU release; a presentation context | applied (R-30); the new context is [confirm] C-23 |
| B-28 | R15 F-13, X-031-03 | SPEC-002 (0.3) | R-185: last-resolved font records are variable fields | applied |
| B-29 | R15 §5, X-031-11 | SPEC-050 (0.3) | em size exactly as SPEC-031-R-126; outlines and reverse names from SPEC-031-R-129 | applied (R-06, R-150 item 4, C-050-14) |
| B-30 | R15 §5, SPEC-031-R-129 item 3 | SPEC-050 (0.3) | explicit variation-axis values versus named instances only | [confirm] C-050-14 (two options, neither chosen by a review) |
| B-31 | R14 §3 items 1, 2 | SPEC-031 (0.3) | FP4 "may hint" removed; SPEC-031 owns the stretchable-glyph list | applied (the list itself, braces only, is `[confirm]` C-031-11) |
| B-32 | R14 §3 items 4, 5 | SPEC-031 (0.3), SPEC-050 (0.3) | synthetic styles versus "no synthetic emboldening"; missing-glyph marker layer; export notice versus export stop | R-102 item 2 reworded to "by the renderer on its own" (applied); the mechanism, the `warnings` layer and the notice question are [confirm] C-031-11 and C-050-15 |
| B-33 | R14 §3 items 3, 6, 7 | — | face key and rounding; SVG and fsType; outline segments | n/a: item 3 settled by R15 (SPEC-031-R-126, R-129); item 6 belongs to SPEC-051 (not written); item 7 needs no change |
| B-34 | R15 §5 (F-22, X-031-10) | ARCHITECTURE (0.5) | §5.7 "all score text is shaped"; font helper process in §8.1 | applied |
| B-35 | R12 §4.3, §4.4; R13 m15; R15 F-13, X-031-01 | SPEC-001 | model gaps | not edited (owner-approved); see §3 |
| B-36 | R12 §4.4; R11 §5; R15 §5 | DEPENDENCIES, LEGAL_RISKS, PROVENANCE, FEATURE_INVENTORY, prompt templates | register items | register (§4) |
| B-37 | SPEC-031's own X-031-04, X-031-05 | SPEC-901, SPEC-900 | test fonts and corpus; P-031 budget rows and B-FONT benchmarks | n/a for this pass: not in the queued list (`PROGRESS.md` 9 Dec names only R15 §5's items); recorded for the next pass (§4) |

## 3. Proposed changes to SPEC-001 (for the owner)

SPEC-001 v0.4 is Approved (owner) (OD-901) and was not edited. Each item below would need the owner's approval. None is urgent for M01; each has a stated fallback in the requesting specification.

| # | Requirement affected | Proposed change | Reason and source |
|---|---|---|---|
| P-01 | R-116 (breaks) | Add the break origin value `import` | MusicXML layout hints should be distinguishable from the user's own breaks, so that "remove imported breaks" is possible (SPEC-012-R-97; R12 §4.3). Fallback: SPEC-012 marks them `user`. |
| P-02 | R-048 (event stem direction) | Add stem direction `none` (stemless notes) | MusicXML `stem none` and some notation styles (R12 m16, §4.3). Fallback: SPEC-012 drops the stem setting and reports it. |
| P-03 | §5.11 attachment kinds | Add guitar bend (with amount), hammer-on, pull-off and tapping marks; optionally half-muted and harmon-mute kinds, the "salzedo" breath mark, and a fermata over a barline | The owner's guitar parts (NOT-025); SPEC-012-R-74, R-86 skip or approximate them (R12 §4.3). Whether all are wanted is the owner's call. |
| P-04 | R-120 (per-layout staff overrides) | Allow hiding a staff over a range of bars, not only for the whole layout | MusicXML `staff-details/@print-object` over a range (SPEC-012-R-97; R12 §4.3). Fallback: whole-staff approximation, reported. |
| P-05 | R-025 (drum-kit component playback key) | State that the playback key is a 0-based MIDI note number (0–127) | SPEC-012-R-133 and SPEC-013 both convert to and from this convention (R12 M7, §5 S4). A clarification only. |
| P-06 | R-101 (recorded tempo track) | Add the input source `imported` to recorded-tempo takes | SPEC-013-R-27's `recorded` and `auto` tempo import (R13 m15 (a)). Fallback: the take's source is left as "MIDI note". |
| P-07 | R-007 or a new requirement | A field recording an import's source kind (MusicXML, MIDI) and its options | Re-import and reporting (SPEC-013-R-101; R13 m15 (b)); the import report itself is SPEC-010's (R-114). |
| P-08 | R-037 (`irregularNotation`) | Remove the `[confirm]` on its use by importers | SPEC-012 and SPEC-013 rely on it (R13 m15 (c)). A clarification only. |
| P-09 | R-143/R-144 (style) and a new field | Store the **last-resolved font records** of SPEC-031-R-116 with the document, outside the undo history (refreshed at save, like the save stamps of R-007) | SPEC-031 needs them to report what a missing font was (R15 F-13); SPEC-002 v0.3 R-185 now lists them as variable fields. |
| P-10 | R-143 (style settings), R-073 | Add the style settings of SPEC-031 X-031-01: music fallback font; music text font and music symbol scale per text style; engraving-default overrides with "use font value"; the text-style fields of SPEC-031-R-74 and R-93; confirm that a run's U+000A is the line break | Needed for SPEC-031-R-30, R-35, R-74, R-93 (R15 §5). |
| P-11 | R-131 (pitch relation names), Q-26 | Keep `independent` as the stored name and call it "own pitches" only in the interface | Naming only; SPEC-901-R-163 and SPEC-021 now use `independent` (R16 A-02). Closes Q-26. |
| P-12 | §10.2 (targets) | Add the full validator's time on ORCH-40×300 (SPEC-001-R-196 gives it on RD-1 only) | SPEC-900 chain 6 (PB-048) needs it and marks it `[confirm]` SPEC-001. |
| P-13 | Q-25 (audio tracks) | Unchanged: an audio-track object with sync points belongs in the next SPEC-001 revision or the audio-track specification (ARCH-R-63; DN-23) | Recorded so that it is not lost; nothing to decide now. |

## 4. Register updates for the coordinator

- **PROVENANCE.md:** record R16 (this session; OD-904) as the re-review of A-XREF-1 and A-XREF-2 and as the author of the versions in §5; add ENV-I (OD-907, GitHub Copilot) and ENV-V (the scan environment, OD-903) as R11 asked; correct the A-SPEC-906 row if it still says "running".
- **PROGRESS.md:** R16 done; the 6 Dec leftovers (SPEC-023 R-118 row 10; SPEC-021-R-005 step 0) closed; still open for a later pass: SPEC-031's X-031-04 and X-031-05 (test fonts for SPEC-901, P-031 budget rows and B-FONT benchmarks for SPEC-900), SPEC-012's and SPEC-013's own open minors (for example R12 m5, m9 (d)–(e); R13 m12 to m20), and the `[confirm]` items created here (SPEC-002 C-23, SPEC-010 C-28, SPEC-021 C-21-18, SPEC-023 C-18, SPEC-031 C-031-11, SPEC-050 C-050-14, C-050-15, SPEC-900 C-19).
- **DECISIONS.md:** no new owner item. The 13 proposed SPEC-001 changes (§3) need the owner's approval before SPEC-001 changes; they could be one brief item. OD-904's general question (Q-906-14 for future consistency passes) was answered only for this case; the coordinator may wish to ask the owner for a standing rule.
- **FEATURE_INVENTORY.md:** COM-013, COM-015, COM-047, COM-048 milestone "M01 and every gate" (R11 C-906-17), if not yet done.
- **DEPENDENCIES.md / LEGAL_RISKS.md:** nothing beyond what is already recorded from R11 to R15 (the prompt says these are recorded; not re-checked here). LR-06's `sounds.xml` identifiers note (R12 m22) should be checked as present.
- **Implementation repository:** re-copy to `specs/approved/` the documents changed here, with new hashes (§5). SPEC-001 is not changed. SPEC-906's pins (R-134 `reviewed_version`) should name the versions in §5.
- **Session note:** during this session the harness reported its working directory as the implementation repository (`jubelle-next`, then `jubelle-next/specs/approved`) for a time; R16 did not read, list or write anything there and used absolute paths inside the specification repository only.

## 5. Summary

- **Part A:** 12 entries: 1 Major (A-01, duplicate SPEC-901-R-162), 8 Minor (A-02 to A-09), 3 checked with no change (A-10 to A-12). **No Blocker.** All Major and Minor findings applied.
- **Part B:** 37 items: 30 applied (B-01, B-04, B-20, B-22, B-24, B-27, B-31 and B-32 each with a part left `[confirm]`), 3 left `[confirm]` in full (B-03, B-25, B-30), 2 not applicable or deferred (B-33, B-37), 1 sent to the owner as SPEC-001 proposals (B-35), 1 for the registers (B-36).
- **Proposed SPEC-001 changes:** 13 (§3).
- **Documents changed (all stay Reviewed (agent); every change is a Part A correction or a listed follow-up):** SPEC-002 0.3; SPEC-010 0.5; SPEC-012 0.3; SPEC-013 0.3; SPEC-020 0.6; SPEC-021 0.6; SPEC-023 0.4; SPEC-031 0.3; SPEC-050 0.3; SPEC-141 0.4; SPEC-900 0.5; SPEC-901 0.4; SPEC-906 0.3; ARCHITECTURE 0.5; BENCHMARKS-AND-TESTING 0.5. Not changed: SPEC-001 (approved).
- **Web:** none fetched.
