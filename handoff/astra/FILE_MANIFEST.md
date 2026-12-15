# File manifest

Specification repository `nlinemusic/jubelle-next-specs`; the file commits below are the last commits that changed each file, at base `9cfce4174059b56d24e226de8760d32f7310f5c9` (before this handoff). The handoff files themselves are added in the commit that adds this manifest (see the reply that accompanied it, or `git log -- handoff/astra`). Hashes are the first 16 hex characters of SHA-256; full values via `sha256sum`.

## 1. Specification repository files Astra should read
| Path | Last commit | Version | Status | SHA-256 | Why |
|---|---|---|---|---|---|
| `CLEANROOM.md` | `e326a65` | - | - | `6ff64a9c59baca0b…` | clean-room rules (binding) |
| `DECISIONS.md` | `b9755cc`, then changed by the handoff commit (adds OD-916) | - | - | `9a063115dfbc7e68…` | owner decisions; OD-901 to OD-916 (verbatim extracts in handoff) |
| `ROADMAP.md` | `e326a65` | 0.3, 4 Dec 2 | **Reviewed (agent)** (not yet approved by the owner). Review | `aeff17fd935ceed4…` | milestones M01 to M23 |
| `architecture/ARCHITECTURE.md` | `1ac200a` | 0.6 | **Reviewed (agent)** (not yet approved by the owner) | `1add2473ea99cec4…` | architecture goals |
| `specs/SPEC-002-engine-runtime.md` | `1ac200a` | 0.4 | **Reviewed (agent)** (not yet approved by the owner) | `d362ae6ecef8ee87…` | **your specification:** §5.10 logging, plus §5.1, §5.8, §5.11 as cited; R-166, §9 |
| `specs/SPEC-001-score-data-model.md` | `689522b` | 0.5 | **Approved (owner), 12 Dec 2026, OD-912** (revision of owner | `c35906fdab66e1f5…` | approved data model (context; R-155 cited by R-103) |
| `specs/SPEC-901-test-strategy.md` | `1ac200a` | 0.5 | **Reviewed (agent)** (not yet approved by the owner) | `685798290aa08ffa…` | test rules (SPEC-901 §5.1: never weaken a test) |
| `specs/SPEC-906-provenance-and-similarity-scan.md` | `fdf0afc` | 0.4 | **Reviewed (agent), awaiting owner approval** (0.4 revision  | `cddf627efe568ad1…` | provenance and scan; read §0 summary, §5.4 session ledger/commit attribution, §5.2 to §5.3 records; not required beyond that |
| `reviews/SPEC-906-v0.4-review-R26.md` | `fdf0afc` | - | - | `7a8fe304a9e1bb21…` | background (earlier scanner review) |
| `reviews/SPEC-906-v0.4-rigor-assessment-R27.md` | `9cfce41` | - | - | `b3ae43b044eb8989…` | background (scanner assessment) |

Status note: only SPEC-001 v0.5 is **Approved (owner)**. SPEC-002, ARCH-001 and ROADMAP are **Reviewed (agent)**; SPEC-906 v0.4 is **not approved**. (Version cells show `-` where a file has no standard header.)

## 2. Implementation repository `nlinemusic/jubelle-next`
| Ref | Commit | Notes |
|---|---|---|
| `main` | `57618da` | process files only; docs-only task commit on top of `636daaf`; no engine code merged |
| **`impl/m01-t07a-runtime-log` (Astra's branch)** | `5eb777fd65b82f42e19f5dbae0204195c7007593` | base `3c07c33` + coordinator commit; contains `tasks/M01/T-M01-07a-runtime-logging.md` and `specs/approved/` |
| `impl/m01-t05b-platform` | `3c07c33` | reviewed base: platform layer (read for the `jubelle_platform` API only) |
| `impl/m01-t06b-model-org` | running (Claude) | **do not read or edit** (another agent's active files) |
| `impl/m01-t05-platform`, `impl/m01-t06-model-structure` | `99a371c`, `a719aef` | **QUARANTINED. Never open.** |

Files in Astra's branch to read: `tasks/README.md`, `tasks/LAUNCH-PREAMBLE.md`, `tasks/M01/T-M01-07a-runtime-logging.md`, `CLEANROOM.md`, `PROVENANCE.md`, `specs/approved/SPEC-002-engine-runtime.md`, `src/core/` and `src/platform/` (public headers) and `CMakeLists.txt`, `CMakePresets.json`. Do not read other branches' content.

## 3. Handoff package
| Path | Purpose |
|---|---|
| `handoff/astra/ASTRA_STARTUP_PROMPT.md` | handoff document |
| `handoff/astra/ASTRA_TASK_AND_ACCESS.md` | handoff document |
| `handoff/astra/CURRENT_STATUS.md` | handoff document |
| `handoff/astra/DECISIONS_AND_CONSTRAINTS.md` | handoff document |
| `handoff/astra/PROJECT_CONTEXT.md` | handoff document |
| `handoff/astra/README.md` | handoff document |
| `handoff/astra/SCANNER_ASSESSMENT.md` | handoff document |

### References (originals, verbatim)
| Path | What | SHA-256 | Check |
|---|---|---|---|
| `handoff/astra/references/R26-SPEC-906-v0.4-review.md` | verbatim copy of `reviews/SPEC-906-v0.4-review-R26.md` | `7a8fe304a9e1bb21…` | identical to the original |
| `handoff/astra/references/R27-SPEC-906-v0.4-rigor-assessment.md` | verbatim copy of `reviews/SPEC-906-v0.4-rigor-assessment-R27.md` | `b3ae43b044eb8989…` | identical to the original |

Nothing in this package contains MuseScore source code, comparison-corpus content, legacy code or quarantined-branch content.
