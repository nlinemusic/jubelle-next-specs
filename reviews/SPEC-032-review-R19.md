# Review R19: SPEC-032 (layout pipeline, caching and incremental layout), v0.1 Draft

| Field | Value |
|---|---|
| Reviewer | R19, fresh specification agent (not the author) |
| Session | `sessions/2026-12-09-R19-review-SPEC-032.prompt.md` |
| Date | 9 Dec 2026 |
| Reviewed | `specs/SPEC-032-layout-pipeline-incremental.md` v0.1 (Draft), against `sessions/2026-12-09-A-SPEC-032-layout-pipeline.prompt.md` |
| Checked against | SPEC-030 v0.2 (§5.1 R-01 to R-11, §5.3 R-30 to R-32, R-54, R-76, R-106, R-120 to R-122, §5.13, §10.2); SPEC-001 v0.4 (R-155, R-176 to R-178, R-183, R-184); SPEC-002 (R-21, R-22, R-24, R-36, R-38, R-40, R-42 to R-44, R-116, R-119, R-122 to R-125, R-133, R-134, R-149 to R-152); SPEC-020 (R-06, R-09); SPEC-031 (R-06, R-07, R-56, R-98 to R-100, R-103, R-126); SPEC-050 (R-01, R-32, R-32a, R-33, R-35, R-42a, R-60, R-63 to R-67, INV-01, T-10, T-11); SPEC-141 (R-72, R-93); SPEC-900 (PB-001 to PB-034, PB-114, PB-120, R-63, R-70, R-71 chains 1 to 4, X-20, C-06, C-19); SPEC-901 (R-27 to R-29, R-54, R-55); ROADMAP §M06; DECISIONS DN-20 |
| Web pages fetched | none |
| Outcome | 1 Blocker, 8 Major, 11 Minor. All Blocker and Major fixes, and all Minor fixes, applied in SPEC-032 v0.2. No Blocker remains: status set to **Reviewed (agent)**. |

## 1. Summary

The draft is well built: it treats layout as a pure function and caching as memoisation with recorded traces and early cutoff, which is the right frame for "incremental equals fresh", and it covers every SPEC-030 assignment to SPEC-032. The quantum agrees with SPEC-030, SPEC-031 and SPEC-050. Clean-room hygiene is good: every technique is cited from public computer-science literature, and no notation program's internals appear.

The serious problems are in the parts that make it fast:
- the **convergence cutoff** for total-fit breaking leaves a cached DP table that is not the fresh table, so the *next* edit can choose wrong breaks (Blocker B1);
- the start and end of the recomputed range for both breaking methods are defined too narrowly (M1, M2);
- the trace mechanics (check order, granularity, equality by hash) don't support the locality the budgets assume, and one case is unsound (M3);
- several inputs can change without anything being stamped: score-level objects such as instrument names (M4), font re-resolution, which is not a commit (M5), and scale inputs missing from the traces (M6);
- page layout can feed back into earlier stages without a contract (M7);
- the first-page budget with `totalFit` contradicts the full-layout budget (M8).

Each has a fix that keeps the design, and all fixes are applied.

## 2. Findings

Severity: **Blocker** (the spec as written gives wrong results or can't meet a MUST), **Major** (a correctness or completeness gap that the stage authors or the implementation would hit), **Minor** (an error or unclear point that doesn't change the design).

### B1 (Blocker). The convergence cutoff corrupts the cached DP table for later edits
**Location:** R-41 item 2; R-10 S3 row ("writes the DP table"); INV-02; T-032-08(b).
**Problem:** when the recomputation stops at j because every state in the window is shifted by δ, the stored values `best[i]` for i ≥ j stay at their old values, which now differ from the fresh values by δ. Item 1 then reuses `best[i]` for i < k on the *next* edit. If that edit's k lies beyond j, the reused prefix mixes fresh values (before j) and stale values (from j onwards, off by δ). A window that straddles j compares values on two different bases and can pick a different argmin from a fresh layout. So "incremental = fresh" (R-51) fails on the second edit, and INV-02 (every valid cached result equals its fresh computation) is false for S3 straight after the first edit. T-032-08(b) ("run with and without the cutoff") checks single edits and would not see it. Also:
- W is defined from `barsPerSystemMax` or minimum widths, without saying that it must hold for the *new* revision. Narrower bars after an edit can raise it, and locked ranges and the overflow fallback (S-030-R-10: a too-wide bar is still a feasible system) can exceed it.
- The DP table is listed as an S3 output, so if it were part of the compared output, S3's early cutoff would almost never fire.

**Fix (applied):** R-41 item 2 now requires the shift to be recorded as a **pending offset** (start position, δ), composed over edits. Values are read as stored value plus offset, and offsets are folded in when that part is recomputed. The table *as read* MUST equal the fresh table exactly. The old values in the convergence test are read with their offsets. Unreachable states must be unreachable in both tables. W must be a bound valid for the current revision, including locks and the overflow fallback; without one, the cutoff must not be used. The DP table and offsets are auxiliary skeleton state, not part of S3's compared output (see M3). INV-02 applies to the table as read. T-032-08 now runs edit **sequences** with the cutoff on and audits the table after each edit.

### M1 (Major). The start k and end m of the recomputed DP range only consider S2 summaries
**Location:** R-41 (k, m), R-42.
**Problem:** a break position's costs also read stored breaks, locks, keep-togethers and bars-per-system ranges anchored inside the segment, and the available width per system state. They can also read data on both sides of a break: the system-start extra of the bar after it, and a break penalty that depends on the next bar (a tie into it). A lock added mid-segment, or a change of a bar's start extra, would leave `best[i]` for some i < k stale. A change to a segment-wide S3 input (S3 style hash, `breaking.method`, available widths) must recompute the whole segment.
**Fix (applied):** R-41 now defines k as the smallest position whose cost terms read any changed position-indexed input, and m as the largest such position. SPEC-034 must declare, per cost term, which positions it reads. Any change to a segment-wide input sets k = 0 and turns the cutoff off for that plan. R-42 uses the same k and m.

### M2 (Major). `firstFit` restarts one system too late
**Location:** R-42.
**Problem:** greedy breaking ends system t − 1 because the *next* bar (the first bar of system t) did not fit. That decision read the first bar of system t. If k is that bar and it gets narrower, system t − 1 must absorb it, but R-42 restarts at the system containing k and never revisits t − 1. The result differs from a fresh `firstFit` run.
**Fix (applied):** restart at the start of the earliest system whose break decision read any position in [k, m]. That is the system containing k, or the one before it when k is a system's first position, or when the declared cost reads reach back. The re-join rule is unchanged. INV-07's wording now names "the system containing the edited bar after the edit", which matches SPEC-030 EQ-11.

### M3 (Major). Trace validity: check order, granularity, and equality by hash
**Location:** §4 "Trace", R-12, R-14, R-23, R-27, R-33, R-41 item 4, PT-032-10.
**Problems:**
1. **Order.** R-23 says a candidate with a valid trace is reused, but not *when* validity is checked. A trace entry naming an earlier-stage result can only be checked once that result has been brought up to date for the target revision (the "verifying traces" discipline of Mokhov et al.). Otherwise a dependant can be checked against a stale earlier result.
2. **Granularity.** Traces record "earlier-stage result read (with its output hash)" for a whole unit, but several units are large:
   - P is one unit per layout;
   - S3 is one unit per break segment, usually the whole flow;
   - S2 results contain both the summary S3 reads and the columns S4 reads.

   Any change anywhere in P or in a segment's breaks would change that unit's hash and invalidate every system that read it. That contradicts R-41 item 4, R-33 (furniture-only re-runs) and PT-032-10 (≤ 1 system).
3. **Equality by hash.** R-27 rightly forbids deciding equality by hash, but trace validity compares output hashes. A recomputed result whose bytes differ while its hash collides would leave its dependants "valid". The probability is negligible, but it is the one place where the design's own rule is broken.
4. **Finding candidates for non-local inputs.** R-23 finds candidates "by reach", which works for bar-local inputs. Style hashes, the font footprint, prefix values (R-33), system contexts and the environment (M5) are not located by distance.

**Fix (applied):**
- R-14: a result exposes named **parts**, each with its own **changed-at stamp** (the revision and environment epoch at which its canonical bytes last changed). The minimum parts are listed: per-staff and per-system parts of P; S2 summary vs columns; S3 membership per system vs the auxiliary DP table.
- R-12 and the §4 Trace definition: trace entries for earlier results and contexts record (unit, part, changed-at).
- R-27: equal bytes keep the old changed-at; anything else, including a recomputation with no resident old copy, gets the target's stamp. Hashes stay only as a fast inequality test.
- R-23: validity is checked in dependency order. Non-local inputs are found through a **reverse dependency index** (input → dependant units), kept in the skeleton.

### M4 (Major). Score-level objects are not mapped to input units, so their dependants are never stamped
**Location:** R-20.
**Problem:** R-20 stamps dirty music regions, layout data, style and annotation data. A change summary's touched objects also include non-region objects that layout reads:
- players, instruments and their long and short names, transposition, staff definitions (lines, type, clef), flow properties;
- score metadata used by frame text and header and footer tokens (title, composer, part name).

An instrument-name edit would leave stale names in system furniture (S4 sub-step 5) and stale available widths in S3 (the name indent), and a title edit would leave stale frames and headers. SPEC-001-R-176 gives touched objects with property IDs and metadata flags, so the information is available. The spec doesn't use it.
**Fix (applied):** new R-20 item 5 maps each of these object kinds to an input unit and stamps it. New item 6 is a **catch-all**: any touched object kind without a mapping stamps a document-wide input unit that every unit reads, so stamp sufficiency (T-032-04) holds by construction and an unmapped kind costs only speed.

### M5 (Major). Font re-resolution is not a commit, so it never reaches layout
**Location:** R-21 ("no special path"), R-25, R-51.
**Problem:** SPEC-031-R-56 re-resolves fonts when a new catalogue is published, when a font finishes validation, or when the system part of the catalogue arrives after a document opened (SPEC-031-R-06). None of these is a document commit. R-21 lets layout be reached only by change summaries, so the layout would keep the old faces until the next unrelated edit. RT-42 ("results of different revisions") and R-51's `fresh(s)` also ignore the font resolution, which is an input of the layout function (SPEC-030 DP2: "fonts").
**Fix (applied):** a new concept, the **environment** (the document's font resolution, and any other non-document input a stage may read), with a monotone **environment epoch** per document. R-21 now names a change of environment epoch as the second, and only other, trigger. R-25 stamps changed font roles with the new epoch. Plans, layout states, publication (INV-05) and R-51 are defined per (revision, epoch), and `fresh` is the fresh layout of (s, environment).

### M6 (Major). Scale and font-derived inputs are missing from the traces
**Location:** R-10 table (S1, S2, S3 and P rows), R-25, R-28, R-47 reasoning, §8 benchmark note.
**Problem:**
1. **Staff size factor.** SPEC-031-R-98 and R-126 and S-030-R-31 convert every music metric and every staff-space style value of a staff with size factor f through E_f = round(4096 f). The S1 row doesn't list f. A staff override changing f is caught by R-29's "every unit of that staff", but the reads table, which leads copy into their declarations, is incomplete.
2. **Reference staff space.** S-030-R-31 converts **millimetre** style values with the reference staff space s. Any stage reading an mm-valued setting depends on s, not only units with point-sized text. Page setup (mm) gives S3's available width in quanta, so a staff-size change must reach S3. The stage style hash (S-030-R-03, "resolved values") must therefore be taken over values *after* conversion, or the trace must carry s.
3. **Font-dependent settings.** A setting whose value is `font` (S-030-R-41 item 6, R-76; SPEC-031-R-103) resolves to the music font's engraving default. P's resolved-style view therefore reads the music font and `engraving.fallbackTable`, and P's row lists neither. A font change would leave unchanged the style hashes of stages that read a `font`-valued setting but no glyph.
4. **S3 has no font footprint.** Its available widths include the instrument-name indents, which are text widths in a text font (SPEC-035).

The "music shapes are shared even when the part's staff size differs" reasoning of R-47 holds only for units that read no mm or pt value.
**Fix (applied):**
- new R-25a **Scale and font-derived inputs**;
- R-10 rows extended (S1: E_f and s where read; S3: inputs of available widths, font footprint of the name text styles; P: music font face key and fallback table);
- R-28: stage style hashes are over resolved values after `font` resolution and conversion to quanta in their scope;
- R-47 reasoning qualified;
- [confirm] SPEC-030 that no S0 setting is font-dependent (else R-25's "S0 never invalidated by a font change" fails).

### M7 (Major). Page layout can feed back into earlier stages, and page breaking after a height change has no restart and re-join rule
**Location:** R-10 S3 and E rows, R-43, §10.2 C-032-02.
**Problems:**
1. **Available width.** S3 reads "available width per system position" from SPEC-035. If that width depends on page placement (left and right pages with unequal text widths, or a system's position on its page), S3 depends on S7, which depends on S3: a cycle that the pipeline order of SPEC-030-R-01 does not allow and that no round of R-15 covers.
2. **Vertical justification inside systems.** If S7 changes staff distances *inside* systems to fill a page, a system block's content depends on its page. The E row reads only S4 to S6 results for system blocks, so after a page-fill change the reused block would be stale.
3. **Restart and re-join.** R-43 makes page breaking prefix-decidable but never says how far S7 recomputes after a height change, or how page units are cut off. A system that grows on page 3 pushes systems onto later pages. Without a stated re-join condition (same starting system, same page state: number parity, template), "page breaks after a height change" are correct only if S7 recomputes to the end every time. R-10's S7 reach also cites the wrong requirement (see m3), and pages can be shared between flows (SPEC-030-R-08 allows a flow not to start a new page), so a sequence "per flow" is wrong.

**Fix (applied):**
- R-43 extended: available width MUST be a function of data known before S3 (flow, system index in the flow, page setup, names), never of page placement; any within-system stretch from S7 MUST be an input of that system's E (and of S6 if SPEC-038 reads it), recorded in their traces, with [confirm] SPEC-035 C-032-02.
- New R-43a, incremental page breaking: restart at the page holding the first changed system, re-join when a page starts at an old page's first system with the same page state; the page-break sequence runs per layout.

### M8 (Major). The `totalFit` first-page budget contradicts the full-layout budget, and X-20 is not really answered
**Location:** R-66, PT-032-05, PT-032-04, §5.11 (X-20 row).
**Problem:** with no stored breaks (the usual case), a flow is one break segment, so R-66 step 1 is "S0 to S2 of the whole score". PT-032-04 budgets S0 + S1 + S2 for the whole of ORCH-40×300 at 150 + 250 + 100 = 500 ms, yet PT-032-05 allows 180 ms for the same work, inside chain 4's 300 ms first-page share. As written, either PB-020 and chain 4 are missed with `totalFit` or the per-stage figures are wrong. SPEC-900 X-20 asked SPEC-032 to show the first page *without* the whole score, or to re-divide. The draft does neither.
**Fix (applied):** R-66 now uses **survivor-path merging**, the technique of the on-line Viterbi algorithm (Šrámek, Brejová and Vinař, "On-line Viterbi algorithm for analysis of long biological sequences", WABI 2007; the DP is the same shortest-path recurrence):
- S0 to S2 are produced in bar order, and S3 runs forward as they arrive;
- once every state in the current window has a back-pointer chain through one common break b at or after the end of page 1 (plus S7's look-ahead), the optimal path from the segment's end must pass through b, so the systems before b are final and equal to the fresh result;
- S3's result exposes this "final prefix" as a part (M3), so page 1 can be published as complete for its revision (RT-42).

If no merge occurs before the segment's end, page 1 waits for the whole segment. PT-032-05 now budgets "S0 to S2 up to the merge point". How soon merging happens on real scores is [confirm] at M06 (C-032-13). This is a technical point settled here, not an owner decision.

### Minor findings (all applied)
- **m1.** PT-032-04's stage figures add up to 910 ms against a stated total of 900 ms. S4 to S6 are reduced to ≤ 340 ms.
- **m2.** R-48 sets the Low Resource layout budget at 128 MB (50 % of 256 MB). SPEC-900-R-70 requires ≤ 50 % of the Automatic *values*, and the Automatic value on ORCH-40×300 is PB-114's 200 MB, so 100 MB. Changed to "128 MB, and never more than 50 % of the Automatic profile's PB-114/PB-120 values for the document (100 MB on ORCH-40×300)".
- **m3.** The R-10 S7 row's reach cites "R-42" (first-fit), which should be R-43/R-43a. "Per flow" is now "per layout" (M7).
- **m4.** R-01 reasoning (2) says a power of two makes sp ↔ q "exact for every thousandths value whose denominator divides 1 024". A thousandths value v converts as v × 128 / 125, which is exact only when 125 divides v. Reworded: the conversion is rounded once (S-030-R-31), and the power of two makes it exact for binary fractions of a staff space and keeps E integer.
- **m5.** T-032-01's oracle is "the same build with empty caches". For it to test the reuse machinery, the fresh path MUST disable every reuse path: shared store, DP reuse, early cutoff, convergence cutoff and survivor merging (a **reference mode**). Whether that satisfies SPEC-901-R-29's independence rule ("no shared code beyond the model's read interface") is [confirm] SPEC-901, since SPEC-901-R-29 names from-scratch recomputation as an oracle.
- **m6.** S-030-R-122 lists PB-022, PB-024, PB-025 and PB-030, and C-030-12 asks SPEC-032 to measure PT-030-01 and PT-030-02, but §8 and T-032-14 cover neither. Added a scaling statement and T-032-14 coverage.
- **m7.** Continuous-view placement offsets must stay within SPEC-050-INV-01 (±2³⁰ q ≈ 1 048 576 sp, about 26 000 bars at 40 sp). This limit is now stated in R-63, and what happens beyond it is [confirm] SPEC-050.
- **m8.** R-47 lists S0.1 in the shared store, but S0.1 reads the layout's presented staves ("all presented staves rest"), so it is per layout in practice. Clarified: shared lookup is allowed, but expected hits are S0.2 and S0.3 and S1.
- **m9.** Header and footer tokens that would read the clock or the file system (print date, file name) must be explicit inputs (environment, M5), never read directly (R-11). Added to R-25a, with [confirm] SPEC-035 and SPEC-081.
- **m10.** R-27 compares "canonical bytes" without defining them for a unit result. They now include warnings and every field a dependant may read, and exclude trace, revision, accounted size and changed-at stamps.
- **m11.** R-31 item 4 runs condensing rounds per break segment, but a phrase that spans a stored break would couple two segments. SPEC-082's affected range must either be clipped at break-segment boundaries or the rounds run over the union of the touched segments ([confirm] C-032-05).

## 3. Agreement with SPEC-030 (check 1)
- **Nothing redefined.** The stage table, leads, sub-step order and style model are used as SPEC-030 states them. Two extensions are consistent with SPEC-030: per-system presented staves inside P (condensing, SPEC-082 is a P contributor) and S0.1 as a cache unit (SPEC-030-R-11 sub-step 1). R-10's sentence "a lead that needs a different unit MUST amend this table" sits slightly awkwardly with SPEC-030-R-03 and R-11, which give the unit to the lead. It is reworded so that the lead declares and SPEC-032's table follows.
- **Assignments covered.** These are all covered:
  - caching, invalidation, scheduling and the quantum (§1.2 of SPEC-030);
  - E's place and cache key (R-01 E row; R-11 "E: SPEC-032");
  - supersession keys and granularity (R-120);
  - the budget division (R-122; m6 completes it);
  - EQ-10 and EQ-11;
  - §5.13 rows (SPEC-050-R-32, R-32a, R-42a; ENG-112 goldens; quantum; SPEC-900-R-63, X-20, C-06, C-19; M8 completes X-20);
  - C-030-12 (m6) and C-030-13.
- **Contracts for SPEC-033, SPEC-034 and SPEC-035.** R-70's table is clear. After this review it also asks SPEC-034 for the per-cost-term position reads (M1), a W valid for the current revision (B1) and the survivor-merge look-ahead (M8). It asks SPEC-035 for page-independent available widths, any within-system stretch as an E input, and the page-state fields for re-joining (M7).

## 4. Other checks
- **Concurrency and determinism (check 3).** R-58 and R-59 agree with SPEC-002-R-40, R-42 and R-43; adoption across revisions is sound once M3's dependency-order check is in place. Single-threaded mode reuses the same plans (R-67, RT-149 to RT-152). Shared-store residency and variant replacement depend on timing, but R-50 makes them affect only speed. One clarification was added to R-58: a plan need not cancel a running older job whose unit it finds valid, because adoption is decided by R-59 alone.
- **Memory (check 4).** R-48's split adds up (15.5 KB per staff-bar; 186 MB on ORCH-40×300, within PB-114). The skeleton (≤ 1.5 KB per staff-bar, 18 MB on ORCH) now also holds the reverse dependency index and DP offsets (M3, B1). Their size is folded into the 0.9 KB "traces and bookkeeping" line, [confirm] at M06.
- **Time budgets (check 4).** PT-032-01 adds up (7.1 + 0.9 = 8.0 ms ORCH; 3.9 + 0.6 = 4.5 ms BB) within chain 1 (10 ms) and chain 2 (6 ms). The per-unit costs implied are plausible but unmeasured: about 20 µs per staff-bar for S2, and about 12 µs per staff-bar for S4 of one 40-staff system. PT-032-02 adds up to 15 ms and PT-032-03 to 1.0 s. PT-032-04 is fixed by m1. The 0.9 s full layout implies about 75 µs of wall time per staff-bar over all stages; with 4 to 8 workers that is plausible, and the 6 s single-threaded SHOULD is consistent with PB-026's 2.5× ratio. Emission sits in SPEC-050's chain share, as SPEC-032 states. SPEC-050 should confirm this (listed below).
- **Quantum (check 5).** It agrees with SPEC-050-R-01 ("1/1024 of the layout's reference staff space") and with SPEC-031 §5.17, which calls the same quantity the "default staff space" (wording to align, listed below). R-01's 32-bit and 64-bit reasoning is correct (2³⁰ q = 2²⁰ sp). Reasoning (2) is fixed by m4.
- **Testability and hygiene (check 6).** The invariants are testable as stated once B1, M3 and m5 are applied. Every cited source is public literature; the added citation (on-line Viterbi, WABI 2007) is public too. No notation program's internals, names or behaviour are used. No black-box claims are made.

## 5. What other documents need (not edited by this review)
| Document | Needed |
|---|---|
| SPEC-030 | (a) C-032-10: PT-030-03 holds for top and bottom margins only. (b) Confirm that no S0 setting is font-dependent (M6). (c) R-03: state that the stage style hash is over resolved values after `font` resolution and conversion to quanta (M6). (d) R-11: note that the lead declares the unit and SPEC-032-R-10 follows. |
| SPEC-031 | Align "default staff space" (§4, §5.17, R-99) with "reference staff space" (SPEC-050-R-01, SPEC-032-R-01). State that re-resolution (R-56) advances the document's environment epoch (SPEC-032 M5). |
| SPEC-050 | Confirm that emission per edit sits in SPEC-050's chain-1 and chain-2 shares. Say what happens to continuous-view placements beyond ±2³⁰ q (m7). R-60's "same key as ARCH-R-24" is superseded by SPEC-032-R-10's E row (trace with changed-at stamps). |
| SPEC-002 | C-032-07 (reading of RT-42), now per (revision, environment epoch) (M5). |
| SPEC-900 | C-032-08 (B-LAYOUT clears layout caches). The Low Resource layout budget value (m2). X-20 answered by SPEC-032-R-66's survivor merging (M8). |
| SPEC-901 | Whether the reuse-free reference mode satisfies R-29's oracle independence (m5). |
| SPEC-034 (to write) | Per-cost-term position reads; k and m; W valid for the current revision, including locks and the overflow fallback; the tie rule; survivor-merge look-ahead (B1, M1, M2, M8). |
| SPEC-035 (to write) | Page-independent available widths; within-system stretch as an E input; page-state fields for re-joining; pages shared between flows (M7). |
| SPEC-082 / SPEC-083 (to write) | Affected range clipped to break segments, or rounds over the union (m11). |
| SPEC-001 | No change. P-032-01 stays optional. |
| DECISIONS.md | DN-20 stays open (Q-032-03). This review adds no owner decision. |

## 6. Owner decisions
None new. Q-032-01 (continuous-view staff spacing), Q-032-02 (parts in the background) and Q-032-03 (DN-20) stand as the author wrote them.
