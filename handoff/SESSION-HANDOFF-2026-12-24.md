# Jubelle Next: coordinator session handoff (24 Dec 2026)

Written by coordinator session 2 (ENV-C2) for the next coordinator session. Read this first, then `CLEANROOM.md`, `DECISIONS.md` (OD-901 to OD-928) and `jubelle-next/tasks/M01-EXIT-CHECKLIST.md`.

## 1. What the project is
Jubelle Next: a clean-room, proprietary, commercial music notation application for Windows and macOS, built from scratch by AI agents. The owner is a composer and arranger, not a programmer; explain things plainly. No MuseScore code may ever enter it; a similarity scanner (SPEC-906) is the main safeguard.

## 2. Repositories (both public by the owner's choice; never change visibility)
- `nlinemusic/jubelle-next-specs`: specifications, decisions, reviews, handoffs. The coordinator commits to `main`.
- `nlinemusic/jubelle-next`: code. `main` holds process files only (tasks/ ledger, approved spec copies, the manual CI workflow file). All code lives on stacked task branches; **nothing is merged into `main` before a successful similarity scan** (OD-908, OD-922).
- **Quarantined, never open or use:** `impl/m01-t05-platform`, `impl/m01-t06-model-structure` (OD-914). Never access `nlinemusic/stavelle` (legacy).

## 3. Roles and rules you must keep
- **You (coordinator) write process documents only**, never normative spec text or product code. Fresh agents write specs (ENV-A) and code (ENV-I), each in a fresh single-branch clone with the launch preamble (`jubelle-next/tasks/LAUNCH-PREAMBLE.md`) and a task file in `tasks/M0x/`.
- **The coordinator may run the scan** (OD-923), but only through a fresh operator agent in its own folder; you see only its report, never foreign code; the corpus is fetched fresh per run and deleted after.
- Before each code commit: `python3 tools/cleanroom_guard.py` must print `clean`; `python3 tools/provenance/provenance.py check --tier pr` must have 0 failures. Commit with `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`; trailers in the **final paragraph**. Coordinator commits must **not** carry a `Jubelle-Session:` line (it breaks PV-01). Never force-push; never delete branches.
- Every task: review (scope vs grant, trailers, CI on the exact commit, provenance), then record in `jubelle-next/tasks/REVIEWED.md` and `tasks/README.md`, and add a line to `tasks/LAUNCH-LOG.md`.
- Ask the owner before anything destructive, irreversible, costly, licensing-related or public; otherwise decide routine matters yourself (OD-919) and keep developing while CI runs; batch changes; be credit-efficient. Record owner decisions verbatim as OD rows.
- Helper scripts (committed in this repo, `tools/coordinator/`): `mkspecsjson.py` rebuilds `provenance/specs.json` from a clone's history; `tasks_prov.py` writes the `tasks/PROVENANCE.json` process record; `addhist.py <session>` adds coordinator history entries to model unit records.
- **Preparing a task branch** (pattern used for every task): clone the base branch single-branch into `/home/claude/jn-<task>`, create the task branch, copy `tasks/` (and `specs/approved/` if changed) from `main`, run `tasks_prov.py`, rebuild pins if specs changed, commit as coordinator, push, then launch a fresh agent pointing at the task file.

## 4. Where things stand
### M01 (score model and core foundations): nearly done
- All reviewed M01 work is joined on **`cand/m01` at `ef076ae`**, green on Linux, Windows and macOS in every flavour including ASan. This is the commit the first scan will examine.
- Done: core, platform, logging/scheduler/settings/snapshots/audio boundary/I/O lanes (Astra, GPT), the full SPEC-001 model (06b–06h), deterministic generator for ORCH-40×300 and BB-18×200, 10⁶ random sequences, snapshot publish 6 µs.
- **Misses to fix:** (1) model memory 508 MiB vs 120 MB budget (objects stored at largest-variant size) → **T-M01-12**, queued, runs after T-M02-04 (same files); (2) snapshot acquire allocates once in 20,000 (also T-M01-12); (3) owner's plain-language model summary (coordinator to write, from the model's `[confirm]` lists).
- Open for M03: R-109 Windows extended-length paths.

### M02 (editing engine): in progress (OD-922 allows it before the scan)
- Done: T-M02-01 undo/redo history (exit criterion met), T-M02-02 rhythm engine, T-M02-03 note input.
- **Running when this session ended:** **T-M02-04 incremental model validation** on `impl/m02-t04-incremental-validation` (edits take 30 ms–3 s because the model re-validates the whole document; target ≤ 2 ms). If it has not reported, check the branch: if work is pushed and CI green, review it; otherwise relaunch a fresh agent with the same task file.
- Next M02 tasks: editing existing music (SPEC-021 §9), copy/paste (§10), structure and transposition (§11–12), linked passages (§19), Find and Select (SPEC-023); then the M02 exit measurements.

### The similarity scan (SPEC-906 v0.7 approved, OD-927): calibration unpassed
- Scanner tooling complete: CAL-007 meets every detection target on every seed (both plant draws; split canary 24/24); report validator hardened.
- **False alarms:** honest practice code is flagged at about 13–16 per 1,000 lines (GPT-written controls only slightly lower than Claude-written ones), so it is genuine convergence of short standard functions.
- **Blind check BS-001:** package A done by a fresh Claude operator (provisional, OD-928): 116/120 copies caught but **98/111 honest pieces classed as copying** → the v0.7 tests do not discriminate as applied. Main cause: the operators' reference set holds only RFC 4648, so textbook/convention exclusions can never be cited; plus CT-5 wording classes code matching *unrelated* code as F2. Summary: `reviews/scan/BS-001-operator-A-provisional-score.md`.
- **Package B** (for a non-Claude operator, e.g. GPT when the owner's credits renew) is on branch `blind/bs-001-operator-B` of this repo; prompt: "You are an independent classifier… Your entire package is at https://github.com/nlinemusic/jubelle-next-specs/tree/blind/bs-001-operator-B … use only that branch … give me the completed answer file."
- **The sealed answer key and operator A's answers are NOT in any repository** (the repo is public). The owner holds them as files `BS-001-key.json` (SHA-256 `b7c549ce…acde`, matches `SEALED.md`) and `BS-001-answers-A.json`; he will attach them when needed. Never give them to an operator; do not publish per-item results until B is done.
- **Proposed next steps, awaiting the owner's yes:** (1) a curated, citable reference set for operators (textbook algorithms and conventions, own words with citations); (2) SPEC-906 v0.8 to fix the CT-5 "unrelated code" wording (fresh spec agent; owner approves); (3) re-run the blind check with fresh plants.
- Still needed before the first real scan: classification passing, the owner's ceiling decision (OD-924 conditional decision did not take effect), dry run D4.

## 5. Waiting on the owner
1. Yes/no on the reference set and the SPEC-906 v0.8 wording fix (section 4).
2. Package B by GPT or another non-Claude AI when available.
3. Later: the model summary check, the L-TOK ceiling decision after classification.

## 6. Key records
- Decisions: `DECISIONS.md` (OD-901 to OD-928). Progress: `PROGRESS.md`. Reviews: `reviews/` and `reviews/scan/`.
- Ledger: `jubelle-next/tasks/REVIEWED.md`, `tasks/README.md`, `tasks/LAUNCH-LOG.md`, `tasks/M01-EXIT-CHECKLIST.md`.
- Astra (GPT) handoff and task files: `handoff/astra/`. Scan operator sheet: `handoff/scan-operator/OPERATOR_INSTRUCTIONS.md`.
- Owner preferences: credit-efficient, few but meaningful agents (max 3 at a time), report blockers/decisions/milestones briefly, don't stop for routine approval, never weaken clean-room, provenance, licensing or scan safeguards.
