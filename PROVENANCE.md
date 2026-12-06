# Jubelle Next: provenance record (specification environment)

Records where every document in this repository came from: who or what wrote it, from which inputs, and with which reviews. The implementation repository keeps its own `PROVENANCE.md` for code, which refers back to the entries here.

## Authoring environments
| ID | Environment | Description | Contamination status |
|---|---|---|---|
| ENV-C | Coordinator session | The Claude session that ran the legacy Jubelle work (Nov–Dec 2026) and set up Jubelle Next on 1 Dec 2026 (session 01JFtWNBvxDd4FmbdMyxWJaj) | **Contaminated** (read MuseScore source). Writes process documents only. |
| ENV-C2 | Coordinator session 2 (4 Dec 2026, session 01JFtWNB6dN3ag6EVXrqtp8W) | Continues ENV-C's role from the 4 Dec handoff. Has read only the handoff document, this repository and the implementation repository. It does not clone or read the legacy repository; the one legacy task it was asked to do (starting the Stable CI builds, DN-14) is recorded separately below as a legacy task. | Not known to be contaminated, but treated like ENV-C: writes process documents only, never specification content or product code. |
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
| `architecture/*`, `ROADMAP.md` | ENV-A | A2 | `inputs/`, inventory, public sources | R2, completed by R2b | Reviewed (agent), v0.3 |
| `specs/SPEC-001-score-data-model.md` | ENV-A | A3 | `inputs/`, inventory, architecture | R1 (13 Majors applied) | Reviewed (agent), v0.2 |
| `specs/SPEC-010-native-project-format.md` | ENV-A | A-SPEC-010, A-SPEC-010b | `inputs/`, inventory, architecture, SPEC-001, SPEC-020 | R3 | Reviewed (agent), v0.3 |
| `specs/SPEC-002-engine-runtime.md` | ENV-A | A-SPEC-002r | `inputs/`, inventory, architecture, SPEC-001, SPEC-010, SPEC-020 | R6 | Reviewed (agent), v0.2 |
| `specs/SPEC-901-test-strategy.md` | ENV-A | A-SPEC-901 | `inputs/`, inventory, architecture, reviewed specs | R7 | Reviewed (agent), v0.2 |
| `specs/SPEC-900-performance-budgets.md` | ENV-A | A-SPEC-900 | `inputs/`, inventory, architecture, reviewed specs | R8 | Reviewed (agent), v0.2 |
| `specs/SPEC-020-undo-journal-recovery.md` | ENV-A | A-SPEC-021 (renumbered), A-SPEC-020b | `inputs/`, inventory, architecture, SPEC-001, SPEC-010 | R4 | Reviewed (agent), v0.3 |
| `specs/SPEC-021-editing-operations.md` | ENV-A | A-SPEC-020 (renumbered), A-SPEC-021b | `inputs/`, inventory, architecture, SPEC-001, SPEC-010, SPEC-020 | R5 | Reviewed (agent), v0.3 |

Further entries are added as each agent session completes (see below).

## Session log
| Session | Date | Role | Prompt file | Output | Notes |
|---|---|---|---|---|---|
| A1 | 2026-12-01 | screening and inventory (ENV-S) | `sessions/2026-12-01-A1-screening-and-inventory.prompt.md` | Draft 0 inventory and backlog (kept in `sessions/`, superseded) | had no project tool, so it couldn't read the owner's documents; see LR-04 |
| A1b | 2026-12-01 | feature inventory and backlog (ENV-A) | `sessions/2026-12-01-A1b-feature-inventory.prompt.md` | `FEATURE_INVENTORY.md`, `BACKLOG_CURRENT_JUBELLE.md` (commit 1b95ad1; SHA-256 ae668fd7…, 5ca07d3c…) | inputs: `inputs/` only |
| A2 | 2026-12-01 | architecture, roadmap, benchmarks (ENV-A) | `sessions/2026-12-01-A2-architecture-roadmap.prompt.md` | `architecture/ARCHITECTURE.md`, `architecture/BENCHMARKS-AND-TESTING.md`, `ROADMAP.md` (commit a703b69; b747bf19…, f2765ded…, 97ac0c91…) | paused at the usage limit and resumed; told to use WebSearch when WebFetch was refused |
| A3 | 2026-12-01 | SPEC-001 score data model (ENV-A) | `sessions/2026-12-01-A3-SPEC-001-score-model.prompt.md` | `specs/SPEC-001-score-data-model.md` Draft (commit 5a8cf78; ac1ec6cb…) | |
| R1 | 2026-12-01 | review of SPEC-001 (ENV-A) | `sessions/2026-12-01-R1-review-SPEC-001.prompt.md` | `reviews/SPEC-001-review-R1.md`; SPEC-001 v0.2 (commit 4766025; SHA-256 aa1d27b8…) | 0 Blockers, 13 Majors (applied), 24 Minors (open); no web sources used |
| R2 | 2026-12-01 | review of the architecture and roadmap (ENV-A) | `sessions/2026-12-01-R2-review-architecture.prompt.md` | partial work in commit aae4f76 | interrupted at the usage limit, 1 Dec ~23:40 CT |
| A-SPEC-010 | 2026-12-01 | native project format (ENV-A) | `sessions/2026-12-01-A-SPEC-010-native-project-format.prompt.md` | partial work in commit aae4f76 | interrupted at the usage limit, 1 Dec ~23:40 CT |
| A-SPEC-020 | 2026-12-01 | editing operations (ENV-A; output renumbered SPEC-021 per D-009) | `sessions/2026-12-01-A-SPEC-020-editing-operations.prompt.md` | partial work in commit aae4f76 | interrupted at the usage limit, 1 Dec ~23:40 CT |
| A-SPEC-021 | 2026-12-01 | undo, journal, recovery (ENV-A; output renumbered SPEC-020 per D-009) | `sessions/2026-12-01-A-SPEC-021-undo-journal-recovery.prompt.md` | partial work in commit aae4f76 | interrupted at the usage limit, 1 Dec ~23:40 CT |
| A-SPEC-002 | 2026-12-01 | engine runtime (ENV-A) | `sessions/2026-12-01-A-SPEC-002-engine-runtime.prompt.md` | nothing written | interrupted at the usage limit, 1 Dec ~23:40 CT |
| R2b | 2026-12-04 | completion of review R2 (ENV-A) | `sessions/2026-12-04-R2b-complete-architecture-review.prompt.md` | R2's work verified and completed; R2b found 0 Blocker, 1 Major, 11 Minor (totals 0/11/37). ARCH-001, BENCH-T, ROADMAP v0.3 **Reviewed (agent)** (commit 553d687; SHA-256 20cccf51…, 467ee887…, aeff17fd…; review 16919955…) | commissioned by ENV-C2; verifies R2's edits (a703b69..aae4f76) rather than starting over |
| A-SPEC-021b | 2026-12-04 | SPEC-021 completion from §7.13 (ENV-A) | `sessions/2026-12-04-A-SPEC-021b-editing-operations-completion.prompt.md` | SPEC-021 v0.2 Draft: R-064..R-230, INV-01..12, §8–§25, Appendix A; owner questions Q-21-01..24; [confirm] C-21-01..14 (commit a8b017f; SHA-256 f58b2c99…) | commissioned by ENV-C2 |
| A-SPEC-010b | 2026-12-04 | SPEC-010 completeness check (ENV-A) | `sessions/2026-12-04-A-SPEC-010b-completeness.prompt.md` | SPEC-010 v0.2 Draft, requirements renumbered (table in its change log); disagreements with SPEC-020 recorded as C-15..C-19 (commit 1b4c418; SHA-256 321a42e7…) | commissioned by ENV-C2 |
| A-SPEC-020b | 2026-12-04 | SPEC-020 completeness check (ENV-A) | `sessions/2026-12-04-A-SPEC-020b-completeness.prompt.md` | SPEC-020 v0.2 Draft: R-115..R-127 added, 0.1 numbers kept; SPEC-010's C-15, C-16, C-19 resolved on this side; new interface items in §12.1 (commit 9f34efe; SHA-256 875e8e86…) | commissioned by ENV-C2 |
| R3 | 2026-12-04 | review of SPEC-010 (ENV-A) | `sessions/2026-12-04-R3-review-SPEC-010.prompt.md` | `reviews/SPEC-010-review-R3.md`; SPEC-010 v0.3 **Reviewed (agent)**: 0 Blocker, 13 Major (all applied, including R4's SPEC-010-side items and R2's m-23), 30 Minor open (commit 2b6ba5b; SHA-256 88de77c9…, review 316e931c…). Copied to `jubelle-next/specs/approved/` (commit e6040c7) | commissioned by ENV-C2; interrupted at the usage limit ~14:00 CT, resumed 19:20 CT. Its web-page fetches timed out waiting for permission, so its Windows file-API details are from memory (C-25) |
| R4 | 2026-12-04 | review of SPEC-020 (ENV-A) | `sessions/2026-12-04-R4-review-SPEC-020.prompt.md` | `reviews/SPEC-020-review-R4.md`; SPEC-020 v0.3 **Reviewed (agent)**: 1 Blocker, 9 Major (B1 and M1–M8 applied; M9 is SPEC-010's side), 29 Minor open (commit c0b89d5; SHA-256 57f5abed…, review 2c06b532…). Copied to `jubelle-next/specs/approved/` (commit 4dcfb79) | commissioned by ENV-C2 |
| R5 | 2026-12-04 | review of SPEC-021 (ENV-A) | `sessions/2026-12-04-R5-review-SPEC-021.prompt.md` | `reviews/SPEC-021-review-R5.md`; SPEC-021 v0.3 **Reviewed (agent)**: 1 Blocker, 11 Major (all applied), 20 Minor open (commit 9dd1f99; SHA-256 e44dabdd…, review 96ae0b3c…). Copied to `jubelle-next/specs/approved/` (commit 4675f27) | commissioned by ENV-C2; interrupted at the usage limit, resumed 19:20 CT |
| R6 | 2026-12-04 | review of SPEC-002 (ENV-A) | `sessions/2026-12-04-R6-review-SPEC-002.prompt.md` | `reviews/SPEC-002-review-R6.md`; SPEC-002 v0.2 **Reviewed (agent)**: 0 Blocker, 13 Major (all applied), 24 Minor (5 applied, 19 open) (commit befc823; SHA-256 2ca9f278…, review 867cf852…). Copied to `jubelle-next/specs/approved/` (commit 873081d) | commissioned by ENV-C2 |
| A-SPEC-900 | 2026-12-04 | performance budgets (ENV-A) | `sessions/2026-12-01-A-SPEC-900-performance-budgets.prompt.md` (1 Dec prompt plus a 4 Dec launch note) | SPEC-900 v0.1 Draft: budgets PB-001..PB-149, generator JG1, conflicts X-01..X-21; owner questions Q-01..10 (commit 7aa981a; SHA-256 568d143c…). Its reference-score naming (RD-1 = ORCH-40×300) disagrees with R3 and SPEC-901; R8 asked to settle it | commissioned by ENV-C2 |
| R8 | 2026-12-04 | review of SPEC-900 (ENV-A) | `sessions/2026-12-04-R8-review-SPEC-900.prompt.md` | `reviews/SPEC-900-review-R8.md`; SPEC-900 v0.2 **Reviewed (agent)**: 1 Blocker (reference-score naming: ORCH-40×300 ≈150k events, RD-1 ≈60k, different scores), 11 Major (all applied), 18 Minor (6 applied) (commit on 5 Dec; SHA-256 25ffb548…, review b56cbf24…). Copied to `jubelle-next/specs/approved/` (commit c4719df) | commissioned by ENV-C2; interrupted at the usage limit 4 Dec, resumed 5 Dec |
| A-SPEC-901 | 2026-12-04 | test strategy (ENV-A) | `sessions/2026-12-01-A-SPEC-901-test-strategy.prompt.md` (1 Dec prompt plus a 4 Dec launch note) | SPEC-901 v0.1 Draft: R-01..R-153, INV-01..08, T-901-01..15, Appendix A collects every reviewed spec's test obligations; owner questions Q-901-01..10 (commit 82bd255; SHA-256 c823e03e…). Test-tool licences not yet checked (`[confirm]`) | commissioned by ENV-C2 |
| R7 | 2026-12-04 | review of SPEC-901 (ENV-A) | `sessions/2026-12-04-R7-review-SPEC-901.prompt.md` | `reviews/SPEC-901-review-R7.md`; SPEC-901 v0.2 **Reviewed (agent)**: 1 Blocker, 11 Major (all applied), 19 Minor (10 applied) (commit 1339af0; SHA-256 5eca7647…, review ede401f0…). Copied to `jubelle-next/specs/approved/` (commit 8e7b066) | commissioned by ENV-C2; interrupted at the usage limit 4 Dec, resumed 5 Dec |
| A-SPEC-023 | 2026-12-04 | selection, clipboard, Find and Select (ENV-A) | `sessions/2026-12-01-A-SPEC-023-selection-clipboard-find.prompt.md` (1 Dec prompt plus a 4 Dec launch note) | SPEC-023 v0.1 Draft: R-01..R-131, targets R-150..R-163, 13 invariants, query grammar (App. B), 48 paste cases (App. C); owner questions Q-23-01..14; [confirm] C-01..14 (commit 383027d; SHA-256 4718810d…) | commissioned by ENV-C2; interrupted at the usage limit 4 Dec, resumed 5 Dec |
| A-SPEC-141 | 2026-12-05 | linked passages (ENV-A) | `sessions/2026-12-01-A-SPEC-141-linked-passages.prompt.md` (1 Dec prompt plus a 5 Dec launch note) | SPEC-141 v0.1 Draft: R-01..R-102, INV-01..14; owner questions Q-141-01..10; requests to other specs C-141-01..07 (commit a3e8394; SHA-256 8b11eb28…) | commissioned by ENV-C2 |
| R10 | 2026-12-05 | review of SPEC-141 (ENV-A) | `sessions/2026-12-05-R10-review-SPEC-141.prompt.md` | `reviews/SPEC-141-review-R10.md`; SPEC-141 v0.2 **Reviewed (agent)**: 0 Blocker, 5 Major (all applied), 14 Minor (6 applied). Unlinking removes only the link record, never notes (R-07, R-40, R-42, R-106, INV-15) | commissioned by ENV-C2 |
| A-XREF-1 | 2026-12-05 | cross-spec follow-ups from reviews R2b–R10 (ENV-A) | `sessions/2026-12-05-A-XREF-1-cross-spec-followups.prompt.md` | running | commissioned by ENV-C2; edits SPEC-001, 010, 020, 021, 900, 901, ARCH, BENCH-T only; interrupted at the usage limit 5 Dec ~17:30 CT, resumed 6 Dec 11:30 CT |
| A-SPEC-012 | 2026-12-05 | MusicXML import and export (ENV-A) | `sessions/2026-12-05-A-SPEC-012-musicxml.prompt.md` | running | commissioned by ENV-C2; interrupted at the usage limit 5 Dec ~17:30 CT, resumed 6 Dec 11:30 CT |
| R9 | 2026-12-05 | review of SPEC-023 (ENV-A) | `sessions/2026-12-05-R9-review-SPEC-023.prompt.md` | `reviews/SPEC-023-review-R9.md`; SPEC-023 v0.2 **Reviewed (agent)**: 0 Blocker, 14 Major (all applied), 23 Minor open; paste cases P-49..P-62 added | commissioned by ENV-C2 |
| A-SPEC-906 | 2026-12-05 | provenance records and similarity scan (ENV-A) | `sessions/2026-12-05-A-SPEC-906-provenance-similarity-scan.prompt.md` | SPEC-906 v0.1 Draft: R-01..R-122, 10 invariants, checks PV-01..16, tests T-906-01..18; owner questions Q-906-01..12 (tool, sealed environment and cost, comparison corpus, who decides matches, merge gating); proposes ENV-I and ENV-V (commit 0f17382; SHA-256 20fd949e…) | commissioned by ENV-C2; design only; never opened foreign code or the guard script |
| R11 | 2026-12-06 | review of SPEC-906 (ENV-A) | `sessions/2026-12-06-R11-review-SPEC-906.prompt.md` | running | commissioned by ENV-C2 |
| A-SPEC-002r | 2026-12-04 | SPEC-002 engine runtime, restart (ENV-A) | `sessions/2026-12-04-A-SPEC-002-engine-runtime-restart.prompt.md` | SPEC-002 v0.1 Draft: R-01..R-175, 10 invariants, 24 tests; owner questions Q-01..06, [confirm] C-01..18 (commit 466ceef; SHA-256 aa188a66…) | commissioned by ENV-C2; interrupted at the usage limit, resumed 19:20 CT |

## Legacy tasks done by coordinator sessions (kept apart from the specification work)
| Date | Session | Task | Repository touched | Notes |
|---|---|---|---|---|
| 2026-12-04 | ENV-C2 | DN-14: started **Build: Windows** (run 47406852648) and **Build: macOS** (run 47406857485) on `jubelle/stable-fdkfree-4.7.7` at `a1436101`, with `build_mode=testing`, `publish=off`, no Sentry project | `nlinemusic/stavelle`, through the GitHub API only; **not cloned** | owner's approval in the 4 Dec message. To check the inputs, ENV-C2 read only the `workflow_dispatch` input block of the two workflow files (CI configuration; no program source). Nothing published. |
| 2026-12-04 | ENV-C2 | DN-14 results: macOS run **succeeded**; Windows run **failed in the `windows_portable` job only** (its Build step); the `windows_x64` (MSI) job succeeded. Artifacts kept on GitHub until 4 Mar 2027 | `nlinemusic/stavelle`, GitHub API only (job and step names, annotations) | build logs not read; artifact download blocked by this workspace's network policy |

## Human contributions (ENV-O)
Recorded here to support human authorship (LR-01):
- **1 Dec 2026:** the owner set the product vision, scope and clean-room strategy (brief, verbatim in `inputs/user/`), chose fresh agents for specification authoring, and authorized autonomous work.
- **4 Dec 2026:** the owner created both private GitHub repositories (DN-02), asked a new coordinator session to continue from the handoff, and approved starting the Stable CI builds in testing mode (DN-14).
- **Requirements authored by the owner before 1 Dec:** see `inputs/user/2026-11-14 Requirements (authoritative).md` (copied verbatim by the coordinator; two trees reformatted, as noted in the file).
