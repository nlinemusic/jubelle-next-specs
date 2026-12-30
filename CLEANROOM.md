# Jubelle Next: clean-room rules (specification environment)

Adopted 1 Dec 2026, from the owner's instructions ("Jubelle Next: Begin the Independent Development Process", in `inputs/user/`).

This repository is the **specification environment**: it defines *what* Jubelle Next does. The separate repository `jubelle-next` is the **implementation environment**, and it receives only specifications approved here.

## 1. Permitted inputs
1. The owner's written requirements and decisions (`inputs/user/`, verbatim).
2. Screened black-box material about the current Jubelle application (`inputs/screened/`): what it does as seen by a user, its release notes, and test results stated as observable behaviour. Screening removes implementation detail. See `inputs/SCREENING.md`.
3. Public standards and specifications, used under their own licences and recorded in `LEGAL_RISKS.md` and `PROVENANCE.md`: SMuFL, MusicXML, MIDI 1.0/2.0 and Standard MIDI Files, MNX, Unicode, PDF, WAV/FLAC/Ogg/Opus, VST3 (MIT, 3.8+).
4. Publicly available engraving and music literature, cited by title. Facts and practices are restated in our own words, and no text is copied beyond short attributed quotations.
5. Black-box observation of the current Jubelle application and of other programs, by running them and examining their output files (PDF, MIDI, audio, MusicXML).
6. General computer-science knowledge: data structures, algorithms in the public literature, software architecture.

## 2. Forbidden inputs
- MuseScore source code, in any version, including anything under the `src/` tree of the legacy Stavelle/Jubelle repository.
- Code derived from MuseScore: the legacy `engine/next` branch and `jubelle_engine/`, all `legacy/*` branches, the legacy app's source, and generated tables (style IDs, symbol tables, defaults extracted from source).
- Documents that describe MuseScore's internals: the legacy engine docs (`jubelle_engine/docs/*`), the engine master plan, the codebase audits, the Phase 1 clean-room audit's file inventory, and any document naming MuseScore classes, functions or source files as a design basis.
- Legacy AI-generated implementation notes about how features were built.
- Source code of any other notation program (Dorico, Sibelius, Finale, Noteflight, LilyPond, Verovio…) for design purposes.

## 3. Who works here
- **Specification agents:** fresh AI sessions with no prior context. Their full prompts are stored in `sessions/`. They may read only this repository and the permitted public sources. They must not open the legacy repositories or the legacy project documents.
- **Screening agent:** a fresh session that reads the owner's project documents on an allowlist (`inputs/SCREENING.md`) and extracts **only user-visible behaviour, requirements and decisions**. It drops file paths, class and function names, and implementation mechanisms. Its own prompt is stored as well.
- **Coordinator:** the session that set up this environment (1 Dec 2026). It has read MuseScore source in the past and is therefore **not** a specification author. It writes only process documents (this file, registers, logs) and commissions agents. It never writes normative specification content.
- **Owner (gatekeeper):** approves specifications. Until the owner reviews, a specification can reach at most "Reviewed (agent)" status (see `specs/SPEC-000-process.md`).

## 4. Status of specifications
`Draft` → `Reviewed (agent)` → `Approved (owner)` → `Superseded`.

Implementation may start on a specification in `Reviewed (agent)` status, under the owner's 1 Dec instruction to keep working while away. That implementation is provisional until the owner approves. Each such use is recorded in `DECISIONS.md`.

## 5. Records
- `PROVENANCE.md`: every specification's origin, authoring session, inputs and reviews.
- `LEGAL_RISKS.md`: open legal questions; nothing in it is a legal conclusion.
- `DEPENDENCIES.md`: the dependency and licence register.
- `DECISIONS.md`: decisions made, and decisions awaiting the owner.
- `PROGRESS.md`, `ROADMAP.md`, `FEATURE_INVENTORY.md`.
