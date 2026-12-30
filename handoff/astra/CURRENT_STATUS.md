# Current status (15 Dec 2026, about 15:10 CT)

Pinned to: specification repository `9cfce4174059b56d24e226de8760d32f7310f5c9` (this handoff is added on top; see `FILE_MANIFEST.md`); implementation repository `main` `57618da` (a docs-only task commit on top of `636daafc`). Facts here come from the repositories' own records (`PROGRESS.md`, `DECISIONS.md`, `tasks/REVIEWED.md`, `tasks/LAUNCH-LOG.md`) and from GitHub Actions run data read on 15 Dec. Where a number is the coordinator's own estimate, it says so.

## 1. Overall position
- **Phase:** milestone **M01 (score model and core foundations)** is the only implementation milestone started. M02 to M23 have **not** started (OD-915 forbids it until the first successful scan). Specification work for the whole product is largely written but mostly **not owner-approved**.
- **Specification:** about 22 numbered specifications plus architecture, benchmarks and roadmap exist. All are at "Reviewed (agent)" (an independent AI review, fixes applied) **except SPEC-001 v0.5, which is owner-approved (OD-912)**, and SPEC-906 v0.4 (Reviewed (agent), awaiting owner approval, **not approved**). Per the coordinator's earlier count, 21 of roughly 75 planned specifications are done; this is an estimate of scope, not a measured fraction of the product.
- **Implementation:** about 26,000 lines accepted across 8 reviewed tasks (all on unmerged stacked branches). Lines of code are not a progress measure of product features; nearly all of it is foundations, build, tests, provenance tooling and the scanner.
- **Merged to `main`:** nothing of the engine. `main` holds process files only (OD-908).
- **Time:** roughly 6 days since the main burst of implementation on 10 Dec, waiting on the scanner decision, plus 4 usage-limit interruptions in 12 days. The coordinator's schedule model (an unapproved estimate, not a measurement) puts a first usable build roughly 8 to 28 months away depending on assumptions.

## 2. Implementation branches (repository `nlinemusic/jubelle-next`)
All are stacked (each built on the previous reviewed commit), **nothing merged**. "Reviewed" means the coordinator checked file scope, CI, trailers, provenance and report and recorded the commit in `tasks/REVIEWED.md` (the coordinator does not read code for design; review is of scope, process and results). Quoted CI results are Linux GitHub Actions runs on the exact commit.

| Task | Branch | Reviewed commit | Status | CI run on that commit |
|---|---|---|---|---|
| T-M01-00 build system, pinned dependencies, CI | `impl/m01-t00-build` | `5a730c8` | Accepted | 48591728447 green |
| T-M01-01 core value types (exact rationals, etc.) | `impl/m01-t01-core-values` | `0e1e151` | Accepted | 48595795935 green |
| T-M01-02 persistent containers | `impl/m01-t02-core-persistent` | `94d5a22` | Accepted | 48661774251 green |
| T-M01-03 provenance checks | `impl/m01-t03-provenance` | `eebb7d7` | Accepted | 48666695283 green |
| T-M01-04 similarity scanner (first version) | `impl/m01-t04-simscan` | `1b9abc5` | Accepted as a base; **calibration not passing** | 48674547252 green (calibration test is an *expected failure*) |
| T-M01-04b independent re-implementation controls | `impl/m01-t04b-reimpl` | `484761b` | Accepted as a base | 48676256895 green |
| T-M01-04c calibration fix (canary defect) | `impl/m01-t04c-calfix` | `ae01f97` | Accepted as a base; **T-CAL-6 still fails; stopped as OD-911 requires** | 48897747038 green (calibration test expected failure) |
| T-M01-04d independent boilerplate list | `impl/m01-t04d-boilerplate` | `c17faeb` | Reviewed, **not accepted as a base** (did not fix false positives; lowered split-file recall) | 49020653941 green (seed 1 only) |
| T-M01-05b platform layer (fresh re-implementation) | `impl/m01-t05b-platform` | `3c07c33` (agent `3e83c72` + coordinator pin fix) | Accepted 15 Dec | 49638203064 green (earlier runs on `3e83c72` and `5cba9bf` failed before the fix) |
| T-M01-06b score model organisation (fresh agent) | `impl/m01-t06b-model-org` | base `701f6b4` (coordinator commit) | **Running now.** No agent code reviewed yet | 49639355366 green on the base commit only |
| T-M01-07a runtime logging (**Astra, parallel stream, OD-916**) | `impl/m01-t07a-runtime-log` | base `3c07c33`, branch head `5eb777f` (coordinator commit: task file, pins) | **Authorised and prepared; not started.** No agent code yet | none yet (branch just created) |
| T-M01-06c (next model task) | not started | — | Authorised only after 06b is reviewed and recorded (OD-909, OD-915) | — |
| **Quarantined** `impl/m01-t05-platform` (head `99a371c`), `impl/m01-t06-model-structure` (head `a719aef`) | — | — | **Quarantined (OD-914). Do not open.** | (the T-06 head's runs failed; irrelevant to you) |

Branch heads confirmed against GitHub on 15 Dec: `main` `636daaf`; t00 `5a730c8`; t01 `0e1e151`; t02 `94d5a22`; t03 `eebb7d7`; t04 `1b9abc5`; t04b `484761b`; t04c `ae01f97`; t04d `c17faeb`; t05 `99a371c`; t05b `3c07c33`; t06 `a719aef`; t06b `701f6b4`.

## 3. Actual CI status (honest summary)
- **Linux only** has ever run. Every accepted commit has a green Linux run; earlier failing runs were fixed before acceptance. The Linux workflow (guard, pin check, provenance job, 4 to 5 build presets including ASan+UBSan and single-thread, `simscan` job) takes about 4 to 5 minutes per run.
- **Windows and macOS CI has never run.** The workflows exist but are manual-only; their first results are unknown. The product targets both platforms.
- **The scanner's calibration test is an expected failure** in CI. The CI logs print only test *names*, not numbers, and **no committed calibration record (SPEC-906 R-110) exists**. The calibration numbers in `SCANNER_ASSESSMENT.md` therefore come from implementation-agent reports recorded in the ledger and are **unverified**.
- Of 62 workflow runs on the repository (as counted earlier on 15 Dec): 16 success, 12 failure, 34 cancelled (many cancellations were superseded pushes).

## 4. What is blocked, and why
1. **The first similarity scan has not run and cannot yet.** It needs (a) an owner-approved SPEC-906, (b) a genuinely isolated scan environment (separate Claude project; coordinator must verify isolation and cannot do so alone), (c) a calibration that meets SPEC-906's own rules. The owner has **not** approved SPEC-906 v0.4.
2. **Because of OD-908 and OD-915**, nothing is merged, and no implementation outside authorised M01 tasks may start (not M05, M10a, forks or further parallel branches). **OD-916 adds exactly one exception: Astra's T-M01-07a.**
3. **Open M01 items:** remaining model tasks after 06b (06c and any further listed in `tasks/M01/`), the provenance/scan validation gate, Windows/macOS CI proof.

## 5. Work in progress right now
- One implementation agent is running: T-M01-06b (Claude, above; it has pushed a first stage). Astra's T-M01-07a is authorised and its branch prepared but not yet started. No scanner run is in progress.
- This handoff is the only other activity. The R27 assessment of SPEC-906 v0.4 is finished and is background for you.

## 6. Outstanding tasks (not started; in rough order)
1. Owner decision on SPEC-906 (v0.4 as is; revised v0.5 incorporating C1 to C7; or another route). Nothing proceeds to a scan before that.
2. A scoped calibration-record task (D1) to measure and classify the current scanner's three flagged matches. **Not authorised.**
3. Creation and isolation check of the scan project; feasibility test (an owner-side preparation guide exists in the Claude project; not part of this handoff).
4. Review of T-M01-06b, then T-M01-06c, sequentially.
5. First scan and integration; then M02 onward. The coordinator's efficiency proposal (more parallel streams, milestone splits) is **unapproved**; only Astra's T-M01-07a (OD-916) is parallel.
6. Spec `[confirm]` items still open (MusicXML bend encoding, frame default height, SPEC-021 command definitions, glissando anchor rule); a refresh of the older handoff note for the Claude project; owner decisions DN-01 (UI toolkit) and other DN items (`DECISIONS_AND_CONSTRAINTS.md`).
