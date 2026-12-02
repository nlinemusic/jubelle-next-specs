# SPEC-000: Specification process

Status: **Adopted (process document, written by the coordinator)**. This is a process document, not a technical specification.

## 1. Numbering and files
- `specs/SPEC-NNN-short-name.md`. Numbers are never reused.
- Planned series:

  | Range | Area |
  |---|---|
  | 001–009 | data model and core |
  | 010–019 | files and interchange |
  | 020–029 | editing, undo and redo, autosave and recovery |
  | 030–049 | engraving and layout |
  | 050–059 | rendering and output |
  | 060–069 | playback |
  | 070–079 | audio and plug-ins |
  | 080–089 | presentation and condensing |
  | 090–119 | application (UI, workflow profiles, projects, templates, Learning Center, Report a Bug) |
  | 120–139 | commercial infrastructure (installers, updater, licensing and activation, diagnostics) |
  | 140–149 | Jubelle arranging features (Big Band Harmony, chord identification, linked passages…) |
  | 900–999 | cross-cutting: performance, testing, accessibility, localisation |

## 2. Required sections in every specification
1. **Header:** ID, title, status, version, date, authoring session (see `sessions/`), reviewers, the inventory items covered (IDs from `FEATURE_INVENTORY.md`).
2. **Scope and non-goals.**
3. **Inputs used:** the owner's requirements cited by file and section; public standards and literature cited by title. No other sources.
4. **Concepts and definitions.**
5. **Normative requirements**, numbered (`SPEC-NNN-R-xx`), using MUST / SHOULD / MAY.
6. **Invariants** (where the specification defines data).
7. **Operations and behaviours**, including errors.
8. **Performance and quality targets** (measurable).
9. **Test obligations:** how each requirement will be verified.
10. **Open questions** and `[confirm]` items for the owner.
11. **Change log.**

## 3. Status flow
`Draft` → `Reviewed (agent)` → `Approved (owner)`; `Superseded` when replaced.
- **Draft:** written by a fresh specification agent.
- **Reviewed (agent):** a different fresh agent reviewed it for completeness, consistency, feasibility and clean-room hygiene; the author's or reviser's changes are applied; the review is stored in `reviews/`.
- **Approved (owner):** the owner has read and approved it. Recorded in `DECISIONS.md` and `reviews/`.

## 4. Clean-room hygiene checks (every review)
- No MuseScore (or other notation program) internal names, structures, algorithms described from source, file paths or code.
- Black-box statements are phrased as observations ("in the current Jubelle, X happens when…").
- Every algorithm is described from public literature or designed afresh, and the reasoning is given.
- Public sources are cited; no long quotations.

## 5. Hand-over to implementation
When a specification reaches `Reviewed (agent)` or `Approved (owner)`, the coordinator copies it into `jubelle-next/specs/approved/`, records its SHA-256 in `jubelle-next/PROVENANCE.md`, and implementation may begin under the rules in `CLEANROOM.md` §4.
