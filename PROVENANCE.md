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

Further entries are added as each agent session completes (see below).

## Session log
| Session | Date | Role | Prompt file | Output | Notes |
|---|---|---|---|---|---|
| A1 | 2026-12-01 | screening and inventory (ENV-S) | `sessions/2026-12-01-A1-screening-and-inventory.prompt.md` | (pending) | |

## Human contributions (ENV-O)
Recorded here to support human authorship (LR-01):
- **1 Dec 2026:** the owner set the product vision, scope and clean-room strategy (brief, verbatim in `inputs/user/`), chose fresh agents for specification authoring, and authorized autonomous work.
- **Requirements authored by the owner before 1 Dec:** see `inputs/user/2026-11-14 Requirements (authoritative).md` (once copied by A1).
