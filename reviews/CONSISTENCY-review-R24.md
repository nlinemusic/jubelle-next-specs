# Review R24: combined engraving consistency pass (follow-ups of reviews R18 to R23)

| Field | Value |
|---|---|
| Scope | The changes that reviews R18 (SPEC-030), R19 (SPEC-032), R20 (SPEC-040), R21 (SPEC-033), R22 (SPEC-034) and R23 (SPEC-035) listed for **other** documents, plus the `[confirm]` items in those six specifications that name another specification. Same kind of pass as R16 (OD-904). |
| Reviewer | session R24 (fresh agent, not an author of any document changed), reviewer applying fixes |
| Date | 10 Dec 2026 |
| Read | `CLEANROOM.md`; `specs/SPEC-000-process.md`; `reviews/CONSISTENCY-review-R16.md`; the "other documents" sections of the six reviews (and the findings they cite); `PROGRESS.md` 9–10 Dec; §10 and the cited requirements of the six specifications; the requirements to be changed in SPEC-002, SPEC-012, SPEC-013, SPEC-021, SPEC-031, SPEC-050, SPEC-900, SPEC-901, ARCHITECTURE and BENCHMARKS-AND-TESTING, found by search. Nothing outside the specification repository was opened; no past conversation or memory store was consulted. |
| Web | None. No web page was fetched (SMuFL's brace recommendation is cited as R18 recorded it). |
| Result | **No Blocker.** 72 items: 53 applied (7 with a part left `[confirm]`), 2 left `[confirm]` in full, 10 not applicable, 5 to the SPEC-001 list, 2 for the registers. 8 new findings (all Minor; 5 applied, 3 recorded as `[confirm]`). 16 documents changed; all stay **Reviewed (agent)**. Merged SPEC-001 list: **25** proposals (§4). |

Severity: **Blocker** (the document cannot keep its status), **Major** (wrong or contradictory), **Minor** (stale text, missing pointer, small gap).

Status words: **applied** (in the named document and version); **[confirm]** (recorded as an open item, because it needs a design choice no review made); **n/a** (no longer needed, already satisfied, or for a document not yet written); **SPEC-001** (proposal for the owner, §4); **register** (for the coordinator, §5).

## 1. Items from the six reviews

### 1.1 Review R18 (SPEC-030) §4

| # | Item | Status |
|---|---|---|
| I-01 | SPEC-050-R-45: band list replaced by SPEC-030-R-19 (masks above staff lines, below their text; never hiding bands 2 to 4) | applied, SPEC-050 0.4 |
| I-02 | SPEC-050-R-11a: stretchable-glyph list per SPEC-030-R-22 (empty; `brace` only in the reported no-alternates fallback) | applied, SPEC-050 0.4 |
| I-03 | SPEC-050-R-106: stems `floor` only | applied, SPEC-050 0.4 (defaults now cite SPEC-030-R-20) |
| I-04 | SPEC-050-R-106b: "which glyphs" `[confirm]` answered by SPEC-030-R-20 (staff-anchored snap class) | applied, SPEC-050 0.4 |
| I-05 | SPEC-031-R-76: braces from font alternates, uniform scale; stretching only in the reported fallback | applied, SPEC-031 0.4; C-031-11's first part closed |
| I-06 | SPEC-031-R-104: skyline columns hold the extreme of the ink (conservative) | applied, SPEC-031 0.4; resolution noted as adopted by SPEC-035, `[confirm]` kept for SPEC-038 |
| I-07 | SPEC-031-R-34: its table is fallback table 1 of SPEC-030-R-76 | applied, SPEC-031 0.4 |
| I-08 | SPEC-031-R-21's and R-30's `[confirm]`s answered by SPEC-030-R-45, R-46 | applied, SPEC-031 0.4 |
| I-09 | SPEC-900 A.6's `[confirm]` answered by SPEC-030-R-90 | applied, SPEC-900 0.6 |
| I-10 | ARCH §5.5: house styles and presets realised by copying with provenance (m11) | applied, ARCH 0.6 (provenance for house styles cited as proposal P-030-02, since SPEC-001-R-146 records presets only) |
| I-11 | ARCH §5.6: S0/S4 sub-step order and leads per SPEC-030-R-11 | applied, ARCH 0.6 |
| I-12 | SPEC-001 Q-21 settled; remove `[confirm]` from R-115's note at the next revision; P-030-01, -02, -04 | SPEC-001 (§4: S-01, S-02, S-03, S-04) |
| I-13 | DECISIONS/PROGRESS: Q-030-01 withdrawn; owner questions are Q-030-02 to Q-030-04 | register |
| I-14 | Future SPEC-036 to SPEC-039, SPEC-080, SPEC-081 (R-11 leads, EQ thresholds, `braceMaxWidth`, `layoutDefaults.*`, lyric rows, ledger ordinals) | n/a (not yet written; to be in their prompts, §5) |

### 1.2 Review R19 (SPEC-032) §5

| # | Item | Status |
|---|---|---|
| I-15 | SPEC-030 (a): PT-030-03 holds for top and bottom margins only (C-032-10) | applied, SPEC-030 0.3 |
| I-16 | SPEC-030 (b): no S0 setting is font-dependent (C-032-16) | applied, SPEC-030 0.3 R-06 (checked: no S0 setting in SPEC-033, SPEC-034 or SPEC-040 Appendix A accepts `font`) |
| I-17 | SPEC-030 (c): stage style hash over resolved values after `font` resolution and conversion to quanta | applied, SPEC-030 0.3 R-03 |
| I-18 | SPEC-030 (d): the lead declares the unit, SPEC-032-R-10 follows | applied, SPEC-030 0.3 R-11 |
| I-19 | SPEC-031: "default staff space" = "reference staff space" | applied, SPEC-031 0.4 (§4, §5.17); quantum `[confirm]` closed by SPEC-032-R-01 |
| I-20 | SPEC-031-R-56: re-resolution advances the environment epoch (M5) | applied, SPEC-031 0.4 |
| I-21 | SPEC-050: emission per edit in SPEC-050's chain shares | applied, SPEC-050 0.4 R-60 |
| I-22 | SPEC-050: continuous-view placements beyond ±2³⁰ q (m7) | **[confirm]** SPEC-050 C-050-16 (options listed; no review chose one) |
| I-23 | SPEC-050-R-60's "same key as ARCH-R-24" superseded by SPEC-032-R-10's E row | applied, SPEC-050 0.4 |
| I-24 | SPEC-002: reading of RT-42 per (revision, environment epoch) (C-032-07) | applied, SPEC-002 0.4 R-42 |
| I-25 | SPEC-900: B-LAYOUT clears layout caches (C-032-08) | applied, SPEC-900 0.6; also BENCH-T 0.6 (same benchmark defined there) |
| I-26 | SPEC-900: Low Resource layout budget (m2) | applied, SPEC-900 0.6 R-70 |
| I-27 | SPEC-900: X-20 answered by SPEC-032-R-66 | applied, SPEC-900 0.6 |
| I-28 | SPEC-901: reference mode and R-29's oracle independence (m5, C-032-18) | applied, SPEC-901 0.5 R-29 (see N-04) |
| I-29 | SPEC-034, SPEC-035 (then unwritten) obligations | n/a: answered by SPEC-034-R-59 to R-62 and SPEC-035 §5.14; C-032-01, -02 marked answered in SPEC-032 0.3 |
| I-30 | SPEC-082/083 (m11) | n/a (not written) |
| I-31 | SPEC-001: no change; P-032-01 optional | SPEC-001 (§4: S-05) |

### 1.3 Review R20 (SPEC-040) §4

| # | Item | Status |
|---|---|---|
| I-32 | SPEC-021-R-009: convert by SPEC-040-R-33, keeping the override clause (C-040-01) | applied, SPEC-021 0.7 |
| I-33 | SPEC-021-R-136: steps 1–5 replaced by a reference to SPEC-040 §5.2 (C-040-02) | applied, SPEC-021 0.7 (old steps struck through, the document's convention) |
| I-34 | SPEC-030 §5.9 row `accidentals.courtesy.*`: default false provisional until Q-040-01; `custom`; footprints (C-040-11) | applied, SPEC-030 0.3 (R20 said "Appendix A row"; the row is in §5.9, as C-040-11 says) |
| I-35 | SPEC-032-R-10 S0 row and R-26 chain (C-040-13) | applied, SPEC-032 0.3 |
| I-36 | SPEC-012-R-53: no `force-show` when the derived courtesy accidental shows (m3) | applied, SPEC-012 0.4 (the `@print-object="no"` `[confirm]` now cites SPEC-040's `wouldShow`) |
| I-37 | SPEC-013-R-76: SPEC-040 §5.2 in the concert key domain | applied, SPEC-013 0.4; C-13-09 marked answered |
| I-38 | SPEC-901-R-69: resolved-accidentals dump (C-040-12) | applied, SPEC-901 0.5 |
| I-39 | SPEC-083, SPEC-094 | n/a (not written) |
| I-40 | SPEC-001: P-040-01 optional | SPEC-001 (§4: S-13) |

### 1.4 Review R21 (SPEC-033) §4

| # | Item | Status |
|---|---|---|
| I-41 | SPEC-032-R-10 S1 row reach for cross-staff partner staff-bars (M7) | applied, SPEC-032 0.3 (reads and reach) |
| I-42 | SPEC-030-R-11: tie directions in S0 (3), tie endpoints in S4 (2), SPEC-036 may adjust them in S4 (4) (m6) | applied, SPEC-030 0.3 |
| I-43 | SPEC-030: C-033-10 (beamed stem lengths in S4) and C-033-11 (Appendix B roles) | applied, SPEC-030 0.3 (R-02 row; Appendix A rows, including SPEC-033 Appendix B's further roles) |
| I-44 | SPEC-030: EQ-16 threshold 0.3 sp | applied, SPEC-030 0.3 (EQ-16, C-030-16) |
| I-45 | SPEC-035: cross-staff vertices once from exact rationals; D_min with `beams.crossStaffClearance` | n/a: already in SPEC-035 v0.2 (R-41, R-42 (4), R-44, R-91), as R23 §3 confirmed; C-033-06 marked answered |
| I-46 | SPEC-012: `stem none` → hide override on (event, `stem`) in every layout (m7, P-033-01) | applied, SPEC-012 0.4 R-67 (from M06); later layouts **[confirm]** C-12-13 (N-01) |
| I-47 | SPEC-012: non-representable beamings `approximated` (M5) | applied, SPEC-012 0.4 R-73 |
| I-48 | SPEC-036 (m5, m6) | n/a (not written) |
| I-49 | SPEC-901: resolved-notation dump (C-033-12) | applied, SPEC-901 0.5 |

### 1.5 Review R22 (SPEC-034) §4

| # | Item | Status |
|---|---|---|
| I-50 | SPEC-030 division table: courtesy clefs, keys, meters → SPEC-034; SPEC-035 keeps staff lines (m7, C-034-03) | applied, SPEC-030 0.3 (R-01 S4 row, R-02, R-11 S4 (1)); SPEC-040 0.3 §1.2 |
| I-51 | SPEC-030 registry: SPEC-034 Appendix A incl. `spacing.noteToBarline`; `durationRatio`, `quarterSpace`, `minimumGap` | applied, SPEC-030 0.3 (§5.9 rows and a note on the detailed appendices, which are the registry entries under R-40) |
| I-52 | SPEC-030 `breaking.method`: `totalFitLockedSegments` identical to `totalFit` (m11) | applied as a note; whether the value stays is **[confirm]** C-034-04 (unchanged) |
| I-53 | SPEC-032-R-41: DP values as lexicographic tuples, δ componentwise (M1); C-032-01 answered | applied, SPEC-032 0.3 (with the reason the cutoff stays exact) |
| I-54 | SPEC-035: A(i) depends only on the start position; staff lines under courtesy items | n/a: already SPEC-035-R-20 and R-30 |
| I-55 | SPEC-001: P-034-01 to P-034-03 needed, P-034-04 not | SPEC-001 (§4: S-08 to S-10) |
| I-56 | SPEC-082 (m9), SPEC-037/041 (M6) | n/a (not written) |
| I-57 | Coordinator: Q-034-01 summary (Apply Part Layout decision, m12); DN-20 package option (c) | register |

### 1.6 Review R23 (SPEC-035) §6

| # | Item | Status |
|---|---|---|
| I-58 | SPEC-032-R-10 S5b row and S7 reads; R-43 bounds from S0–S2; R-43a by SPEC-035-R-85; R-33 tempo in force; §8 S5b row (C-035-06) | applied, SPEC-032 0.3; the BB-18×200 figure of the S5b row (≤ 0.2 ms, the ORCH figure reused) is **[confirm]** C-032-13, since SPEC-035 gave only ORCH's; reserves reduced by 0.2 ms each, totals unchanged |
| I-59 | SPEC-030 R-02 courtesy row; EQ-18 wording as SPEC-035 §5.14; `pages.firstPageSide` registry row | applied, SPEC-030 0.3 |
| I-60 | SPEC-040 §1.2 courtesy items → SPEC-034 (C-035-05) | applied, SPEC-040 0.3 |
| I-61 | SPEC-900 A.6: staff distances of the reference styles; ORCH-40's 5 mm staff | distances applied, SPEC-900 0.6; the staff height **[confirm]** SPEC-900 C-20 (changing a reference style is not a reviewer's choice; 4 mm proposed) |
| I-62 | SPEC-033: S1 upper bound of D_min (C-035-02) | **[confirm]** SPEC-033 C-033-18 (design work for SPEC-033) |
| I-63 | SPEC-081, SPEC-038, SPEC-041, SPEC-085 | n/a (not written) |
| I-64 | SPEC-001: nothing required; P-035-01, -02 optional | SPEC-001 (§4: S-11, S-12) |

### 1.7 `[confirm]` items of the six specifications that name another specification

| # | Item | Status |
|---|---|---|
| I-65 | SPEC-030 C-030-02 (rounds), C-030-13 (quantum), C-030-15 (brace width), C-030-16 (thresholds); R-30's quantum `[confirm]` | applied (updated with SPEC-032-R-01, SPEC-035's proposals; C-030-13 closed) |
| I-66 | SPEC-032 C-032-01 to -04, -07, -08, -10, -16 to -20 | applied (marked answered or applied; C-032-19's second half → SPEC-050 C-050-16) |
| I-67 | SPEC-033 C-033-06, -10, -11, -12; Appendix B heading | applied (marked) |
| I-68 | SPEC-034 C-034-03, -05, -06; §10.4 | applied (closed; C-034-05 moved to SPEC-033 C-033-19 **[confirm]**) |
| I-69 | SPEC-035 C-035-04 (frame before a mid-flow bar a forced S3 boundary) | applied in SPEC-034-R-55 (N-03); the meaning of the stored "frame break" kind stays **[confirm]** (also §4 S-14) |
| I-70 | SPEC-035 C-035-05, -06, -15; §5.14 rows | applied (marked) |
| I-71 | SPEC-040 C-040-01, -02, -06, -11, -12, -13, -15 | applied (marked answered or applied) |
| I-72 | SPEC-034 C-034-04, C-034-08, C-034-09, C-034-12; SPEC-035 C-035-03, -08 to -13; SPEC-032 C-032-05, -06, -11, -14; SPEC-033 C-033-05, -07 | n/a: name documents not yet written (SPEC-036 to SPEC-039, SPEC-041, SPEC-08x, SPEC-091) or SPEC-031's own glyph-name list, unchanged here |

*Counting.* 72 rows: 53 applied (7 of them with a part left `[confirm]`: I-46, I-52, I-58, I-61, I-66, I-68, I-69), 2 left `[confirm]` in full (I-22, I-62), 10 not applicable (I-14, I-29, I-30, I-39, I-45, I-48, I-54, I-56, I-63, I-72), 5 sent to the SPEC-001 list (I-12, I-31, I-40, I-55, I-64), 2 for the registers (I-13, I-57). Some changes were asked for by two reviews (the SPEC-030 courtesy row by R22 and R23; C-032-01 by R19 and R22); each is one row here.

## 2. New findings

| # | Severity | Location | Finding | Fix | Status |
|---|---|---|---|---|---|
| N-01 | Minor | SPEC-012-R-67 (with R21 m7) | A `stem none` imported as per-layout hide overrides reaches only the layouts that exist at import; a part or custom layout created later shows stems. | Record; options: copy item-level hide overrides of the full score into new layouts, or accept. | **[confirm]** SPEC-012 C-12-13 |
| N-02 | Minor | SPEC-030-R-01 S4 row, R-11 S4 (1) | Besides R-02's row (the requested change), the stage table and the sub-step list also omitted courtesy items from SPEC-034's S4 work, so the division would still have been inconsistent. | Added to both. | applied, SPEC-030 0.3 |
| N-03 | Minor | SPEC-034-R-55 vs SPEC-035-R-70 | SPEC-035 makes a frame placed before a mid-flow bar a forced S3 boundary, but SPEC-034's list of forced positions named only stored frame **breaks** (M R-116), not frames placed before a bar (M R-124). Without it S3 could put a system across a frame. | Added the position to R-55 (a frame is a page item between systems; no other reading is possible). The meaning of the stored "frame break" kind stays `[confirm]`. | applied, SPEC-034 0.3, SPEC-035 0.3 |
| N-04 | Minor | SPEC-901-R-29 | R-29 both names from-scratch recomputation as an oracle and forbids shared code; for layout the oracle is the same build in reference mode. | Stated that reference mode is the oracle for incremental = from scratch only (it checks the reuse machinery it does not execute), never for engraving correctness, which verified goldens and independent readers establish. | applied, SPEC-901 0.5 |
| N-05 | Minor | SPEC-030-R-30 | Still said the quantum was SPEC-032's `[confirm]`, though SPEC-032-R-01 settles it. | Cited SPEC-032-R-01. | applied, SPEC-030 0.3 |
| N-06 | Minor | SPEC-021 Q-21-20 | The owner question proposes spellings by R-136's key window, which is now superseded by SPEC-040 §5.2. The question was not changed (owner questions are not changed in this pass). | The coordinator should check whether Q-21-20 is now answered by, or duplicates, SPEC-040's own questions before the next owner brief. | register (§5) |
| N-07 | Minor | SPEC-900 A.6 | ORCH full scores at 5 mm cannot fit 40 staves on 11 × 17 in with SPEC-035's floors (R23's arithmetic): every ORCH benchmark would report overflow. | Record with the proposal 4 mm. | **[confirm]** SPEC-900 C-20 |
| N-08 | Minor | SPEC-050-R-02 vs SPEC-032-R-63 | Continuous-view behaviour beyond ±2³⁰ q undefined. | Record with options. | **[confirm]** SPEC-050 C-050-16 |

Also noted, no change needed: SPEC-030-R-22 still says `braceFlat` is used "only if SPEC-035 adopts it"; SPEC-035 does not adopt it, which C-030-15 now records. R16's P-10 (style settings for SPEC-031) is largely made unnecessary by SPEC-030-R-44 and R-46, which say no SPEC-001 change is needed (merged in §4).

## 3. Documents changed

| Document | Version | Changes (all listed follow-ups or N-items; status unchanged, **Reviewed (agent)**) |
|---|---|---|
| SPEC-002 | 0.3 → 0.4 | R-42 (I-24) |
| SPEC-012 | 0.3 → 0.4 | R-53, R-67, R-73, C-12-13 (I-36, I-46, I-47, N-01) |
| SPEC-013 | 0.3 → 0.4 | R-76, C-13-09 (I-37) |
| SPEC-021 | 0.6 → 0.7 | R-009, R-136 (I-32, I-33) |
| SPEC-030 | 0.2 → 0.3 | R-01, R-02, R-03, R-06, R-11, R-30, §5.9, EQ-16, EQ-18, PT-030-03, Appendix A, §10.2 (I-15 to I-18, I-34, I-42 to I-44, I-50 to I-52, I-59, I-65, N-02, N-05) |
| SPEC-031 | 0.3 → 0.4 | §4, §5.17, R-21, R-30, R-34, R-56, R-76, R-104, C-031-11 (I-05 to I-08, I-19, I-20) |
| SPEC-032 | 0.2 → 0.3 | R-10, R-26, R-32, R-33, R-41, R-43, R-43a, R-63, §8, §10.2 (I-35, I-41, I-53, I-58, I-66) |
| SPEC-033 | 0.2 → 0.3 | §10.2 (C-033-06, -10 to -12 marked; new C-033-18, C-033-19), Appendix B heading (I-62, I-67, I-68) |
| SPEC-034 | 0.2 → 0.3 | R-55, §10.2, §10.4 (I-68, I-69, N-03) |
| SPEC-035 | 0.2 → 0.3 | R-70, §5.14, §10.2 (I-69, I-70) |
| SPEC-040 | 0.2 → 0.3 | §1.2, §10.2 (I-60, I-71) |
| SPEC-050 | 0.3 → 0.4 | R-11a, R-45, R-60, R-106, R-106b, C-050-16 (I-01 to I-04, I-21 to I-23) |
| SPEC-900 | 0.5 → 0.6 | R-70, B-LAYOUT, X-20, A.6, C-20 (I-09, I-25 to I-27, I-61, N-07) |
| SPEC-901 | 0.4 → 0.5 | R-29, R-69 (I-28, I-38, I-49, N-04) |
| ARCHITECTURE | 0.5 → 0.6 | §5.5, §5.6 (I-10, I-11) |
| BENCHMARKS-AND-TESTING | 0.5 → 0.6 | B-LAYOUT row (I-25) |

Not changed: SPEC-001 (approved, OD-901). No requirement was renumbered; no owner question was changed or answered; no budget value was loosened (SPEC-032 §8's S5b row is taken from its reserves).

## 4. Proposed changes to SPEC-001 (for the owner)

One deduplicated list: R16 §3's 13 items (kept with their IDs P-01 to P-13) merged with this pass's (IDs S-01 to S-14). SPEC-001 v0.4 is Approved (owner); every item needs the owner's approval. None blocks M06; each has a fallback in the requesting specification. "Needed" = a requesting review says SPEC-001 lacks something; "optional" = useful, not required; "wording" = clarification only.

| # | Kind | Requirement affected | Proposed change | Reason and source |
|---|---|---|---|---|
| P-01 | optional | R-116 | Break origin `import` | Distinguish MusicXML layout hints from the user's breaks (SPEC-012-R-97; R12). |
| P-03 | optional | §5.11 | Guitar bend, hammer-on, pull-off, tapping; optionally half-muted, harmon-mute, "salzedo", fermata over a barline | Owner's guitar parts (NOT-025); SPEC-012-R-74, R-86 (R12). Owner's call which. |
| P-04 | optional | R-120 | Hide a staff over a range of bars | MusicXML `print-object` over a range (SPEC-012-R-97; R12). |
| P-05 | wording | R-025 | Playback key is a 0-based MIDI note number | SPEC-012-R-133, SPEC-013 (R12 M7). |
| P-06 | optional | R-101 | Input source `imported` for recorded-tempo takes | SPEC-013-R-27 (R13 m15 (a)). |
| P-07 | optional | R-007 or new | Record an import's source kind and options | Re-import, reporting (SPEC-013-R-101; R13 m15 (b)). |
| P-08 | wording | R-037 | Remove the `[confirm]` on `irregularNotation` for importers | SPEC-012, SPEC-013 rely on it (R13 m15 (c)). |
| P-09 | needed | R-143/R-144, new field | Store last-resolved font records with the document, outside undo, refreshed at save | SPEC-031-R-116 (R15 F-13); SPEC-002-R-185. |
| P-10 | probably not needed | R-143, R-073 | R16 proposed adding SPEC-031's style settings. **SPEC-030-R-44 and R-46 (Reviewed, R18) say no SPEC-001 change is needed**: they are registry settings in the typed style dictionary. Left: only confirming that a run's U+000A is the line break. | R15 §5; superseded in part by SPEC-030 (R24). The owner may drop it. |
| P-11 | wording | R-131, Q-26 | Keep `independent` stored, "own pitches" in the UI; closes Q-26 | R16 A-02. |
| P-12 | optional | §10.2 | Full-validator time on ORCH-40×300 | SPEC-900 chain 6 (PB-048). |
| P-13 | note | Q-25 | Audio-track object: next revision or the audio-track spec | ARCH-R-63; DN-23. Nothing to decide now. |
| S-01 | wording | R-115 (note) | Remove the `[confirm]` from R-115's note: Q-21 (order of layout settings and engraving rules) is settled by review R18 with R-115's order unchanged | R18 M1; SPEC-030-R-51. |
| S-02 | optional | engraving rules (§5.15.6) | **P-030-01** Optional layout scope on an engraving rule (all, full score only, parts only, listed layouts) | SPEC-030-R-51's mitigation (R18). |
| S-03 | optional | R-146 | **P-030-02** Generalise `appliedPreset` to an applied-style record (kind, name, ID, version, date) for presets, house styles and style files | "Where does this value come from?" naming the house style (SPEC-030; ARCH 0.6 §5.5). |
| S-04 | conditional | players / presentation | **P-030-04** Per-player field for doublings on one staff, only if SPEC-080 finds it must be stored | R1 m21; SPEC-030 §10.3. |
| S-05 | optional | R-176 | **P-032-01** "annotation-only" dirty layout scope in the change summary, only if C-032-09 finds the summary insufficient | SPEC-032 §10.3; SPEC-141-R-72. |
| S-06 | merged, probably not needed | R-048, R-121, R-213 | **P-033-01 with R16's P-02** (stemless notes). R16 proposed a stem direction `none`. SPEC-033 and review R21 m7 found **no change needed**: a hide override on the derived key (event ID, `stem`) under M R-121/R-213 does it (SPEC-033-R-23 item 6; SPEC-012 0.4 R-67). Only if the owner's model review finds that R-213 does not cover parts of a stored element: an event flag `stemless`. | SPEC-033 §10.3; R12 m16; R21 m7. |
| S-07 | — | R-117 | (P-034-04, system lock wording) **not needed** (R22 m10); listed so it is not raised again | SPEC-034 §10.3. |
| S-08 | needed | R-117, R-119 | **P-034-01** Bars-per-system range: fields (start bar ID, end bar ID, min, max), anchored like locks under R-119; "Measures per system N" stores min = max = N | SPEC-034-R-55 (R22 m10). |
| S-09 | needed | R-117, R-119 | **P-034-02** Keep-together range: fields (start bar ID, end bar ID), "no system break inside", anchored under R-119 | SPEC-034-R-55; SPEC-035-R-83 uses it at page level (R22 m10). |
| S-10 | needed | R-117 | **P-034-03** Width factor: exact ratio in thousandths, 100–10 000 | SPEC-034 S2 (R22 m10). |
| S-11 | optional | R-120 | **P-035-01** Per-system staff visibility override anchored to a bar ID | SPEC-035 §10.3 (hide-empty exceptions). Related to P-04 (range hiding); the owner may take them together. |
| S-12 | optional | R-124 | **P-035-02** `auto` frame height | SPEC-035 §10.3. |
| S-13 | wording | R-056 | **P-040-01** Read "via the spelled interval" as including the written key's enharmonic adjustment (M R-111) | SPEC-040-R-33 (R20 M2); SPEC-021 0.7 R-009 now cites it. |
| S-14 | wording | R-116, R-124 | Meaning of the stored "frame break" kind beside frames placed before a bar (treated by SPEC-035 as no page effect; SPEC-034-R-55 now forces a system boundary at any frame placed before a mid-flow bar) | SPEC-035 C-035-04 (R24 N-03). |

Total: 26 rows = **25 proposals** (12 kept from R16, R16's P-02 merged into S-06, 13 from this pass) plus S-07, recorded only as not needed. Needed: P-09, S-08, S-09, S-10. Wording only: P-05, P-08, P-11, S-01, S-13, S-14.

## 5. Register updates for the coordinator

- **PROVENANCE.md:** record R24 (this session) as the combined engraving consistency pass under OD-904, and as author of the versions in §3.
- **PROGRESS.md:** R24 done; the follow-ups of R18 to R23 closed except the `[confirm]` items created or kept here: SPEC-012 C-12-13; SPEC-032 C-032-13 (BB S5b figure); SPEC-033 C-033-18, C-033-19; SPEC-034 C-034-04; SPEC-035 C-035-04 (frame-break kind); SPEC-050 C-050-16; SPEC-900 C-20. Still open from R16: SPEC-031 X-031-04 and X-031-05 (test fonts for SPEC-901; P-031 rows and B-FONT benchmarks for SPEC-900), not in this pass's sources.
- **DECISIONS.md:** no new owner decision and no owner question changed. (a) Q-030-01 withdrawn (settled technically by R18); SPEC-030's owner questions are Q-030-02 to Q-030-04 (Q-030-04 restates DN-20). (b) The SPEC-001 list (§4) replaces R16's 13 as one brief item for the owner. (c) For the owner brief: Q-034-01's summary should mention the 14 Nov Apply Part Layout decision (R22 m12); the DN-20 package should explain option (c) (`totalFitLockedSegments` gives the same result as `totalFit`, R22 m11, C-034-04). (d) Q-21-20 may be answered by or duplicate SPEC-040's questions (N-06). (e) Q-040-01 remains the main engraving default question; every specification now carries "off until answered".
- **FEATURE_INVENTORY.md:** none.
- **Prompts of later specifications:** SPEC-036 (ties m5, m6; endpoint adjustment in S4 (4)), SPEC-037/039/041 (text extents, hyphens across barlines, M07 S1 heights, items between staves), SPEC-038 (rounds, clearances, skyline resolution), SPEC-080/081 (`layoutDefaults.*`, big-band house style from SPEC-035 Appendix B, title band, B4), SPEC-082/083 (C-034-08, m11, shared-staff accidentals), SPEC-085 (turn summary), SPEC-091, SPEC-094: the items in §1 marked n/a for unwritten documents.
- **Implementation repository:** re-copy the 16 documents of §3 to `specs/approved/` with new hashes; SPEC-001 unchanged. SPEC-906 pins (`reviewed_version`) should name these versions.
- **Session note:** during this session the harness twice reported its working directory as an implementation location (`/home/claude/jn-t01`, then `/home/claude/jubelle-next`). R24 did not read, list or write anything there; every command used absolute paths inside the specification repository.

## 6. Summary

- **No Blocker.** 72 items: 53 applied (7 partly `[confirm]`), 2 `[confirm]`, 10 n/a, 5 to SPEC-001, 2 for the registers. 8 new Minor findings: 5 applied, 3 `[confirm]`.
- **Technical points settled here** (no owner decision): no font-dependent setting in S0's footprint; stage style hash over resolved values; lexicographic DP tuples keep the convergence cutoff exact; reference mode is the oracle for incremental = from scratch only; a frame placed before a mid-flow bar forces a system boundary; S5b BB figure provisionally equal to ORCH's.
- **Web:** none fetched.
