# Review R7: SPEC-901 Test strategy, test corpus and golden formats (v0.1, Draft)

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-901-test-strategy.md` v0.1 (Draft, 4 Dec 2026) |
| Reviewer | R7, fresh specification agent (`sessions/2026-12-04-R7-review-SPEC-901.prompt.md`), environment ENV-A. Not the author. |
| Date | 4–5 Dec 2026 (the session was interrupted by a usage limit and resumed on 5 Dec) |
| Checked against | the commissioning prompt `sessions/2026-12-01-A-SPEC-901-test-strategy.prompt.md` and its launch note; `inputs/` (user and screened, especially FB §U, §V, §AE, §AI, §AL); `CLEANROOM.md`; `FEATURE_INVENTORY.md`; `architecture/ARCHITECTURE.md` (§8.11, §8.12, §12.2, §15); `architecture/BENCHMARKS-AND-TESTING.md` (BENCH-T, all); `ROADMAP.md` (§1, M01–M05 and the owner checks of M01–M21, §3 catalogue); `DECISIONS.md`; `DEPENDENCIES.md`; `LEGAL_RISKS.md`; the test obligations of SPEC-001 v0.2 (§10, §11, R-208), SPEC-002 **v0.2** (§8, §9, R-91, R-115 to R-126, R-185, R-186), SPEC-010 v0.3 (§8, §9), SPEC-020 v0.3 (§10, §11), SPEC-021 v0.3 (§22, §23); and SPEC-900 v0.1 (Draft, appeared during the review; under review R8) for the points where the two must agree. |
| Outside sources | One web search on hosted-CI pricing returned only titles; the two follow-up fetches were refused (owner approval needed, owner away). Every CI-pricing statement below is therefore marked `[confirm]`. No notation program's source, internal names or test suites were consulted. |
| Result | **1 Blocker, 11 Major, 19 Minor.** The Blocker and all Major findings are **applied** in SPEC-901 v0.2. Minor findings m1–m6, m8, m13, m15 and m17 are applied too (small, safe); the others are open and listed in SPEC-901 §11.3. **Status set: Reviewed (agent).** |

Severity: **Blocker** = would let a hard rule of the owner or the clean room be broken, or makes the spec unusable; **Major** = a gap, contradiction or weakening that must be fixed before implementation relies on it; **Minor** = a small inaccuracy, omission or clarity issue.

---

## 1. Summary

SPEC-901 is a strong, careful draft. Its core ideas are sound and well reasoned: a closed status vocabulary in which "not run" is first class (R-01, R-02); result records as the only basis of claims (R-03 to R-06); golden kinds that separate "unchanged" from "correct" (R-38); exact D1 comparison first, calibrated tolerances second, with a defect-injection guard against loose tolerances (R-71 to R-74); validation of the fault tools themselves (R-82); a register with a completeness check (R-13 to R-16); the owner's checklist format reproduced exactly from FB §AL and BENCH-T §5 (R-104 to R-111); and a closed list of admissible corpus sources with evidence per item (R-115 to R-120). It is written in its own terms; I found **no clean-room hygiene problem** (§6).

The main problems are:
1. **Privacy of the owner's scores (Blocker F-01, Major F-02).** The rules protect C1 *files*, but not what is *derived* from them: shrunk property-test cases and fuzz findings are committed automatically (R-26, R-87), bug reproductions go to C7, diff reports and failure messages carry musical locations, the owner's returned checklists (with screenshots of their music) are stored verbatim in the specification repository, and the "private-name patterns" of the commit check would themselves put titles into the repository. Nothing says *who* runs C1 tests on the owner's machine, although the owner cannot run commands and ROADMAP's owner checks for M04–M08, M15 and M21 use the owner's charts.
2. **SPEC-002 moved to v0.2, Reviewed** while the author worked: Appendix A lacks R-T25 to R-T29, the build checks lack one R-T16 item, and the D1 comparison treats native file bytes as D1, which SPEC-002-R-185 no longer allows (F-03, F-04).
3. **Weakened obligations** without the recorded decision SPEC-901 itself requires: the D1 corpus of SPEC-002 R-T11 is cut to a sample (F-05), and the kill points of SPEC-010 T-12 and BENCH-T §3.6 lose backups, category operations and exports (F-06).
4. **The deny-list merge** (author's X-05) changes the scope of SPEC-020-R-112 and SPEC-021-R-229 and would fail legitimate messages such as "Record tempo" (F-07).
5. **Reference documents:** SPEC-900 (Draft) resolves RD-1 versus ORCH-40×300 the opposite way to SPEC-901 R-119, and each spec says the other defines BB-DENSE, PIANO-DENSE, VOCAL-LYRICS, COND-STRESS, SWING-SET and RD-4 (F-08, F-09).
6. **Costs not flagged:** VM operating-system licences, the Windows edition that Hyper-V needs, a cloud-sync account, and what happens when the free CI allowance runs out (F-10).
7. **Corpus sources:** vendor-sponsored corpora hosted elsewhere, files in notation programs' native formats, recreation from memory of other programs' test files, and CC-BY admitted without the owner (F-11).
8. **Enforcing "nothing is passed unless it ran"** in hand-written text (PROGRESS.md, messages to the owner) (F-12).

---
## 2. Findings

### Blocker

**F-01 (Blocker) Material derived from the owner's scores can reach a commit or an AI session without permission.**
*Location:* R-26, R-44, R-87, R-110, R-117, R-121, R-122, R-136; §7.3 item 5; T-901-07.
*Problem:* R-121 protects C1 *files*, but several rules move *derived* material into committed tiers or shared reports automatically:
- R-26 saves every shrunk property-test failure "into corpus tier C7 … and run in every later PR gate", and R-87 adds every minimised fuzz finding to C6. If a property run or a fuzz run is seeded from a C1 score on the owner's machine (which Q-901-02 proposes to allow), its minimised case is a fragment of the owner's music and is committed by rule.
- C7 also holds "bug reproductions"; the natural reproduction of a C1 import problem is an excerpt of the owner's score.
- Diff reports (R-44) contain page images and excerpts; R-44 only hides titles. Failure messages and the morning report (R-136) give "musical locations", which, with instrument names and pitches, are musical content.
- R-110 stores the owner's returned checklist "verbatim … (the document, a message, a screenshot)" in `reviews/` of the specification repository, which every specification agent reads. A screenshot of a checklist item about the owner's own chart shows the owner's music.
- R-122's "private-name patterns" of C1 files would have to be stored where the CI check can read them, that is, in the repository, which puts the titles there; and a SHA-256 list catches only exact copies, not re-exports or edited copies.
The owner's rule (BT-R-04; OM 17:31 "Make a copy of it so you do not ruin my I just might score"; R7 task item 3) is that the owner's private scores never reach a commit or an AI session without the owner's permission. As written, the spec's own rules would cause exactly that.
*Fix (applied):* new **R-154** "taint": anything derived from a C1 file (minimised cases, fuzz findings, reproductions, dumps, goldens, images, diff reports, logs with musical locations, excerpts) is itself C1, stays on the owner's machine, and leaves it only (a) as numbers, counts and opaque IDs, or (b) with the owner's written permission for that item and that use; a reproduction for the repository must be **re-authored** synthetically from a plain description of the fault, without copying music, and recorded as such. New **R-155**: C1 runs are made by a tool that writes its full outputs only to a private folder on the owner's machine and produces a separate redacted summary; seeds that reach committed tiers come only from C2–C7. R-26 and R-87 now exclude C1-derived cases. R-110 amended: owner material that shows the owner's music is stored on the owner's machine (or in an owner-approved private place) and only the text results are committed, unless the owner allows otherwise. R-122 amended: name patterns stay on the owner's machine and are enforced by a local pre-commit check there; CI checks hashes and the taint marker. T-901-07 extended.

### Major

**F-02 (Major) Nobody is named to run C1 work, and ROADMAP's owner checks need the owner's charts processed.**
*Location:* R-36, R-107, R-121 items 3–5, §5.18.2 item 1, Q-901-02, Q-901-03.
*Problem:* R-121 item 4 says C1 files are opened "only by Jubelle Next builds and our test tools running on the owner's machine". R-107 (and FB §U) forbid asking the owner to run commands. ROADMAP's owner checks for M04 ("the owner exports 5–10 of their charts … We return the import reports"), M06 and M07 ("PDFs of 5 of the owner's charts"), M08 (a full Big Band score and parts "from one of the owner's charts"), M09 (renders of the owner's swing charts), M15 and M21 (the owner's largest scores) all require someone other than the owner to process C1 files. Either an agent operates the owner's machine (and then an AI session sees the outputs) or the files are sent to the agents' environment. Neither is covered, so the default in R-121 item 3 would block those owner checks, or they would be done in breach of it.
*Fix (applied):* new **R-156**: C1 work runs in one of two permitted ways, recorded per use in `DECISIONS.md`: (A) an owner-started, plain-language action in a Jubelle Next test build (no commands), writing the R-155 redacted summary; or (B) an agent-operated run on the owner's machine or in an owner-approved place, only with the owner's written permission for the named files, the named use and whether the agent may see outputs beyond the redacted summary. The ROADMAP owner checks that use the owner's charts are listed as needing this permission. New owner question **Q-901-11**.

**F-03 (Major) Appendix A and the build checks are out of date against SPEC-002 v0.2 (Reviewed).**
*Location:* header "Depends on", §2, §5.23 R-137, §10 table, Appendix A.3, C-901-01, many `[confirm]` markers on SPEC-002.
*Problem:* SPEC-002 is now v0.2, Reviewed (agent). Its test obligations R-T25 (contexts, dispatcher, threads), R-T26 (snapshots, notifications, caches), R-T27 (large edits, scripts, long transactions), R-T28 (audio boundary, plug-in hosts, I/O, processes) and R-T29 (errors, flavours, checks, logging registry) are missing from A.3. R-T16's "a log parameter type is not allowed" check is missing from R-137, which claims to answer SPEC-002 C-10. R-T13 requires the canary scenarios to run on **Release and Release-checked** binaries; R-T07 requires the soak **under load** and including every RT-safe third-party DSP component; SPEC-002-R-91 requires **every** flavour to be tested in CI on both OSes, whereas R-133's PR tier tests the Test flavour only and no tier tests Debug or Release-checked.
*Fix (applied):* header, §2, §10 and C-901-01 updated (SPEC-002 v0.2 Reviewed; `[confirm]` kept only where SPEC-002 itself keeps one); A.3 extended with R-T25 to R-T29 and the R-T07/R-T13 details; R-137 item 11 added (log parameter types); new **R-157** (each flavour of SPEC-002-R-91 runs its assigned suite at least nightly on both OSes).

**F-04 (Major) The D1 comparison treats native file bytes as D1, contrary to SPEC-002-R-185.**
*Location:* R-31 (artefact set), R-33 ("identical bytes on Windows and macOS"), R-42, R-50, R-71.
*Problem:* SPEC-002 v0.2 R-115 makes the native **content parts and content digest** D1, not the file bytes, and R-185 defines a closed list of variable fields (save stamps, journal times and session IDs, the thumbnail part, PDF metadata) removed in each output's **canonical comparison form**. SPEC-010 T-03 likewise asks for identical bytes only "with a fixed clock" and identical *content* bytes across platforms. R-31 compares "native file bytes" across platforms byte for byte, which will fail on the thumbnail and stamps, and R-71 compares D1 goldens by plain text or hash identity, with no reference to comparison forms.
*Fix (applied):* new **R-158**: every D1/D2 comparison uses the owning specification's canonical comparison form (SPEC-002-R-185), implemented once in the test tree and shared by R-31, R-71 and SPEC-002 R-T04; nothing outside R-185's closed list may be excluded. R-31's artefact list and R-33 amended to "native content parts and content digest (comparison form)" and "identical bytes with a fixed clock on one platform".

**F-05 (Major) R-31 narrows SPEC-002 R-T11's corpus and leaves its run matrix unbounded.**
*Location:* R-31.
*Problem:* SPEC-002 R-T11 requires D1 outputs "of the C2, C3 and C4 corpora" to be identical across platforms, flavours and worker counts 1–64, plus locale and time-zone variation. R-31 restricts the nightly set to "all of C4, C2's small documents, RD-4, and a C3 sample" — a weakening by SPEC-901's own definition (R-09: fewer corpus items) without the recorded decision that R-27 demands. At the same time R-31 lists 3 platforms × 2 flavours × 5 worker counts × 3 locales × 2 time zones, which, read as a full product, is 180 configurations per night: too heavy for a lean set-up (FB §V). R-T11 does not ask for the full product: it asks that locale and time zone "must not change any D1 output".
*Fix (applied):* R-31 amended: the **full** C2/C3/C4 D1 set runs at MILESTONE and RELEASE and at least weekly; the nightly sample is allowed only as a recorded decision under R-27's mechanism (now recorded as pending, `[confirm]` with SPEC-002 C-18); the matrix is a **covering design**: every platform × flavour pair, each worker count at least once, each locale and time zone at least once, with the pairing rotated by night. Recorded as Appendix C X-09.

**F-06 (Major) Kill-point scope is narrower than SPEC-010 T-12 and BENCH-T §3.6.**
*Location:* R-77.
*Problem:* SPEC-010 T-12 kills during "save, backup, project creation, rename, move, category operations and main-folder move"; BENCH-T §3.6 also kills during "an export". R-77 lists the save pipeline, project creation, rename, move and main-folder move, and SPEC-020's sequences, but not backups, category operations or exports, and its "≥ 10,000 random points … across those operations" therefore covers less than the sources.
*Fix (applied):* R-77 now names backup rotation and restore, category create/rename/delete/reorder, and every export job (SPEC-010-R-105, R-106; "no partial file under the final name", T-43) among the operations with named kill points and random kills.

**F-07 (Major) The merged deny-list changes two specifications' requirements and fails legitimate messages.**
*Location:* R-24, R-107, T-901-13, Appendix C X-05 (the author's flagged conflict).
*Problem:* SPEC-020-R-112's list (journal, checksum, CRC, checkpoint, transaction, segment, snapshot, record, node, ID, hash) applies to "recovery, journal and undo-failure messages"; SPEC-021-R-229's list (transaction, primitive, ID, voice stream, fragment, segment…) applies to editing reason codes and reports. R-24 applies the union to **the whole message catalogue** and to owner checklists (R-107). "Record" is a word the product must use (Live Tempo Recording, "Record", "re-record a section", FB §V, §AL); "snapshot" or "node" may be legitimate in other domains. The test would fail correct messages, or pressure people into ever-growing exceptions; and a test spec must not redefine a requirement (SPEC-901 §1.2).
*Proposed resolution of X-05 (applied in SPEC-901; the other documents should follow):* one shared list **file** whose entries each carry a **scope** taken from the owning specification (recovery/journal/undo messages for SPEC-020's terms; editing reason codes and reports for SPEC-021's; "all messages" only for terms that both or a later spec declare global, such as "ID"); whole-word, case-insensitive matching; a reviewed allowlist of musical and interface uses ("Record", "Recorded tempo"). Additions are not weakening; removals and scope narrowing are. **Documents to change:** SPEC-020 (R-112) and SPEC-021 (R-229) should cite the shared list in their next revisions; no change to their term lists is needed.

**F-08 (Major) RD-1 versus ORCH-40×300: SPEC-900 (Draft) resolves the conflict the other way.**
*Location:* R-119, §4 "Reference documents", Appendix C X-01, C-901-18.
*Problem:* SPEC-901 R-119 makes RD-1 and ORCH-40×300 **distinct** C2 items, citing SPEC-010 v0.3. SPEC-900 v0.1 (Draft, appeared during this review) defines one generator (JG1) and an **alias rule** (SPEC-900-R-18): RD-1, RD-2, RD-3 *are* ORCH-40×300, BB-18×200 and STRESS-100×1000, and the ≈ 150,000-event score becomes a new document ORCH-40×300-H. Both are Drafts; if both stand, the corpus and the benchmarks disagree about which music a result was measured on — the very confusion X-01 was meant to end.
*Proposed resolution (applied in SPEC-901):* the corpus does not decide sizes. Every generated document has **one canonical ID** fixed by SPEC-900 (generator version, parameters, seed); other names are **aliases** in its manifest entry; every result record names the canonical ID and generator version. R-119 is rewritten accordingly and X-01 updated. **Documents to change:** SPEC-900 keeps the alias rule (its review R8 decides); SPEC-010 §8 (which says RD-1 and ORCH-40×300 differ), SPEC-020 §10 and SPEC-021 §22 should adopt SPEC-900's names once SPEC-900 is Reviewed; until then each is `[confirm]`.

**F-09 (Major) Nobody defines BB-DENSE, PIANO-DENSE, VOCAL-LYRICS, COND-STRESS, SWING-SET and RD-4.**
*Location:* R-114 (C2 row), §10 table; SPEC-900-R-17 and its table row for RD-4.
*Problem:* SPEC-901 sends C2 "parameters to SPEC-900 `[confirm]`"; SPEC-900-R-17 says these feature-coverage documents "are specified in SPEC-901", and its RD-4 row says "defined by SPEC-901". Neither defines them, yet M06, M09, M15 and M16 tests depend on them.
*Fix (applied):* new **R-159**: SPEC-901 owns the feature-coverage C2 documents and RD-4; each is a committed generator parameter file with the minimum content of BENCH-T §2.3 and SPEC-001-R-189 (listed), checked by a manifest test; sizes and seeds of the *performance* documents remain SPEC-900's. The exact parameters are written with the generator at M01 `[confirm]`.

**F-10 (Major) Costs that the spec would incur are not all flagged.**
*Location:* R-95, R-79, R-102, R-103, R-134, R-139 (virtualisation row), Q-901-01.
*Problem:* The owner forbids spending money or signing up for paid services without approval (BR §10, §12; OM 18:18). R-134 names paid CI minutes, paid storage and test hardware, but the spec also needs: **Windows guest licences** for the installer and power-cut VMs (two Windows versions, several snapshots); **Hyper-V**, which is not available on every Windows edition (an edition upgrade may cost money) `[confirm]`; macOS VMs, which Apple's licence allows only on Apple hardware, so a Mac is needed for all macOS VM tests; an **Intel Mac** (R-102); an **online cloud-sync account** for R-103, SPEC-010 T-23 and ROADMAP M03's OneDrive test (a sign-up, and test data sent to an online service); and hosted CI whose free allowance for private repositories is limited and charges macOS minutes at a multiple `[confirm]` — at 30 minutes per platform per change (R-135), the macOS share may exhaust a free allowance after a handful of changes, and the reviewer could not confirm whether self-hosted runners for private repositories are still free of platform charges `[confirm]`. Nothing says what happens when the allowance runs out.
*Fix (applied):* new **R-160**: a **cost register** of every test resource that may cost money or need a sign-up (the list above), each needing the owner's recorded approval; the hosting account's spending limit stays at zero; when a free allowance is exhausted, the affected runs are reported `not run` (never paid overage, never Linux substitutes); cloud-sync tests use only C2–C4 data and an owner-approved account, otherwise a local simulation, with the record saying which. New owner question **Q-901-12** groups these. R-139's virtualisation row amended.

**F-11 (Major) Corpus source rules have gaps.**
*Location:* R-115 item 4, R-116, R-118, Q-901-08.
*Problem:* (a) R-116 forbids a notation program's distribution, repository and test suites and "a notation vendor's score-sharing site", but not corpora **curated, sponsored or published by** a notation program's vendor or project when hosted elsewhere (for example on a general code-hosting site), and not files in a notation program's **native format** from any source. (b) Nothing forbids an agent from **recreating from memory** another program's test files, demo scores or test-suite naming scheme when "authoring" C4/C7 items — a realistic risk with AI authors (LR-03), and a clean-room hygiene issue (SPEC-000 §4). (c) R-115 item 4 admits CC-BY 4.0 files without the owner, while Q-901-08 asks the owner only about CC0, and CC-BY is not on `DEPENDENCIES.md`'s pre-approved list; item 4 also does not require the *work* to satisfy R-118. (d) R-118 covers composers, arrangers and lyricists but not **editors** whose editorial additions are encoded or **translators** of lyrics. (e) Reading sources: a PDF typeset with a modern notation program and posted as a "public-domain edition" is a modern edition; R-118's date rule excludes it, but it should be said.
*Fix (applied):* R-115 item 4 made conditional on the owner's answer to Q-901-08 (CC0 only by default; CC-BY only if the owner approves), and the work must satisfy R-118; R-116 extended with (a) and native formats; new **R-161** on recreation from memory and naming; R-118 extended to editors and translators and to the reading-source rule. Q-901-08 reworded.

**F-12 (Major) "Nothing is passed unless it ran" is not enforceable for hand-written claims.**
*Location:* R-02, R-06, §7.2, INV-02, T-901-06.
*Problem:* R-02 covers "any agent or tool", but only generated summaries are tested (T-901-06). The claims the owner actually reads are typed by agents: `PROGRESS.md`, milestone notes, messages to the owner, release notes. INV-02 ("every claim of passed in any generated report…") does not reach them.
*Fix (applied):* new **R-162**: any claim of the R-02 kinds in `PROGRESS.md`, a milestone or release note, a checklist header or a message to the owner MUST cite the run ID(s) or the status-audit snapshot (R-16) that supports it, or use the "not run / awaiting" wording; a PR-tier check of the implementation repository and a coordinator check of the specification repository flag R-02 claim words without a run ID; the reviewer of a milestone report checks a sample of citations against the records. T-901-06 extended.

### Minor

- **m1 (applied)** R-23 says an invariant violation is "rejected **or detected**"; SPEC-001-R-205 requires the violating transaction to be **rejected** with `E-INVARIANT` naming the invariant. *Fix:* "rejected" for transaction-level invariants; "detected" only for invariants checked at load or by validators (SPEC-010, SPEC-020 file-level invariants).
- **m2 (applied)** R-65: "each component appears in **exactly one** stem of a grouping (SPEC-001-INV-049)"; INV-049 says "**at most one** group". *Fix:* "at most one", plus "every component in a group is exported in that group's stem".
- **m3 (applied)** R-53 (G2) omits SPEC-021-R-221's "behaviour in a transposed layout" and "each failure reason code". *Fix:* added `layout: transposed` and per-reason-code cases to the G2 description.
- **m4 (applied)** A.6 drops SPEC-021-R-230's "large-edit-path equality test of R-203". *Fix:* added to the row.
- **m5 (applied)** SPEC-021-R-220 (c) and R-227 need a spelling corpus of ≥ 20,000 notes "built by us from editions whose spelling we choose"; SPEC-901 gives it no tier and no source rule. *Fix:* C3 sub-corpus `C3-spelling`, under R-118 and R-120 (pre-1931 reading editions), noted in A.6 and R-123.
- **m6 (applied)** FB §AL's proofreading items "jump to the problem; dismiss; mark as intentional" are missing from A.7. *Fix:* added to the Proofread row (L13 U1 and G10).
- **m7 (open)** SPEC-010 T-39 and T-45 and SPEC-901 T-901-09 use a **file-access monitor**, which is not in R-20's list of shared test doubles. *Proposed fix:* add it to R-20.
- **m8 (applied)** R-138: a milestone "cannot pass with not run", but ARCH-R-60 and BENCH-T §4 item 3 also block on an **unreviewed match**. *Fix:* "nor with matches under review".
- **m9 (open)** A.4 maps SPEC-010 T-05 ("Owner checks", FB §AI) to L5 and L13 only; it is also an L16 owner item. *Proposed fix:* add L16, OWNER.
- **m10 (open)** FB §U: signing keys must "never [be exposed] in the repository, logs, or a Claude conversation". R-98 tests signatures. *Proposed fix:* tests use a dedicated test key pair generated for tests and marked as such; the release key never enters a test, a result record or an artefact; the packaging check compares the embedded public key with the published one.
- **m11 (open)** FB §U: "the [YouTube] connection is verified only after a private test upload by the owner". If the YouTube backlog item is approved, its verification is an owner check (L16), never an automated upload. *Proposed fix:* one sentence in §5.18.
- **m12 (open)** R-139: Python's PSF License is not on `DEPENDENCIES.md`'s pre-approved list (it is permissive, but the policy's list is closed); PDFium's bundled third-party code has its own licences `[confirm]`. *Proposed fix:* the coordinator classifies the PSF License for build-time use, or the owner approves it; PDFium's licence files are checked at the pinned version.
- **m13 (applied)** Fonts used by G4g are **dependencies** (D-09), not corpus items; a font such as Leland must be taken from its own published font release, never from a notation program's distribution (which R-116 forbids). *Fix:* sentence in R-58.
- **m14 (open)** SPEC-900-R-05 defines a **machine register** "`[confirm]` with SPEC-901"; R-03's result record has only "machine identifier". *Proposed fix:* the record cites the machine-register ID (SPEC-900-R-05) where the run is on a registered machine.
- **m15 (applied)** R-142 fixes the morning report at "07:00 in the owner's time zone (America/Chicago)". The time zone comes from the inputs (the owner's messages are timed in America/Chicago), but the hour is not an owner decision. *Fix:* the hour marked `[owner]`.
- **m16 (open)** R-127 asks for mutation testing but R-139 names no tool. *Proposed fix:* add a candidate (e.g. an LLVM-based mutation tool, licence `[confirm]`) or "our own mutation script".
- **m17 (applied)** Appendix C X-02: SPEC-900 v0.1 (X-04 there) now resolves the 5 % / 10 % conflict exactly as SPEC-901 suggested: **5 %** on deterministic instruction, allocation and memory counts per change (SPEC-900-R-77) and **10 %** on nightly wall-clock medians against a 7-night rolling baseline with a confirmation run (SPEC-900-R-81). *Fix:* X-02 updated to record the agreement; **documents to change:** BENCH-T §3.7 (should say "instruction counts, 5 %") and SPEC-001-R-198 (should say "nightly wall clock, 10 %, thresholds in SPEC-900"), once SPEC-900 is Reviewed.
- **m18 (open)** R-150 ("the owner's checklist the same day the gate passes") depends on when a gate finishes; it reads better as a SHOULD with "within one working day".
- **m19 (open)** BENCH-T §2.2 describes C3 as "public-domain works with verified file licences, or our own encodings"; SPEC-901 R-115/R-118 are stricter (own encodings first; third-party encodings only for import robustness, with the owner's approval). *Proposed change in BENCH-T:* refer to SPEC-901 R-115 to R-118 for C3's rules in its next revision.

---

## 3. Completeness against the prompt

| Topic named by the prompt | Where in SPEC-901 | Verdict |
|---|---|---|
| Test layers: unit, property-based/randomised, invariant, round-trip, golden rendering, audio golden, UI automation, installer, platform parity, owner checklists | §5.2 (L1–L18), §5.5–§5.18 | complete |
| Owner's checklist format (FB §AL) | R-104 to R-111 | complete and exact (columns, order, critical first, dependencies marked "after test n", no developer commands) |
| Clean-room-safe corpus; owner's scores local with permission | §5.19 | complete in structure; gaps F-01, F-02, F-11 (fixed) |
| Golden formats: model dump, display-list dump, image, audio | §5.10 (G1–G12) | complete; comparison forms F-04 (fixed) |
| Golden review and update | §5.9.3, §7.4 | complete and workable |
| Fuzzing of file readers | §5.13 | complete |
| Coverage expectations | §5.20 | complete |
| Flaky-test policy | §5.21 | complete and workable |
| "Nothing is passed unless it ran" | §5.1 | complete; enforcement for hand-written claims F-12 (fixed) |
| Reconcile with BENCH-T | Appendix B | complete |
| Launch note: collect every Reviewed spec's obligations into one plan; flag conflicts | Appendix A, C | mostly complete; SPEC-002 v0.2 additions missing (F-03, fixed) |

### 3.1 Spot checks of Appendix A against the sources (51 obligations)
✓ = present, correct and not weakened; ✗ = finding.

| # | Source obligation | SPEC-901 location | Result |
|---|---|---|---|
| 1 | SPEC-001-R-199 value-type unit tests | A.2, R-22 | ✓ |
| 2 | SPEC-001-R-200 primitive inverses | A.2, R-22 | ✓ |
| 3 | SPEC-001-R-201 properties 1–7, ≥ 10,000 CI / ≥ 1,000,000 nightly | R-27, A.2 | ✓ |
| 4 | SPEC-001-R-201 command list (bars, tuplets, linked passages, recorded tempo…) | R-25 item 2 | ✓ |
| 5 | SPEC-001-R-202 change summaries | A.2 | ✓ |
| 6 | SPEC-001-R-203 concurrency under a thread sanitizer | A.2, R-30 | ✓ |
| 7 | SPEC-001-R-204 golden documents | A.2 | ✓ |
| 8 | SPEC-001-R-205 negative tests, rejected with E-INVARIANT | R-23 | ✗ m1 |
| 9 | SPEC-001-R-206 benchmarks on RD-1..RD-4 | A.2 | ✓ |
| 10 | SPEC-001-R-207 traceability | A.2, R-15 | ✓ |
| 11 | SPEC-001-R-208 canonical dump, allocator rule | R-51 | ✓ |
| 12 | SPEC-001-R-218 review-R1 cases; bar moves in sequences | A.2, R-25 | ✓ |
| 13 | SPEC-001-R-189 RD-1..RD-4 | R-114, R-119 | ✗ F-08, F-09 |
| 14 | SPEC-001-R-198 10 % | R-88, X-02 | ✓ (conflict recorded; m17) |
| 15 | SPEC-001-INV-049 stems | R-65 | ✗ m2 |
| 16 | SPEC-002 R-T04 ≥ 1,000 / ≥ 100,000 seeds | R-27, A.3 | ✓ |
| 17 | SPEC-002 R-T07 soak under load, RT-safe DSP included | R-90, A.3 | ✗ F-03 |
| 18 | SPEC-002 R-T09 leaks, 50 cycles | R-89 | ✓ |
| 19 | SPEC-002 R-T10 8-hour session before release | R-89, R-133 | ✓ |
| 20 | SPEC-002 R-T11 C2, C3, C4 across platforms, flavours, 1–64 workers, locales | R-31 | ✗ F-04, F-05 |
| 21 | SPEC-002 R-T12 single-threaded suite | R-32 | ✓ |
| 22 | SPEC-002 R-T13 canary, also on Release and Release-checked | R-122, A.3 | ✗ F-03 |
| 23 | SPEC-002 R-T16 build checks incl. log parameter types | R-137 | ✗ F-03 |
| 24 | SPEC-002 R-T25 to R-T29 | — | ✗ F-03 |
| 25 | SPEC-002-R-91 every flavour tested in CI on both OSes | R-133 | ✗ F-03 |
| 26 | SPEC-002-R-186 seeded executor, SplitMix64, replayable choice lists | R-19, R-25 | ✓ |
| 27 | SPEC-010 T-01 round trip incl. allocator, assets | R-33 | ✓ |
| 28 | SPEC-010 T-02 ≥ 10,000 / ≥ 1,000,000 | R-27 | ✓ |
| 29 | SPEC-010 T-03 bytes with fixed clock; content bytes cross-platform | R-31, R-33 | ✗ F-04 |
| 30 | SPEC-010 T-09 byte-flip, truncation, part deletion and swap | R-80 | ✓ |
| 31 | SPEC-010 T-10 hostile packages ≤ 100 ms | A.4 | ✓ |
| 32 | SPEC-010 T-12 kills incl. backup, category operations | R-77 | ✗ F-06 |
| 33 | SPEC-010 T-13 power-loss replay | R-79 | ✓ |
| 34 | SPEC-010 T-17 24 h fuzzing per release | R-86 | ✓ |
| 35 | SPEC-010 T-47 ≥ 200 cuts per platform and file system | R-79 | ✓ |
| 36 | SPEC-010 T-05 owner checks | A.4 | ✗ m9 |
| 37 | SPEC-020-R-101 ≥ 100 / ≥ 10,000 sequences of 10,000 actions | R-27 | ✓ |
| 38 | SPEC-020-R-102 every command kind; allocator exception | R-125, A.5 | ✓ |
| 39 | SPEC-020-R-104 cut at every record and byte | R-80 | ✓ |
| 40 | SPEC-020-R-105 ≥ 100,000 damage trials, ≤ 2 × B-RECOVER | R-80, R-133 | ✓ |
| 41 | SPEC-020-R-106 kill sites (commit … adoption) | R-77 | ✓ |
| 42 | SPEC-020-R-98 loss bounds 50 ms / 1 s | R-78 | ✓ |
| 43 | SPEC-020-R-110 journals per release | R-37 | ✓ |
| 44 | SPEC-020-R-112 deny-list and owner review at M12 | R-24, A.5 | ✗ F-07 |
| 45 | SPEC-021-R-221 golden command tests (reason codes, transposed layout) | R-53 | ✗ m3 |
| 46 | SPEC-021-R-222 ≥ 10,000 / ≥ 10⁶; Move rule | R-27, A.6 | ✓ |
| 47 | SPEC-021-R-224 ≥ 300 chord, ≥ 100 dynamic and tempo strings | A.6 | ✓ |
| 48 | SPEC-021-R-226 ≥ 500 rhythm cases, owner's printed sheet | A.6, R-112 | ✓ |
| 49 | SPEC-021-R-227 spelling corpus ≥ 20,000 notes | A.6 | ✗ m5 |
| 50 | SPEC-021-R-230 benchmarks and large-edit equality | A.6 | ✗ m4 |
| 51 | BENCH-T §3.6 kills during exports; ARCH-R-63 1 ms; BENCH-T §3.4 dither | R-77, A.1, R-66 | ✗ F-06 (exports); others ✓ |

## 4. Consistency: the conflicts the author flagged

| Conflict | Author's handling | Reviewer's proposed resolution | Document(s) that should change |
|---|---|---|---|
| **RD-1 vs ORCH-40×300** (X-01) | distinct C2 items | **Changed (F-08):** the corpus defers to SPEC-900's naming: one canonical ID per generated document, aliases recorded in the manifest; result records name the canonical ID. SPEC-900-R-18 (Draft) makes RD-1 ≡ ORCH-40×300 and adds ORCH-40×300-H (≈ 150,000 events). | SPEC-900 (decides, in review R8); then SPEC-010 §8, SPEC-020 §10, SPEC-021 §22, BENCH-T §2.3 adopt its names. SPEC-901 changed now. |
| **5 % vs 10 %** (X-02) | left to SPEC-900 | **Agreed:** SPEC-900 v0.1 X-04 uses 5 % for per-change instruction/allocation/memory counts and 10 % for nightly wall-clock medians (m17). SPEC-901 only reports. | BENCH-T §3.7 and SPEC-001-R-198 should cite SPEC-900's two thresholds. |
| **Two deny-lists** (X-05) | union, applied to all messages | **Changed (F-07):** one shared file, with each term's scope from its owning spec; whole-word matching; reviewed allowlist for musical words. | SPEC-020-R-112 and SPEC-021-R-229 should cite the shared list (their term lists stay). |
| PNG across platforms (X-03) | exact on one platform; R-72 across | agreed; consistent with SPEC-002-R-115 (D2) | BENCH-T §3.3 wording ("perceptual tolerance") should point to SPEC-901 R-72. |
| M03 "owner check: none needed" (X-04) | the written explanation is the checklist | agreed | ROADMAP M03 may say so. |
| Order of work (X-06) | REQ §10 (both platforms) followed; DN-17 | agreed | none (owner via DN-17) |
| Counts vs cost (X-07) | R-27 mechanism | agreed; extended to R-31's corpus (F-05, new X-09) | SPEC-002 C-18 |
| Power-cut hardware (X-08) | VMs first; `not run` otherwise | agreed; cost now in the R-160 register | DN-28 |

Other consistency checks with BENCH-T: the equivalence rules (BT-R-01), corpus rules (BT-R-02 to BT-R-06, all kept or tightened), golden review workflow, glyph-metric tests (1/100 staff space, five zooms, both paths — matches ROADMAP M05), RT soak (1 hour, 0 violations), milestone gates (BENCH-T §4 items 1–4) and the checklist rules (BENCH-T §5) are all respected. SPEC-900 and SPEC-901 must also agree on: the machine register (m14); reference-document names (F-08); feature-coverage documents (F-09); benchmark result records being SPEC-901 result records (SPEC-901 R-88 and SPEC-900's recording rules — consistent as far as checked).

## 5. Clean-room and legal soundness of the corpus

- **Exclusion of notation programs' material:** R-116 already excludes distributions, repositories, demo folders, templates, styles, test suites, sample collections, vendor score-sharing sites, sound sets supplied with MuseScore or legacy Jubelle, the legacy templates, and anything generated from them. Gaps (vendor-sponsored corpora hosted elsewhere; native-format files; recreation from memory; naming of test suites) are fixed by F-11.
- **Public-domain rule (R-118):** sound and conservative. Publication before 1 Jan 1931 puts a work in the U.S. public domain in 2026 (95 years from publication for works of 1930 and earlier, by the general rule; restored foreign works have the same term) — stated from general knowledge of the public Copyright Office guidance, `[confirm]` by the legal review the spec already asks for. The life + 70 condition covers most other markets. Gaps fixed by F-11 (editors, translators, modern typeset "editions"). Note that some countries have longer terms than life + 70; the spec's "most other countries" wording is honest about this.
- **Owner's private scores:** the file-level rules are good; the derived-material and execution gaps are fixed by F-01 and F-02.
- **Licences the owner has not approved:** CC-BY (F-11c) and MPL for veraPDF (already flagged in R-139). The PSF License of Python needs classification (m12). MusicXML specification examples depend on LR-06 (already `[confirm]`). No corpus rule now needs an unapproved licence.

## 6. Clean-room hygiene (SPEC-000 §4)

No finding. The golden formats (G1–G12), test IDs (`T-<module>-<nnnn>`), tier names, layer names and scenario-script syntax are the author's own and are reasoned from first principles; the cited sources are public literature (Claessen and Hughes; Chen et al.; Pillai et al.; Wang et al.; ITU-R BS.1770; Bello et al.; DeMillo et al.) and public tool documentation (libFuzzer's documented entry-point convention). The only black-box reference — the current Jubelle's command-line export options from the base program's published handbook — is labelled as such and confined to comparison runs (LR-16). No example, file name or structure resembles a particular program's test suite. F-11's new R-161 keeps it that way for the corpus that implementers will author.

## 7. Practicality

- **Tiers and counts:** PR at 30 min per platform is plausible for a small project only if PR runs on owner-provided machines or if the hosted allowance is enough; see F-10 (cost register; zero spending limit; `not run` on exhaustion). The R-27 mechanism for moving counts out of PR is good; R-31's matrix needed a covering design (F-05).
- **Golden updates:** the bless procedure (R-43 to R-49) is workable: candidates plus diff reports, a cause note, an independent reviewer, a bulk rule with random sampling, and no bless on a red build. For a mostly-agent team, "a different agent session" as reviewer is realistic.
- **Flaky tests:** workable and strict in the right place (no retries for deterministic tests; bounded quarantine that still runs and still counts as "not verified").
- **"Nothing is passed unless it ran":** enforceable for generated reports (records, R-05 hashing, INV-02, T-901-06); now also for hand-written claims (F-12).
- **Money:** see F-10. Nothing in the spec incurs a cost without the owner, once R-160 is in.

## 8. Testability

Every requirement and invariant is verifiable by a test of §9 or by a named review procedure (T-901-15). The process rules R-12 (lowest layer) and R-140 (own implementations) are review-verified, which T-901-15 permits. The owner-facing SHOULDs (R-108, R-151) are measured by the checklist header's time estimate and the owner's feedback. New requirements R-154 to R-162 each come with a test (T-901-07 extended, T-901-16 to T-901-19).

## 9. Applied and open

**Applied in SPEC-901 v0.2:** F-01 to F-12; m1, m2, m3, m4, m5, m6, m8, m13, m15, m17.
**Open (Minor):** m7, m9, m10, m11, m12, m14, m16, m18, m19 — listed in SPEC-901 §11.3 for the next revision.
**Other documents that should change (not edited by this review):** SPEC-020-R-112 and SPEC-021-R-229 (cite the shared deny-list, F-07); SPEC-010 §8, SPEC-020 §10, SPEC-021 §22 and BENCH-T §2.3 (reference-document names, after SPEC-900 is Reviewed, F-08); BENCH-T §3.7 and SPEC-001-R-198 (the two thresholds, m17); BENCH-T §2.2 (C3 rules, m19); BENCH-T §3.3 (X-03 wording); SPEC-900 (feature-coverage documents now owned by SPEC-901, F-09; machine-register ID in result records, m14).

**Status:** no Blocker remains → SPEC-901 set to **Reviewed (agent)**.

## 10. Decisions that need the owner
- **Q-901-11 (new, F-02):** how C1 work is run for the owner checks that use your charts (M04, M06–M09, M15, M21): (A) you start a plain "test my scores" action in a test build, or (B) an agent runs it on your computer with your written permission per set of files, and whether the agent may see anything beyond counts.
- **Q-901-12 (new, F-10):** approval for any of: Windows licences for test virtual machines, a Windows edition with Hyper-V, a Mac for macOS virtual machines, an Intel Mac, a cloud-sync account for the OneDrive test, and any paid CI. Proposed: none until needed; the affected tests are reported "not run" meanwhile.
- **Q-901-08 (reworded, F-11):** whether other people's free encodings may be used for import-robustness tests, and whether CC-BY (attribution) files are acceptable in addition to CC0.
- Existing questions Q-901-01 to Q-901-10 stand.
