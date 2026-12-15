# Astra's task, ownership, isolation and access

## 1. The task: T-M01-07a Runtime A1, logging (SPEC-002 §5.10)
Authoritative task file (in the implementation repository, branch `impl/m01-t07a-runtime-log`): `tasks/M01/T-M01-07a-runtime-logging.md`. If this summary and that file differ, **the task file wins**.

| Item | Value |
|---|---|
| Task ID | `T-M01-07a` |
| Branch | `impl/m01-t07a-runtime-log` (exists; base `3c07c33` plus one coordinator commit `5eb777f`) |
| Specification | SPEC-002 v0.4 (Reviewed (agent), **not** owner-approved; used provisionally), §5.10, requirements R-99 to R-112 and R-114; R-166 (producer cost target); logging tests from §9 |
| Depends on (all reviewed and in your base) | `jubelle_core` (results, time, IDs; T-M01-01/02) and `jubelle_platform` (threads, clocks, files; T-M01-05b) |
| Out of scope | R-113 (Diagnostics view), the task scheduler (T-M01-07b, **not authorised**), settings, crash reports, any JSON library or new dependency |
| Expected new files | `src/runtime/CMakeLists.txt`, `src/runtime/log/*`, `src/runtime/include/jubelle/runtime/*`, `tests/runtime/*`, a `PROVENANCE.json` per new unit; one added `add_subdirectory` line each in root `CMakeLists.txt` and `tests/CMakeLists.txt` |
| Tests | named by requirement ID; concurrency tests on the sanitizer, single-thread and TSan presets; R-166 measured and reported with numbers; privacy test (no content can reach a record) |
| Why this task | It is part of M01's stated scope ("logging, task scheduler"), needed by every later milestone, touches **no model code** (Claude's active tasks), needs no interface that is still changing, has precise testable requirements, and is real product infrastructure (privacy-by-construction logging, crash-report ring, rotation) rather than throwaway work. The scheduler is the natural next task but depends on decisions about snapshots, so it is deferred. |

## 2. File ownership
| Owner | Files |
|---|---|
| **Astra (T-M01-07a)** | `src/runtime/`, `tests/runtime/`, per-unit `PROVENANCE.json` inside them, and **one added line each** in root `CMakeLists.txt` (after the `src/platform` line) and `tests/CMakeLists.txt` (last line) |
| **Claude (T-M01-06b, then 06c)** | `src/model/`, `tests/model/`, and their CMake entries |
| Shared, frozen for both | `src/core/`, `src/platform/`, `src/cli/`, `tools/`, `cmake/`, `.github/` |
| Coordinator only | `tasks/`, `specs/approved/`, `PROVENANCE.md`, `provenance/specs.json`, `provenance/sessions.json`, `main` |

**Shared-interface rule.** If Astra needs `core` or `platform` to change, it writes a small local adapter in its own directory, marks it `[confirm]` and reports it. Only the coordinator changes shared code, after the owner agrees. Claude's agents follow the same rule in the other direction. Neither agent edits the other's files; if either finds it must, it stops and reports.

## 3. Branch and worktree isolation
- Astra works in **its own fresh clone**: `git clone --single-branch --branch impl/m01-t07a-runtime-log https://github.com/nlinemusic/jubelle-next <folder>`. Never fetch, check out, log, diff or show any other branch or ref. Push only `impl/m01-t07a-runtime-log`.
- Claude's tasks run in separate clones on their own branches (`impl/m01-t06b-model-org`, later `impl/m01-t06c-model-time`). The two streams share only the common base `3c07c33`.
- **No merging** by anyone into `main` or any integration branch before review, all acceptance checks and a successful similarity scan (OD-908, OD-915 item 2). When streams are later joined, the **joined result is scanned before integration**; the owner decides when.
- Review: the coordinator checks scope, ownership, trailers, provenance, CI and the report, and records the reviewed commit in `tasks/REVIEWED.md`, exactly as for Claude's tasks. Only recorded commits become bases.

## 4. Authorisation (what is and is not allowed)
Decision **OD-916** (owner, 15 Dec 2026; text in `DECISIONS_AND_CONSTRAINTS.md`) authorises this one task and amends OD-915 items 1 and 6 and the sequential rule of OD-909 for it only. **Unresolved owner items that touch Astra:**
1. Authorisation of any further Astra task (e.g. T-M01-07b scheduler). Not given.
2. Whether the provenance tooling and session ledger accept a non-Claude agent identity (the task file uses an `AI-Agent:` trailer). The coordinator checks before the first review; a tooling change would be proposed to the owner, not made silently.
3. Everything about the scan (SPEC-906 approval, isolation) remains as in `DECISIONS_AND_CONSTRAINTS.md`.
Note that an earlier outside contribution (by ChatGPT) was **quarantined** because it was not produced under these rules (OD-914). Astra's work is accepted only if it follows them completely.

## 5. Repository access Astra needs (least privilege)
| Repository | Access | Purpose |
|---|---|---|
| `nlinemusic/jubelle-next-specs` | **Read** only (it is public; no invitation needed to read) | specifications, decisions, this handoff |
| `nlinemusic/jubelle-next` | **Read** (public) and **Write** (push) for branch `impl/m01-t07a-runtime-log` only | its implementation branch |
| `nlinemusic/stavelle` (legacy) | **None. Do not give access.** | clean room |
Never give Astra administrator rights, repository settings, secrets or any token able to change visibility. **What the owner does:** see the reply that accompanied this handoff (adding a GitHub account as a collaborator with Write on `jubelle-next`, or a fine-grained token limited to that one repository with Contents read/write). I cannot see how Astra connects to GitHub, so that step is the owner's to choose. **Recommended safeguard (owner's change, not made):** enable branch protection on `main` of `jubelle-next` so that no agent can push to it.
