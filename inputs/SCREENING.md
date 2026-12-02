# Screening of owner-project material (1 Dec 2026)

The owner's claude.ai project ("Developing a custom music notation software application…") holds the requirements and history of the current Jubelle. Much of it was written by AI sessions that worked on the MuseScore-based code, so it mixes **requirements and observable behaviour** (permitted) with **implementation detail** (forbidden).

## Rules for the screening agent
1. Read only the documents on the allowlist below, through the project tool. Read nothing on the local disk outside `/home/claude/jubelle-next-specs`.
2. Extract only:
   - **requirements and decisions** stated by the owner, or recorded as the owner's decisions;
   - **user-visible behaviour** of current Jubelle (what a user can do or see; settings and their options; outputs);
   - **status** (implemented / partial / not implemented / awaiting the owner's test) and **reported bugs**, as observable symptoms;
   - **numbers that are requirements or observations** (page sizes, ranges, default sample rates, instrument lists), never numbers that describe internal code.
3. Drop:
   - file paths;
   - class, function, module or variable names;
   - code; mentions of how MuseScore or the legacy code implements anything;
   - build-system and CI detail;
   - names of MuseScore internal concepts used as design.

   "MuseScore can do X" may be kept as a **black-box observation** of a competing product.
4. Every extracted item cites its source document (title and date).
5. When unsure whether an item is implementation detail, leave it out and list it under "Withheld (uncertain)" with a one-line reason, without restating the detail.

## Allowlist (titles in the owner's project, under `claude/`)
- Jubelle - Requirements (authoritative, 14 Nov 2026) — **copy verbatim** to `inputs/user/` (owner-authored requirements)
- Jubelle - Outstanding Requirements (17 Nov 2026)
- Jubelle - Decisions Adopted (15 Nov 2026)
- Jubelle - Development Roadmap Decisions (14 Nov 2026)
- Jubelle - Development Roadmap (feature-complete first, for approval)
- Jubelle - Phase 6 Decisions (14 Nov 2026)
- Jubelle - Phase 6 Plan (expanded, for approval)
- Jubelle - Phase 5 Plan (for approval)
- Jubelle - Phase 5 Status
- Jubelle - Phases 2-4 Report
- Jubelle - Requirements to Phase Mapping
- Jubelle - Additional Requirements Assessment: Templates, Fonts, Playback, Engine (for approval)
- Jubelle - Windows Build Refinement Phase: Assessment and Plan (for approval)
- Jubelle - CP1 Build Results and Hands-on Checklist (14 Nov 2026)
- Jubelle - RB1 / RB2 / RB3 Build Results and Hands-on Checklist (15 Nov 2026)
- Jubelle - Complete Build 1 Results and Hands-on Checklist (17 Nov 2026)
- Jubelle - Build 1 Feedback Assessment (17 Nov 2026)
- Jubelle - Release Candidate 1 Results (18 Nov 2026)
- Jubelle - Release Candidate 2: Report a Bug, Workflow Profiles, Audio Export (18 Nov 2026)
- Jubelle - Menu and Properties Reorganisation (proposal, 17 Nov 2026)
- Jubelle - Big Band Harmony and Orchestration System (proposal for approval, 18 Nov 2026)
- Jubelle - Big Band Harmony and Orchestration System (implemented, 18 Nov 2026)
- Jubelle - Engraving Standards Audit (17 Nov 2026)
- Jubelle - Playback Libraries Evaluation (P2, 15 Nov 2026)
- Jubelle - Title Page Alignment (proposal)
- Jubelle - Apply Part Layout (proposal)
- Jubelle - Articulation Playback Passage Overrides (design)
- Jubelle - G2 Report (14 Nov 2026)
- Jubelle - G3 Joint Layout Design (for approval)
- Jubelle - Web Version Feasibility Assessment (17 Nov 2026)
- Jubelle - Handoff to the new Claude project (17 Nov 2026)
- Jubelle - Outstanding Work Audit against the code (17 Nov 2026) — **strict screening** (it cites code)
- Jubelle Engine - Condensing Specification (18 Nov 2026) — **behaviour only**: condensing rules as the owner approved them, no engine structures
- Jubelle - Reported Issues Backlog (1 Dec 2026)

## Excluded (never read for Jubelle Next)
- Stavelle - Codebase Audit and Phase 1 Status
- Jubelle - Engine Baselines (15 Nov 2026)
- JUBELLE_ENGINE_DEVELOPMENT_MASTER_PLAN.md
- Jubelle Engine - Full Engine Roadmap; File Handling S2; .mscz Storage Test Results; Performance Benchmarks; AAC Encoder Licensing
- Jubelle - Licensing and Commercial Distribution Audit (1 Dec 2026)
- Jubelle - Phase 1 Clean-Room Audit (1 Dec 2026)
- Jubelle - Phase 2 Progress; Phase 2 Handoff (legacy implementation status)

The excluded documents describe MuseScore internals or the legacy implementation. The coordinator uses the licensing facts from the audits only for `LEGAL_RISKS.md` and `DEPENDENCIES.md`, which record licences of third-party products, not MuseScore internals.

## Screening status (coordinator, 1 Dec 2026, late evening)
All 33 allowlisted documents have been read and screened into `inputs/screened/` (feature brief sections A–AL, the big-band harmony requirements, the condensing requirements). The excluded documents were not used as specification input. The withheld items are listed in each section's notes.
