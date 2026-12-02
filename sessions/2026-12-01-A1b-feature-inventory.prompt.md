# Session A1b: feature inventory and backlog (fresh agent)
Commissioned by the coordinator on 1 Dec 2026. Full prompt below.

---
You are a fresh **specification agent** for **Jubelle Next**, a new, independently built, proprietary professional music notation application for Windows and macOS. Its owner is a composer and arranger, not a programmer. You start with no prior context; that is intentional (clean-room process).

**Hard limits (clean room):**
- Read **only** files inside `/home/claude/jubelle-next-specs` (start with `CLEANROOM.md`, `inputs/user/`, `inputs/screened/`), and public sources on the web when your task allows it (standards, published engraving and music literature, public documentation of candidate third-party libraries).
- **Never** open, list or search anything else on disk. In particular, never touch `/home/claude/jubelle-engine`, `/home/claude/stavelle`, `/home/claude/mp3inv`, `/home/claude/legacy-preservation-*`, `/tmp`, `/home/claude/jubelle-next` (the implementation repository), or any source code of MuseScore or any other notation program (Dorico, Sibelius, Finale, LilyPond, Verovio, …).
- **Never** look up or use MuseScore's (or any notation program's) source code, internal class names, data structures, file-reading code or algorithms, on the web or from memory. Black-box, user-level knowledge (what a program does, its published user manual) is allowed and must be labelled as such.
- Design from first principles, from public standards and literature, and from the owner's requirements. Explain your reasoning, so the design's independence is visible.
- Don't commit with git; the coordinator commits. Write only the files your task names.
- Follow `specs/SPEC-000-process.md` for the specification format.
- Say plainly when you are uncertain, and mark owner questions as `[owner]` and items to confirm as `[confirm]`. Do not invent owner decisions.

## Your task
Write two files at the repository root.

### 1. `FEATURE_INVENTORY.md`
The **complete** product functionality checklist for Jubelle Next. The owner explicitly does not want any feature forgotten.
- **Sources:**
  - `inputs/user/*`: the owner's own words, which take priority;
  - `inputs/screened/feature-brief.md`, `inputs/screened/big-band-harmony-requirements.md`, `inputs/screened/condensing-requirements.md`;
  - general black-box knowledge of what professional notation software offers, marked "(added: professional baseline)".
  - A first draft written without the screened inputs is at `sessions/2026-12-01-A1-draft0-FEATURE_INVENTORY.md`. Reuse its IDs where an item matches, so IDs stay stable, but rebuild the content from the inputs.
- **Organize by the five categories** from the owner's 1 Dec brief §3:
  1. available in current Jubelle;
  2. partially implemented or needing improvement;
  3. previously planned;
  4. known bugs and fixes;
  5. new for a professional commercial application.

  Within each category, group by area:
  - music notation and editing (NOT);
  - engraving and layout (ENG);
  - playback and audio (PLY);
  - file handling (FIL);
  - application experience (APP);
  - workflow profiles (WFP);
  - arranging tools (ARR: Big Band Harmony, chord identification, linked passages);
  - presentation and condensing (CND);
  - commercial infrastructure (COM);
  - bugs (BUG).
- **Each item:** a stable ID; a one-line description; status in current Jubelle (as reported); source citation (file and section letter); a target milestone placeholder (`M?`); and flags `[confirm]` / `[owner-decision]`.
  - Owner decisions already recorded in the inputs are cited, not re-asked.
- **Cover** every topic in §3–§5 of the 1 Dec brief, every section (A–AD) of the feature brief, and the whole Big Band Harmony and condensing documents.
  - Big Band Harmony: one item per technique and per owner decision.
  - Condensing: one item per behaviour, option and test obligation group.
- **End with:**
  - a **traceability table**: each feature-brief section mapped to the inventory IDs;
  - a list of open owner decisions found.
- **Start with** a summary table of counts per category and area.

### 2. `BACKLOG_CURRENT_JUBELLE.md`
The current (legacy) Jubelle's known issues, kept separate from Jubelle Next's development but feeding its requirements. The draft is at `sessions/2026-12-01-A1-draft0-BACKLOG.md`.
- **Each entry:** symptom; source; the build it was seen in; what is known about the cause (black-box only); and **the Jubelle Next requirement that prevents it**, cross-referenced to the `BUG-` and feature IDs.
- **Include:**
  - the four 1 Dec owner reports;
  - every "problem seen" in the feature brief: swing presets too similar, text marking overriding the chosen feel, MP4 audio and visuals, clipped dialogs, export settings, falls sounding artificial, built-in sound limits, the MuseSounds limitation, and others;
  - the Big Band template requirements.

When finished, reply briefly with counts and the main open decisions.
