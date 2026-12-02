# Jubelle Next: provenance record (specification environment)

Records where every document in this repository came from: who or what wrote it, from which inputs, and with which reviews. The implementation repository keeps its own `PROVENANCE.md` for code, which refers back to the entries here.

## Authoring environments
| ID | Environment | Description | Contamination status |
|---|---|---|---|
| ENV-C | Coordinator session | The Claude session that ran the legacy Jubelle work (Nov–Dec 2026) and set up Jubelle Next on 1 Dec 2026 (session 01JFtWNBvxDd4FmbdMyxWJaj) | **Contaminated** (read MuseScore source). Writes process documents only. |
| ENV-A | Fresh specification agents | New AI agents with no inherited context. Each agent's full prompt is in `sessions/`. Permitted inputs only (`CLEANROOM.md`). | Clean by construction; see LR-03 for residual risk |
| ENV-S | Fresh screening agent | As ENV-A, plus allowlisted reading of the owner's project documents | Screened inputs only; reads documents that may mention implementation names, and filters them out |
| ENV-O | Owner | Nick (owner): requirements, decisions, approvals | — |

## Document register
| Document | Author env | Session / source | Inputs | Reviews | Status |
|---|---|---|---|---|---|
| `CLEANROOM.md` | ENV-C | 2026-12-01 coordinator | owner's brief, 1 Dec | — | process |
| `inputs/SCREENING.md` | ENV-C | 2026-12-01 coordinator | owner's project document list | — | process |
| `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` | ENV-O | owner upload, 1 Dec 18:12 | — | — | verbatim |
| `inputs/user/2026-12-01 Owner messages (verbatim).md` | ENV-O (transcribed by ENV-C) | conversation of 1 Dec | — | — | verbatim |
| `DEPENDENCIES.md`, `LEGAL_RISKS.md`, `DECISIONS.md`, `PROGRESS.md`, `ROADMAP.md` (initial), `specs/SPEC-000-process.md` | ENV-C | 2026-12-01 coordinator | public licence pages (cited in the files) | — | process |

| `inputs/screened/*` | ENV-C (screening deviation, LR-04) | 2026-12-01 coordinator | the 33 allowlisted project documents | — | screened input |
| `FEATURE_INVENTORY.md`, `BACKLOG_CURRENT_JUBELLE.md` | ENV-A | A1b | `inputs/` | — | Draft |
| `architecture/*`, `ROADMAP.md` | ENV-A | A2 | `inputs/`, inventory, public sources | R2 (running) | Draft |
| `specs/SPEC-001-score-data-model.md` | ENV-A | A3 | `inputs/`, inventory, architecture | R1 (13 Majors applied) | Reviewed (agent), v0.2 |

Further entries are added as each agent session completes (see below).

## Session log
| Session | Date | Role | Prompt file | Output | Notes |
|---|---|---|---|---|---|
| A1 | 2026-12-01 | screening and inventory (ENV-S) | `sessions/2026-12-01-A1-screening-and-inventory.prompt.md` | Draft 0 inventory and backlog (kept in `sessions/`, superseded) | had no project tool, so it couldn't read the owner's documents; see LR-04 |
| A1b | 2026-12-01 | feature inventory and backlog (ENV-A) | `sessions/2026-12-01-A1b-feature-inventory.prompt.md` | `FEATURE_INVENTORY.md`, `BACKLOG_CURRENT_JUBELLE.md` (commit 1b95ad1; SHA-256 ae668fd7…, 5ca07d3c…) | inputs: `inputs/` only |
| A2 | 2026-12-01 | architecture, roadmap, benchmarks (ENV-A) | `sessions/2026-12-01-A2-architecture-roadmap.prompt.md` | `architecture/ARCHITECTURE.md`, `architecture/BENCHMARKS-AND-TESTING.md`, `ROADMAP.md` (commit a703b69; b747bf19…, f2765ded…, 97ac0c91…) | paused at the usage limit and resumed; told to use WebSearch when WebFetch was refused |
| A3 | 2026-12-01 | SPEC-001 score data model (ENV-A) | `sessions/2026-12-01-A3-SPEC-001-score-model.prompt.md` | `specs/SPEC-001-score-data-model.md` Draft (commit 5a8cf78; ac1ec6cb…) | |
| R1 | 2026-12-01 | review of SPEC-001 (ENV-A) | `sessions/2026-12-01-R1-review-SPEC-001.prompt.md` | `reviews/SPEC-001-review-R1.md`; SPEC-001 v0.2 (commit 4766025; SHA-256 aa1d27b8…) | 0 Blockers, 13 Majors (applied), 24 Minors (open); no web sources used |
| R2 | 2026-12-01 | review of the architecture and roadmap (ENV-A) | `sessions/2026-12-01-R2-review-architecture.prompt.md` | running | |
| A-SPEC-010 | 2026-12-01 | native project format (ENV-A) | `sessions/2026-12-01-A-SPEC-010-native-project-format.prompt.md` | running | |
| A-SPEC-020 | 2026-12-01 | editing operations (ENV-A; output renumbered SPEC-021 per D-009) | `sessions/2026-12-01-A-SPEC-020-editing-operations.prompt.md` | running | |
| A-SPEC-021 | 2026-12-01 | undo, journal, recovery (ENV-A; output renumbered SPEC-020 per D-009) | `sessions/2026-12-01-A-SPEC-021-undo-journal-recovery.prompt.md` | running | |
| A-SPEC-002 | 2026-12-01 | engine runtime (ENV-A) | `sessions/2026-12-01-A-SPEC-002-engine-runtime.prompt.md` | running | |

## Human contributions (ENV-O)
Recorded here to support human authorship (LR-01):
- **1 Dec 2026:** the owner set the product vision, scope and clean-room strategy (brief, verbatim in `inputs/user/`), chose fresh agents for specification authoring, and authorized autonomous work.
- **Requirements authored by the owner before 1 Dec:** see `inputs/user/2026-11-14 Requirements (authoritative).md` (copied verbatim by the coordinator; two trees reformatted, as noted in the file).
