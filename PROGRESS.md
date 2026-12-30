# Jubelle Next: progress (only what is actually done and checked)

## 1 Dec 2026

### Legacy preservation (in the legacy repository `nlinemusic/stavelle`, additive only)
- [x] `engine/next` frozen at `1a837389`; freeze marker branch `legacy/engine-next-frozen-2026-12-01` pushed (verified with `git ls-remote`). A local annotated tag exists too; the proxy refused tag pushes.
- [x] Uncommitted working tree (5 modified and 4 untracked files, including the 1,389-line accidentals/shape port) preserved, without touching the working tree, as commit `32384bda` on branch `legacy/engine-next-wip-2026-12-01` (pushed, verified). The working tree still shows the same 9 changes.
- [x] The old stash (25 Nov) preserved as branch `legacy/stash-2026-11-25` (pushed, verified).
- [x] Records of the 19 Nov release preserved on branch `legacy/records-2026-12-01` (commit `5feda186`, pushed): release metadata, `SHA256SUMS`, `SHA256SUMS.sig`, CI run metadata and **full logs** of the build and publish runs, the working-tree diffs and the ref list.
- [x] Installer copies downloaded and checked against `SHA256SUMS` (both OK). They are kept in the session workspace; the GitHub release is untouched.
- [x] Evidence: the Windows build log of the run that made the MSI shows `fdk-aac.lib` built, then `Jubelle.exe` linked, then the MSI generated. The macOS DMG contains FDK strings, and the word "Fraunhofer" is absent.

### Clean-room environment
- [x] Local repositories created: `/home/claude/jubelle-next-specs` (specification) and `/home/claude/jubelle-next` (implementation), both empty of legacy material.
- [ ] Push to GitHub: **blocked**. This session can't create repositories, and the owner has been asked to create them (DN-02).
- [x] `CLEANROOM.md`, `inputs/SCREENING.md` (allowlist), `specs/SPEC-000-process.md`, `DEPENDENCIES.md`, `LEGAL_RISKS.md`, `DECISIONS.md`, `PROVENANCE.md` written.
- [x] The owner's 1 Dec brief and messages stored verbatim in `inputs/user/`.
- [x] A1 (fresh screening agent) could not read the owner's project documents: subagents have no project tool. It wrote a Draft 0 inventory from `inputs/user/` only, kept in `sessions/` as superseded.
- [x] Screening done by the coordinator under the allowlist rules (a documented deviation; LR-04): `inputs/screened/feature-brief.md` (sections A–AD), `big-band-harmony-requirements.md`, `condensing-requirements.md`. Screening is now complete: all 33 allowlisted documents read (sections A–AL).
- [x] The owner's 14 Nov authoritative requirements copied verbatim into `inputs/user/`.
- [x] A1b (fresh agent): `FEATURE_INVENTORY.md` (771 items, open owner decisions OD-01..32) and `BACKLOG_CURRENT_JUBELLE.md` (BL-001..040). Draft.
- [x] A2 (fresh agent): `architecture/ARCHITECTURE.md`, `architecture/BENCHMARKS-AND-TESTING.md`, `ROADMAP.md` (22 milestones). Draft.
- [x] A3 (fresh agent): `specs/SPEC-001-score-data-model.md` (207 requirements, 50 invariants, owner questions Q-01..Q-20). Draft.
- [x] R1 (fresh reviewer): SPEC-001 → **v0.2, Reviewed (agent)**. 0 Blockers; 13 Majors applied; 24 Minors open; new questions Q-21..Q-24. Copied to `jubelle-next/specs/approved/` with its SHA-256 (awaiting the owner's approval).
- [ ] R2 (fresh reviewer) for the architecture and roadmap: running.
- [ ] Fresh agents for SPEC-010 (native project format), SPEC-020 (editing operations), SPEC-021 (undo, journal, recovery): running.

### Legacy remediation (Stable Jubelle; separate from Jubelle Next)
- [x] The MSI inspected by a read-only CI run (`46778546131`): `Jubelle.exe` contains the FDK strings; no FDK notice installed.
- [x] Remediation plan written (legacy records branch and the claude.ai project).
- [x] Corrected source prepared on `jubelle/stable-fdkfree-4.7.7` (FDK removal plus THIRD-PARTY-NOTICES). **Not built:** starting CI builds was refused to this session; the owner needs to start them (DN-14).

## 4 Dec 2026 (coordinator session 2, ENV-C2)
- [x] Both repositories on GitHub (owner, DN-02); cloned at `aae4f76` (specs) and `f982056` (implementation).
- [x] Prompts stored and fresh agents started (at most 3 at a time): R2b (finish the architecture review), A-SPEC-021b (finish SPEC-021 from §7.13), A-SPEC-010b (SPEC-010 completeness check).
- [x] R2b: architecture review completed. ARCH-001, BENCH-T and ROADMAP v0.3 are **Reviewed (agent)**: 0 Blocker, 11 Major (all applied), 37 Minor. New owner decisions DN-20..DN-25; D-24 (WiX) set to "Needs owner"; DN-17 items 13–15 added.
- [x] SPEC-010 v0.2 (Draft): completeness check done (A-SPEC-010b). Review R3 running.
- [x] SPEC-020 v0.2 (Draft): completeness check done (A-SPEC-020b).
- [x] R4: SPEC-020 v0.3 **Reviewed (agent)** (1 Blocker and 8 Majors fixed; 29 Minors open). Copied to `jubelle-next/specs/approved/` (guard clean). Its M9 and C-20/C-21 need changes on SPEC-010's side, after R3.
- [x] SPEC-021 v0.2 (Draft): completed from §7.13 (A-SPEC-021b); 24 owner questions with proposed answers in use. Review R5 running.
- [x] SPEC-002 v0.1 (Draft): written (A-SPEC-002r; interrupted at the usage limit ~14:00 CT and resumed 19:20 CT).
- [x] R6: SPEC-002 v0.2 **Reviewed (agent)** (13 Majors fixed; 19 Minors open). Copied to `jubelle-next/specs/approved/` (guard clean). LR-17 (hazard-pointer patent status) added for the owner.
- [x] R3: SPEC-010 v0.3 **Reviewed (agent)** (13 Majors fixed, including R4's SPEC-010-side items; 30 Minors open). Copied to `jubelle-next/specs/approved/` (guard clean). SPEC-010 and SPEC-020 now agree on every interface point.
- [x] R5: SPEC-021 v0.3 **Reviewed (agent)** (1 Blocker and 11 Majors fixed; 20 Minors open). Copied to `jubelle-next/specs/approved/` (guard clean).
- [x] SPEC-900 v0.1 (Draft): performance budgets written (A-SPEC-900). Review R8 running; it must settle the reference-score naming (RD-1 vs ORCH-40×300) across BENCH-T, SPEC-010, SPEC-020, SPEC-021 and SPEC-901.
- [x] SPEC-901 v0.1 (Draft): test strategy written (A-SPEC-901). Review R7 running.
- [ ] SPEC-023 (selection, clipboard, Find and Select): running.
- [ ] Small follow-ups owed by other specs (from R3, R4): SPEC-001 m13 and R-008's "SPEC-09x"; SPEC-020 R-77 case, §1.2's SPEC-011 mention, R-133's write-through doubt (C-25); SPEC-010-R-31 to name the `editing` member of clipboard fragments; SPEC-020-R-23 merge row for Properties edits, and I-6/I-7 marked answered; SPEC-001 to allow an event to change between chord, rest and space keeping its ID (C-21-15); ARCH-R-19's recovery wording; register ZIP, hashing and build-time tools in `DEPENDENCIES.md`; from R6: SPEC-010-R-41/R-72 notifications "posted to the editing context", SPEC-010-R-50 failed save cancels the close, SPEC-020-R-59 digest records in a background job.
- [ ] Follow-ups from R2b, queued: next draft of the inventory to give FB §AE–§AL items IDs and fill its `M?` targets (fresh agent); R2's m-26 and m-36 to SPEC-001's next revision; register RapidCheck, minizip, simdjson (and Lua if chosen) in `DEPENDENCIES.md` before use.

### Legacy remediation (separate)
- [x] DN-14: Build: Windows and Build: macOS started on `jubelle/stable-fdkfree-4.7.7` (`a1436101`), testing mode, `publish=off`. Results: macOS succeeded; Windows MSI succeeded; Windows portable failed (Build step). No release published. Owner to test the MSI and DMG from the run pages, and decide whether the portable build should be fixed.

## 5 Dec 2026 (coordinator session 2, continued)
- [ ] SPEC-023, R7 (review of SPEC-901) and R8 (review of SPEC-900) were interrupted at the 5-hour usage limit on 4 Dec (~21:30 CT; SPEC-023 had 808 lines saved, the reviewers nothing yet). All three resumed 5 Dec 14:05 CT.
- [x] SPEC-023 v0.1 (Draft): selection, clipboard, Find and Select (A-SPEC-023). Needs a review later.
- [ ] SPEC-141 (linked passages): running.
- [x] R7: SPEC-901 v0.2 **Reviewed (agent)** (1 Blocker on owner-score privacy and 11 Majors fixed). Copied to `specs/approved/`. DN-33..DN-35 added.
- [x] R8: SPEC-900 v0.2 **Reviewed (agent)** (1 Blocker on reference-score naming and 11 Majors fixed). Copied to `specs/approved/`. DN-36, DN-37 added.
- **Implementation gate (handoff §4 step 8):** SPEC-001, SPEC-002, SPEC-900 and SPEC-901 are now all at least Reviewed (agent). **Still required: the owner's review of SPEC-001.** No program code until then.
- [ ] R9 (review of SPEC-023): running. SPEC-141: running. SPEC-906 (provenance and similarity scan, needed by M01; ROADMAP order 4a): running.
- [ ] Queued after these: one fresh agent to apply the small cross-spec follow-ups the reviews named (reference-score names in SPEC-001, SPEC-010, SPEC-020, SPEC-021, SPEC-901, BENCH-T; R-008's "SPEC-09x"; the other items listed above), then reviews of SPEC-141 and SPEC-906, then ROADMAP §3 from SPEC-012.
- [x] SPEC-141 v0.1 (Draft): linked passages (A-SPEC-141). Review R10 running.
- [x] R10: SPEC-141 v0.2 **Reviewed (agent)** (5 Majors fixed: warnings and confirmations before any link command replaces notes or deletes bars; unlinking never deletes music). Copied to `specs/approved/`. Follow-ups for SPEC-021, SPEC-900, SPEC-901, SPEC-023 listed in the review.
- [ ] A-XREF-1 (cross-spec follow-ups): running. SPEC-001 will become v0.3 with a change log listing every change since v0.2, for the owner's review.
- [x] R9: SPEC-023 v0.2 **Reviewed (agent)** (14 Majors fixed). Copied to `specs/approved/`. DN-38, DN-39 added. Its follow-ups for SPEC-021 (R-020 default filter, R-099), SPEC-001 (R-038, R-166), SPEC-020 (cite SPEC-023-R-129), SPEC-900 (B-SELECT, B-FIND, B-CLIP) and SPEC-141 §7.1 are queued for a second follow-up pass (A-XREF-2), after A-XREF-1.
- [ ] SPEC-012 (MusicXML, ROADMAP order 12): running.

## 6 Dec 2026 (coordinator session 2, continued)
- [x] SPEC-906 v0.1 (Draft): provenance records and similarity scan (A-SPEC-906). Review R11 running.
- [ ] A-XREF-1 and SPEC-012 were interrupted at the usage limit on 5 Dec and resumed 6 Dec 11:30 CT.
- [x] A-XREF-1 done: SPEC-001 is now **v0.3** (the version for the owner's review; its change log lists every change since v0.2). Six specs re-copied to `specs/approved/` with new hashes.
- [ ] A-XREF-2 (follow-ups from R9): running.
- [x] A-XREF-2 done: **SPEC-001 is now v0.4, the version for the owner's review.** Six specs re-copied to `specs/approved/`.
- [x] Leftovers SPEC-023 R-118 row 10 and SPEC-021-R-005 step 0: done in R16.
- [ ] SPEC-013 (MIDI files): running.

## 8 Dec 2026 (coordinator session 2, continued; the weekly usage limit stopped work from 6 Dec afternoon until 8 Dec 13:00)
- [x] SPEC-012 v0.1 (Draft): MusicXML (A-SPEC-012). Review R12 next.
- [x] R11: SPEC-906 v0.2 **Reviewed (agent)** (Blocker: the scan operator must work in a separate AI context and never be the coordinator). Copied to `specs/approved/`. DN-40..DN-42 added.
- [ ] Follow-ups from R11 for a later consistency pass (A-XREF-3): ARCH-R-60's example ("for example the coordinator" → a dedicated operator); BENCH-T §4 item 3 wording; SPEC-901's duplicate R-162 (one needs a new number) and its PV references; DEPENDENCIES Python licence (PSF-2.0) classification; FEATURE_INVENTORY COM milestones; the common prompt preamble (no reading past conversations or memory; deny-list; web-access record). ENV-I and ENV-V to be added to `PROVENANCE.md` once the owner has seen DN-41/DN-42.
- [x] SPEC-013 v0.1 (Draft): MIDI files (A-SPEC-013). Review R13 running.
- [x] R12: SPEC-012 v0.2 **Reviewed (agent)** (13 Majors fixed). Copied to `specs/approved/`. Follow-ups for A-XREF-3: SPEC-010 (structured report locations, shared outcome model, `.mxl` ZIP rules), SPEC-001 (stemless notes, guitar bends and slurs, break origin `import`, hiding a staff over a range, drum keys from 0), SPEC-023 (clipboard alignment), SPEC-901 (normaliser element list, fuzz save-reload check), DEPENDENCIES (a Unicode normalisation service: needs the owner if a new library). SPEC-012 and SPEC-013 must agree on the import report, outcomes, limits, cancellation, MIDI numbering and export summary (R12 §5).
- [x] SPEC-031 v0.1 (Draft): music fonts, SMuFL and text (A-SPEC-031). Review R15 running.
- [x] R13: SPEC-013 v0.2 **Reviewed (agent)** (9 Majors fixed: compound meters, exact-file swing, shortened notes, grace notes, pickups, transcription time limit, pitch-bend range, round-trip claims, drum tracks). Copied to `specs/approved/`. DN-43 added. Follow-ups for A-XREF-3: SPEC-012 (percussion key table, general "Partial" outcome), SPEC-001 ("imported" tempo-take source; import source and options field), SPEC-021 (recording adopts SPEC-013's transcription engine), SPEC-900 (memory ceiling ~1.3 GB, benchmark rows), SPEC-901 (Appendix A check for the fuzz oracle), DEPENDENCIES (libremidi for device I/O only).
- [x] SPEC-050 v0.1 (Draft): display list and rendering (A-SPEC-050). Review R14 running.

## 9 Dec 2026
- Owner asked for a decision brief and for lean use of agents; brief given in chat (recommendations on SPEC-001 review, DN-40..DN-43, Q-12-01). No new agents until the owner answers.
- [x] R14: SPEC-050 v0.2 **Reviewed (agent)** (9 Majors fixed). Copied to `specs/approved/`. Follow-ups (for a later combined pass): SPEC-031 must agree on seven points (R14 §3); SPEC-901 G3/G4g additions; SPEC-002 tile-cache release; SPEC-900 T-03 split; m19 licence wording (zlib/MIT need registering, not owner approval).
- [x] R15: SPEC-031 v0.2 **Reviewed (agent)** (8 Majors fixed, incl. a staff-height check that would have rejected every real font). Copied to `specs/approved/`. Owner items added to Q-031-03 (Gootville's origin), Q-031-04 (Finale fonts' availability), Q-031-13 (Skia text modules and ICU, DN-24). Follow-ups for the next combined pass: SPEC-050 (em size, variation axes), SPEC-002 R-185, SPEC-001 font-record field, SPEC-901 glyph gate, ARCH §5.7 wording, DEPENDENCIES/LEGAL_RISKS (HarfBuzz Old MIT, Gootville origin, Unicode data licence, Finale fonts).
- Owner answered the brief on 9 Dec (DECISIONS Part 3, OD-901..OD-907). **SPEC-001 v0.4 Approved (owner).**

### 9 Dec, after the owner's decisions
- **OD-903 isolation check (coordinator, from Anthropic's public support pages, 9 Dec):** each Claude project has its own memory; past-chat search is limited to the project it runs in; project files belong to one project. **But by default a chat in a project also uses the account's general memory**, so isolation is not automatic. It is achievable with configuration, to be set by the owner and confirmed by the operator on its first run: (1) a new project used only for scanning, with no project files except the operator's scan instructions; (2) that project's memory set to keep it **separate** from the account's other memory; (3) every scan chat started **with memory off**; (4) no chats moved into or out of it; (5) the operator's first act each run is to confirm it sees no memory, no past chats and no files other than its instructions, and to stop if it does. Not needed until the first scan (before any merge); the scanner code itself must be written first.
- [x] R16 combined re-review (OD-904): done. 15 documents updated (all still Reviewed (agent)); 13 specs re-copied to `specs/approved/`. Open from it: 13 proposed SPEC-001 changes (owner, before the phase-2 model tasks); a standing rule for future consistency revisions (owner, optional); remaining `[confirm]` items (SPEC-013 parser memory ceiling, SPEC-021 recording contract, SPEC-050 font variation axes, SPEC-031 X-031-04/05); FEATURE_INVENTORY COM milestones (next inventory draft).
- [ ] SPEC-051 after the re-review; then the engraving specs in ROADMAP §3 order.
- [x] M01 phase-1 Copilot tasks written: `jubelle-next/tasks/` (shared rules; T-M01-00 build and CI; 01 exact time, IDs, results; 02 persistent containers; 03 provenance checks; 04 our own similarity scanner; 05 platform basics), each owning separate directories (jubelle-next commit fa6ee14). Stacked branches with a reviewed-commit ledger, no integration branch (OD-908). **Not handed out** until the owner confirms Copilot's public-code setting is Block. Phase 2 (logging, scheduler, settings, the model, invariant checker, snapshots, generator) written after phase 1 is reviewed.
- [ ] T-M01-00 (Copilot, build system and CI): authorised 9 Dec 13:08 CT; the owner relays the task. Coordinator reviews the branch before T-M01-01 is authorised.
- [x] SPEC-051 v0.2 (PDF, SVG and PNG output) **Reviewed (agent)** after R17 (8 Majors fixed). Copied to `specs/approved/`. Owner questions Q-051-01..08 open with defaults (to be brought to the owner in one batch).
- [x] SPEC-030 v0.2 (engraving overview and style model) **Reviewed (agent)** after R18. Copied to `specs/approved/`. Owner questions Q-030-02..04 open with defaults. Follow-ups for a later combined pass: SPEC-050-R-45 (erasure masks above staff lines), SPEC-031-R-76 and SPEC-050-R-11a (braces from font alternates; stretching only a reported fallback), SPEC-900, ARCH (review R18 §4).
- [x] SPEC-032 v0.2 (layout pipeline, caching, incremental layout) **Reviewed (agent)** after R19. Copied to `specs/approved/`. Owner questions Q-032-01..03 open with defaults. Follow-ups for other specs: review R19 §5.
- [x] SPEC-040 v0.2 (spelling and courtesy accidentals) **Reviewed (agent)** after R20. Copied to `specs/approved/`. Owner questions Q-040-01..05 open (Q-040-01, courtesy accidentals on/off for new scores, is the main one; default off as tested). Follow-ups: review R20 §4 (SPEC-030's courtesy-default table row, SPEC-021, SPEC-032, SPEC-012, SPEC-013, SPEC-901).
- [x] SPEC-033 v0.2 (notes, chords, rhythm shaping) **Reviewed (agent)** after R21. Copied to `specs/approved/`. Owner questions Q-033-01..04 (beaming and voice house-style choices) open with defaults. Follow-ups: review R21 §4 (SPEC-032 S1 row, SPEC-030 tie wording, SPEC-035, SPEC-012 stemless override, SPEC-036).

## 10 Dec 2026
- Owner: "Just continue without Copilot" (OD-910). Implementation now by fresh Claude implementation agents, each in its own git worktree, with `jubelle-next/tasks/LAUNCH-PREAMBLE.md` + the task file as its complete instructions.
- [ ] T-M01-00 (build system, CI, test harness): fresh implementation agent started 10 Dec in worktree `/home/claude/jn-t00`, branch `impl/m01-t00-build` from `main` 9058526. Coordinator reviews before T-M01-01..05 are authorised.
- [x] SPEC-034 v0.2 (horizontal spacing, line breaking) **Reviewed (agent)** after R22. Copied to `specs/approved/`. Owner questions Q-034-01..04 open (Q-034-01's default differs from the old Jubelle). Proposed SPEC-001 clarifications P-034-01..03 join the SPEC-001 v0.5 list.
- [x] SPEC-035 v0.2 (vertical and page layout) **Reviewed (agent)** after R23. Copied to `specs/approved/`. Owner questions Q-035-01..05. **All six M06 engraving specifications (030, 032, 033, 034, 035, 040) are now Reviewed (agent).** Their cross-spec follow-ups (reviews R18–R23) are queued for one combined pass.
- [x] R24 (engraving consistency pass): done; 16 documents updated, all still Reviewed (agent); 14 specs re-copied to `specs/approved/`. **One merged list of 25 proposed SPEC-001 changes** (review R24 §SPEC-001; 4 needed, 6 wording only) awaits the owner as one item. New owner items from R24: ORCH reference staff 4 mm (SPEC-900 C-20); whether SPEC-021 Q-21-20 is covered by SPEC-040's questions.

## 11 Dec 2026 (coordinator session 2)
- Owner decision OD-911: SPEC-001 v0.5 change set approved as recommended (see DECISIONS). Prompts stored: `sessions/2026-12-11-A-SPEC-001-v0.5.prompt.md` (writer) and `sessions/2026-12-11-R25-review-SPEC-001-v0.5.prompt.md` (independent reviewer). Run one after the other, after T-M01-04c, so only one agent runs at a time.
- Implementation (jubelle-next `tasks/REVIEWED.md`): T-M01-02, T-M01-03, T-M01-04 and T-M01-04b reviewed and recorded on 10 Dec, all unmerged. Scanner calibration fails T-CAL-6 (and the canary on one seed); T-M01-04c is fixing it under OD-911's limits. It was interrupted by the usage limit and is resumed.
- SPEC-001 v0.5: draft by A-001v05 (55c5952), independent review R25: 0 Blocker, 1 Major (M1, overlap after bar moves, left as Q-27 for the owner), 9 Minor; R25 corrected R-219, R-056 and Q-27 and set the status to Reviewed (agent), awaiting owner approval. `jubelle-next/specs/approved/` still holds v0.4 until the owner approves v0.5. Follow-ups after approval: SPEC-010-R-25 and SPEC-020-R-115 save stamps (m3), SPEC-021-R-120 re-barring (m8), SPEC-012 R-74/R-97, SPEC-013 R-27/R-101, SPEC-030 R-81, SPEC-035 R-51 and C-035-04.
- T-M01-04c reviewed (ae01f97): canary bug fixed, T-CAL-6 still missed; owner asked to choose (b) independent boilerplate list (recommended), (a) or (c).

## 12 Dec 2026
- OD-912: SPEC-001 v0.5 approved with defaults; option (b) for the scanner.
- A-XREF-3 (fresh agent): owner answers Q-27..Q-32 recorded in SPEC-001 (status Approved (owner), OD-912); consistency edits: SPEC-010 0.6, SPEC-012 0.5, SPEC-013 0.5, SPEC-020 0.7, SPEC-021 0.8, SPEC-030 0.4, SPEC-035 0.4 (statuses unchanged). Open: R25 m5, m9 and one Q-27 follow-up (an older range enclosing a new one), plus `[confirm]`s for MusicXML bend encoding, frame default height on load, SPEC-021 command definitions. Bookkeeping left: SPEC-031 X-031-02/03, SPEC-034 P-034-01..03, SPEC-040 P-040-01 can be marked applied at their next revision. `specs/approved/` in jubelle-next not yet updated: waits for the owner's go-ahead after the change summary.

## 15 Dec 2026 (coordinator session 2, continued; OD-915)
- [x] Owner decisions of 14:54 CT recorded as OD-915 (no implementation outside authorised M01 work; mandatory scan before every integration batch; SPEC-906 v0.4 not approved; isolation guide requested).
- [x] R27 (fresh ENV-A agent): independent rigor assessment of SPEC-906 v0.4 (`reviews/SPEC-906-v0.4-rigor-assessment-R27.md`). Verdict: Yes, with conditions. Seven conditions before approval (C1 to C7), four before the first real scan (D1 to D4). No specification edited; SPEC-906 v0.4 stays unapproved.
- [x] Isolated scan setup guide and the changes a mandatory scan per batch needs: written for the owner (project doc); no change made.
- [ ] T-M01-06b relaunched (fresh ENV-I agent, same clone) after OD-915; running.
- [x] OD-916 (owner, 15 Dec ~15:25 CT): Astra (GPT) authorised for ONE parallel task, T-M01-07a (SPEC-002 logging) on `impl/m01-t07a-runtime-log`. Task file, ledger rows and branch prepared (branch head 5eb777f). Handoff package in `handoff/astra/`. Astra not yet started; no scan run; SPEC-906 v0.4 still unapproved.
- [x] 17 Dec: A-906v05 (fresh ENV-A agent): SPEC-906 v0.5 drafted (R27 C1 to C7 met in text; D1 to D4 as R-145; R26 M1, M2 closed; new R-142 to R-145, T-906-28 to T-906-30, Q-906-15 to Q-906-20). Status Draft (v0.5), not owner-approved; independent review next.
- 27 Dec: A-906v08 (fresh ENV-A agent): SPEC-906 v0.8 drafted (CT-5A unrelated-job test; reference set REF-001 in force for X2/X3, with an add-entry process; BS-001 recorded as not passed). Status Draft (v0.8), not owner-approved; v0.7 stays in force; no parameter, lane, target or ceiling changed.
