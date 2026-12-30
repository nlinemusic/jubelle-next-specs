# SPEC-064: Third-party instrument integration and articulation mapping

| Field | Value |
|---|---|
| ID | SPEC-064 |
| Title | Third-party instrument integration and articulation mapping: performance intent, the playback plan, instrument profiles, expression paths, switch state, routing, outputs, drum maps, timing and latency, state restoration, rendering, crash recovery, diagnostics, shareable profiles, performance MIDI export, verification |
| Status | **Draft, owner-requested (OD-933, OD-934)**; *(0.2)* the owner's decisions of OD-936 applied (downloadable profiles, §5.26; answers to Q-64-01 to Q-64-06). Not reviewed by another agent. Not approved by the owner. |
| Version | 0.2 |
| Date | 30 Dec 2026 (0.2: 30 Dec 2026) |
| Authoring session | A-ARTMAP-001 (`sessions/2026-12-30-A-ARTMAP-001.prompt.md`), fresh specification agent, environment ENV-A; 0.2: A-ARTMAP-002 (`sessions/2026-12-30-A-ARTMAP-002.prompt.md`), fresh specification agent, ENV-A |
| Reviewers | none yet |
| File name | kept as the session prompt set it (`SPEC-064-articulation-playback-mapping.md`); the title was broadened by OD-934 so that one specification holds one profile format and one rule set. A companion specification was considered and not chosen (§1.4). |
| Inventory items covered | **Primary:** PLY-022, PLY-098, PLY-122, PLY-147 to PLY-177 (OD-933, OD-934); *(0.2)* PLY-178 (downloadable profiles, OD-936). **Shared with the owning playback and plug-in specifications:** PLY-008, PLY-012 (VST3 instruments follow the dynamic steps), PLY-015, PLY-035, PLY-038 and PLY-039 (sampled versus synthesised realisation), PLY-054, PLY-061 and PLY-074 (multi-output drum stems), PLY-092, PLY-094, PLY-095, PLY-096, PLY-099, PLY-119 (rule), PLY-137, PLY-145, PLY-146 |
| Requirement sources | *(0.2)* OD-936 (owner's decisions on SPEC-064 v0.1 and the early decisions); OD-933 (owner's message "OM-A" points 1–8 and proposal "PR-A" items 1–9 with its acceptance table), OD-934 (owner's request "OR-T", areas T-1 to T-16 in his order), the 23 Dec request "OR-V" |
| Review of the inputs | `reviews/ARTMAP-001-review.md` |
| Early decisions | `architecture/ARTMAP-EARLY-DECISIONS.md` (ED-01 to ED-17) |

## 0. Summary for the owner (plain language)

**The experience you asked for:** write the articulation on the score, and Jubelle makes the instrument perform it. You load a plug-in (for example Kontakt with Straight Ahead Jazz Horns), tell Jubelle once which **instrument profile** matches the patch you loaded, and write normally. A scoop on the first trumpet note, a fall on the last, an ordinary note after it: Jubelle sends the library whatever it needs to play the scoop and the fall samples, then puts the patch back to its normal sound for the next note. A crescendo through the phrase still works. If you change to another library, the score stays exactly the same; only the profile changes.

**How it works, in four layers:**
1. **Reading the score as musical intent** (M09). For every note that starts sounding, Jubelle works out what you meant: "trumpet, accented, with a long smooth fall, under a slur, getting louder". This uses stable technique names, never the text printed on the page, and it knows nothing about any library.
2. **The playback plan** (M09). Each library's profile turns the intent into the actual messages: a key switch a few milliseconds before the note, the note itself at its right velocity, the expression controller following your dynamics, and the reset afterwards. These messages exist **only** in the plan. Nothing is ever added to your score: no hidden staves, grace notes or rests.
3. **Instrument profiles** (M09 format, M11 with real plug-ins). A profile is a small data file for one patch of one library version. It says which key or controller selects each technique, how early the switch must come, whether it latches or must be held, how loudness is sent, how the patch is transposed, how its outputs and drums are laid out, and which of these facts have been checked. Adding a new library means adding a profile; the program itself never changes. You can make, copy, adjust and share profiles.
4. **Hosting** (M11). The plug-ins run in a separate process so a crash can't harm your score; Jubelle restarts the plug-in, restores its settings and puts every patch back into the right technique before carrying on.

**Honesty rules:** Jubelle never guesses a library's key switches. A profile rule is "unverified" until it has been checked against the library's documentation or by your own listening. Your own libraries are the first test targets (Appendix A); every cell of that table starts "unverified", and nothing is called compatible until you have heard it work.

**What happens if something is missing:** if a patch isn't loaded or a switch is unknown, the score stays editable, no guessed notes are sent (so a key switch can never sound as a low bass note), and Jubelle tells you what is wrong and offers to remap.

**Profiles you can download** *(0.2, OD-936)*: Jubelle never ships anyone's plug-ins or sounds; you buy and install those yourself. Instrument profiles (presets) can be downloaded separately. When you load one into a score, Jubelle sets the score up to use the plug-in it describes: the plug-in, its patches and channels, which instrument plays which patch, mixer channels and drum mapping, all in one step you can undo, and only after showing you what it will do. A downloaded profile is only data: no sounds, no plug-in settings, no scripts or programs. Updating a profile never overwrites your own edits without asking, and removing one never changes a score that uses it, because each score keeps its own copy. Where downloads come from, and whether they may carry the libraries' names, is left for your licensing review.

**Where you'll see it:** selecting a note shows what it will play as and why ("Fall: sampled, Trumpet 1 patch, switch note 28, sent 30 ms early; accent kept as velocity"). You can audition the note; the instrument returns to its previous state afterwards.

---

## 1. Scope and non-goals

### 1.1 Scope
- A universal, data-driven integration architecture for third-party instruments, with library-specific **instrument profiles** and no library hard-coded (§5.1).
- The **technique vocabulary** and **performance intent** at each sounding attack (§5.2).
- The **playback plan**: the only place where control events exist, its event model, deterministic order and timing (§5.3).
- The **instrument profile** format (§5.4), combination resolution and realisation (§5.5), expression paths and response curves (§5.6), playback transposition (§5.7), timing, attack and latency compensation (§5.8), note lengths and transitions (§5.9), switch state and reset (§5.10).
- Routes, slots, multi-timbral instruments and shared-route conflicts (§5.11); multiple outputs, mixer routing, automation and effects as they concern plug-in instruments (§5.12); drum maps (§5.13).
- Profile matching, automatic configuration and missing patches (§5.14); the mapping editor's engine side: audition, manual entry, MIDI Learn, timing controls, presets, per-project overrides (§5.15); explaining a note's playback (§5.16).
- *(0.2, OD-936)* Downloadable instrument profiles and profile packages: install, provenance, versioning and updates, conflicts with user edits, removal, and loading one to configure a score (§5.26).
- State restoration and the project data needed (§5.17); real-time and offline rendering (§5.18); CPU and memory (§5.19); sandboxing and crash recovery (§5.20); diagnostics (§5.21); user-created and shareable profiles (§5.22); performance MIDI export (§5.23); verification and the compatibility matrix (§5.24); clean-room and commercial rules (§5.25).

### 1.2 Non-goals (and where they go)
| Topic | Where |
|---|---|
| The built-in table of which printed mark means which technique, and the musical lengths, loudness and curves of built-in articulations | SPEC-062 (this spec states only what that table must provide, R-06 to R-15) |
| The dynamic level table, hairpin shapes and continuous expression as music | SPEC-063 (this spec maps them to plug-in paths) |
| Repeat unrolling, the tempo map, swing | SPEC-060, SPEC-061 |
| Audio graph, mixer engine, built-in sampler, built-in effects, device I/O, audio export and stems | SPEC-070, SPEC-071, SPEC-072, SPEC-073, SPEC-076 |
| The VST3 hosting mechanics (scanning, loading, editors, buses, parameters, state calls) and the plug-in host process | SPEC-074, SPEC-075 |
| Interface layout of the mapping editor, mixer and Properties rows | SPEC-098 (M14), SPEC-094 (M13) |
| Saving: part names, encodings, versioning | SPEC-010 (this spec states what must be saved, §5.17) |
| MIDI file writing | SPEC-013 (this spec states the new export mode's content, §5.23) |
| *(0.2)* Where downloadable profiles are hosted, who publishes them, catalogue, naming and signing | SPEC-125 (M22), after the owner's licensing review `[owner]` (R-123, R-126) |
| Any fact about a particular commercial library or host | never in a specification: only in profiles, and only once verified (R-04) |
| CLAP, Audio Units, LV2 | later (PLY-115 to PLY-117); the profile format is format-neutral (R-24) |

### 1.3 Milestone and owner of every requirement
Every requirement below ends with an allocation tag **[Mxx → SPEC-nnn]**: the milestone that builds it and the specification that refines it. "SPEC-064" means this specification is itself the refinement (the profile format and the mapping engine, which are new and have no other home). §10 lists the same allocation by area and notes what the 23 Dec request (OR-V) already asked for.

### 1.4 Why one specification and not two
A companion specification ("instrument integration") beside an "articulation mapping" specification was considered. Every one of the sixteen areas of OR-T touches the profile (switches, curves, transposition, timing, outputs, drum maps, verification), and two documents would have needed to share and keep in step one format and one state model. One specification with a per-requirement allocation reads better and prevents drift.

---

## 2. Inputs used
- **Owner, OD-933:** `inputs/user/2026-12-30 Owner request - Articulation keyswitch mapping.md`: message points OM-A 1–8 and the closing sentence ("write the articulation on the score, and Jubelle automatically makes the instrument perform it correctly"); proposal items PR-A 1–9, its acceptance table and its "Validation and ownership" section.
- **Owner, OD-934:** `inputs/user/2026-12-30 Owner request - Third-party instrument integration.md`: the sixteen areas, here T-1 (automatic and customisable profiles), T-2 (key switches and articulation mapping), T-3 (independent velocity, dynamics, expression), T-4 (CC routing, response curves), T-5 (per-instrument playback transposition), T-6 (sample attack and plug-in latency compensation), T-7 (note lengths and transitions), T-8 (multi-timbral, multiple outputs), T-9 (drum mapping), T-10 (mixer routing, automation, effects), T-11 (preset and project state restoration), T-12 (real-time and offline rendering), T-13 (CPU and memory), T-14 (sandboxing, crash recovery), T-15 (diagnostics, troubleshooting), T-16 (user-created, reusable, shareable profiles); and its rules: no hard-coding, the owner's libraries as priority targets, no claim before verification.
- *(0.2)* **Owner, OD-936:** item 1 (SPEC-001 additions approved in principle, now SPEC-001 v0.6, with SPEC-010 v0.7), item 2 (no third-party plug-ins shipped; downloadable profiles that configure the score; R-118 stands; source, hosting and naming `[owner]`), item 3 (Q-64-03 to Q-64-06, recommended options chosen by the coordinator after the owner wrote "you choose"), item 4 (Q-64-08 left open), item 5 (Q-64-01).
- **Owner, 23 Dec (OR-V):** run demanding plug-ins as fast as possible; configure plug-ins automatically ("if you use a drum plugin, it will automatically be configured").
- **Owner, 14 Nov:** `Requirements (authoritative)`, "Advanced articulation playback" (instrument-specific articulation settings; falls and glissandos adjustable; playback changes never alter notation).
- **Project documents:** `CLEANROOM.md`; `DECISIONS.md` (OD-933, OD-934, DN-25, DN-33); `FEATURE_INVENTORY.md`; `ROADMAP.md`; `architecture/ARCHITECTURE.md` (ARCH-R-29, ARCH-R-30, §5.8 P3 and P5, §5.9, §8.1, §11, §12.7, §13.2); SPEC-001 v0.5 (R-016, R-025, R-054, R-057, R-063 to R-067, R-085, R-134 to R-139, R-152, R-167, R-215); SPEC-002 v0.4 (R-51 to R-62, R-115 to R-123, R-183); SPEC-010 v0.6 (R-11, R-52, R-119, D2); SPEC-013 v0.5 (R-115 to R-119, R-127); SPEC-021 v0.8 (R-197); SPEC-900 v0.6 (PB-070 to PB-085, JT-LOAD); SPEC-901 v0.5 (R-20, R-59, R-60).
- **Public standards (CLEANROOM §1 item 3):** MIDI 1.0 (note numbers 0–127, velocities, controllers, channels, program and bank change); the VST3 public model as an MIT-licensed standard (component and controller, event buses, audio buses, parameters identified by number, note expression, reported latency, an offline processing mode, saved states). Only concepts that are part of the public plug-in interface are named; no SDK text was read for this session, and SPEC-074 verifies each such concept against the SDK's own documentation `[confirm]`.
- **General computer science:** event scheduling with total orders, persistent state machines, content-addressed storage, piecewise-linear functions.
- **Not used:** any vendor manual, product page, SDK text, third-party program, legacy document or source code. No fact about a commercial library is stated in this specification.

---

## 3. Design principles (the reasoning)
- **AP1. The score holds intent; the plan holds performance.** Printed marks and playback choices are stored in the score (SPEC-001). Everything a particular library needs (switches, controllers, channels, timing) is *derived* into the playback plan and never stored in the score (PR-A 2). Changing library therefore cannot change the score.
- **AP2. Techniques, not symbols.** A stable technique vocabulary sits between notation and libraries. Notation maps to techniques (SPEC-062); profiles map techniques to messages. Neither side knows the other's details, so a new symbol or a new library each needs only one new mapping.
- **AP3. Profiles are data.** A library is described by a profile: a versioned, validated data document with no executable content. The engine interprets every profile with the same code. This is what makes "no engine change for a new library" (OM-A 6; OR-T) true by construction rather than by discipline.
- **AP4. Unknown is unknown.** No patch fact is assumed. A profile records, per rule, whether it is verified and how (PR-A "Validation and ownership"; OD-933). Jubelle suggests, asks and never assumes (PR-A, "The musician's workflow").
- **AP5. State is a function of the plan.** The technique a patch is in at any instant is computed from the plan, never remembered from the past of a playback run. Seek, loop, repeat, restart, reload, crash recovery and offline export therefore all start from the same, correct state (PR-A 6).
- **AP6. The beat is sacred.** Switches, lead times and compensation move control events and, where a profile declares a slow sample attack, the *start* of a note's sound so that its *perceived* onset lands on the beat. The musical timeline itself never moves to make room for a switch (PR-A 6).
- **AP7. Deterministic and testable without plug-ins.** Intent and plan are D1 outputs (SPEC-002-R-115). Everything up to the plug-in boundary is tested against synthetic traces and a mock instrument before any real library is involved (PR-A "Validation").

---

## 4. Concepts and definitions

| Term | Meaning |
|---|---|
| **Technique** | A named way of producing a sound (`brass.fall.long.smooth`, `brass.scoop`, `general.legato`, `brass.mute.harmon`, `general.ordinario`). Identified by a stable **technique ID** (R-06). |
| **Technique class** | `attack` (applies to one attack: scoop, fall, staccato sample), `span` (applies until cancelled or until a span ends: mute, legato, pizz.), `modifier` (combines with others: accent, marcato loudness), `release` (acts at the end of a note: some falls, release samples). |
| **Exclusivity group** | A set of techniques of which a patch can be in only one state at a time (as with a cancel group, SPEC-001-R-215). Defined per profile for switches; per vocabulary for musical meaning. |
| **Performance intent** | For one sounding attack: the resolved set of techniques, modifiers, legato connections, dynamic level and expression curves, with the source of each (R-09). Plug-in independent. |
| **Realisation** | How one technique of one attack is produced: `sampled` (by a profile rule), `synthesised` (by SPEC-062 curves or lengths), `approximated` (a declared substitute), or `unavailable` (plain note, with a reason) (R-31). |
| **Playback plan** | Per route, the totally ordered list of musical and control events that playback and export send (R-17). |
| **Instrument profile** | A versioned data document describing one patch of one library version for one plug-in (R-25). |
| **Rule** | One entry of a profile mapping a technique or a technique combination to actions (R-27). |
| **Action** | A message or message pattern a rule causes: switch note, controller value, program or bank change, channel change, velocity range, plug-in parameter value, note expression (R-29). |
| **Trigger mode** | How a switch behaves: `latched`, `momentary`, `one-shot`, `end-of-note` (R-30). |
| **Plug-in instance** | One loaded plug-in (one host-process object) in the project, with its saved states (ED-04). |
| **Route** | (plug-in instance, event input bus, MIDI channel): where messages go (R-62). |
| **Slot** | A patch loaded inside a plug-in instance, reached through one or more routes, declared by the user (the host may not reveal what is loaded) and bound to one profile (R-63). |
| **Assignment** | The link from a score instrument to its slot(s), profile and overrides (R-64). |
| **Switch state** | Per ~~slot~~ *(0.3)* state domain and exclusivity group: which technique the patch is currently in (R-55). |
| **State domain** | *(0.3)* The routes that share one kind of state (switch, controller, program, parameter), defined by persisted data (R-67). |
| **Chase** | Computing the switch, controller and parameter state at an arbitrary plan position and sending it before sound starts (R-58). |
| **Mock instrument** | A test double, written by us, that receives plan events and records them, and emulates declared switch behaviours (latched, momentary, one-shot, end-of-note, velocity layers, shared state across channels) so that tests can assert what a library would have played (R-121). |
| **Verification status** | Per rule and per profile: `unverified`, `verified-documentation`, `verified-owner-test`, `unsupported`, `awaiting-hardware` (R-04). |

---

## 5. Normative requirements
Conventions: MUST / SHOULD / MAY as in RFC 2119. `[confirm]` = to be confirmed with another specification or by measurement; `[owner]` = the owner's decision. Each requirement ends with its allocation tag (§1.3).

### 5.1 Universality, no hard-coding, honesty
**SPEC-064-R-01** Third-party instrument integration MUST be a universal architecture: engine code MUST NOT contain the name, identifier, note number, controller number, timing or behaviour of any commercial library, patch or host. Everything library-specific MUST come from instrument profiles (§5.4). *Reasoning: OR-T "Avoid hardcoding support for individual commercial libraries"; AP3.* [M09 → SPEC-064; build check T-31]

**SPEC-064-R-02** Supporting a further library MUST need only a new profile (made by the user, imported, or ~~shipped later~~ *(0.2, OD-936)* downloaded, §5.26), never an engine change, rebuild or update (OM-A 6). [M09 → SPEC-064]

**SPEC-064-R-03** The owner's libraries (Kontakt 8, Straight Ahead Jazz Horns, Session Horns Pro, Steven Slate Drums, Shreddage 3 Stratus, SINE Player) MUST be the **priority compatibility and acceptance-test targets** (OR-T), tracked in the compatibility matrix of Appendix A. Jubelle, its documentation and its release notes MUST NOT describe any library or plug-in as compatible, supported or working until the matrix row records it verified with the actual instrument (OR-T; PLY-119). [M11 → SPEC-074; Rule]

**SPEC-064-R-04** Every rule and every profile MUST carry a **verification status** (`unverified`, `verified-documentation`, `verified-owner-test`, `unsupported`, `awaiting-hardware`) with the date and, for owner tests, the library and plug-in versions tested. A rule the user enters himself is `unverified` and works as entered (it is his choice); the status governs claims (R-03), suggestions (R-78) and sharing (R-108, R-111), not whether a user's own rule plays. No patch fact (name, version, note number, trigger mode, controller) MAY be assumed by Jubelle; until verified it is unknown (OD-933). [M09 → SPEC-064]

**SPEC-064-R-05** Integration MUST NOT add hidden staves, grace notes, rests, notes or any printable or layout data to the score, and MUST NOT change layout, part extraction, undo history or written pitches (PR-A 2). Assigning, changing or removing a profile, slot or library MUST leave the music (all objects other than the playback setup) canonically equal (SPEC-001-R-208). [M09 → SPEC-064, SPEC-062]

### 5.2 Technique vocabulary and performance intent
**SPEC-064-R-06** **Vocabulary.** Playback MUST use a technique vocabulary of stable, namespaced technique IDs, separate from printed symbol kinds and from displayed text. An ID once published MUST NOT be reused or change meaning; a renamed technique keeps its old ID as an alias. Users MAY define further technique IDs in the score library (SPEC-001-R-215). The built-in catalogue (SPEC-001 Q-24) MUST cover at least every articulation, jazz articulation, ornament and playing technique of SPEC-001-R-066 to R-068 and R-215, legato (slur), and the ordinary state (`general.ordinario`). [M09 → SPEC-062]

**SPEC-064-R-07** Each technique MUST declare its **class** (attack, span, modifier, release; §4), its musical exclusivity group, and whether it normally shortens, lengthens or changes the loudness or pitch shape of a note (used by R-32). [M09 → SPEC-062]

**SPEC-064-R-08** **Notation to technique.** SPEC-062 MUST define the built-in table from notation (articulation kind, jazz articulation kind and style, ornament, playing-technique ID, slur, tremolo, the instrument's own default technique) to technique IDs, and the score MAY extend or override it per score and per instrument. The table MUST NOT read displayed text (SPEC-001-R-215). One printed mark MAY map to several techniques (a long rough fall: a fall technique plus a style). [M09 → SPEC-062]

**SPEC-064-R-09** **Intent at each sounding attack.** For every sounding attack of every instrument, `perform` MUST resolve a performance intent from: the active instrument (instrument changes, SPEC-001-R-016), staff and voice, slurs and legato connections into and out of the note, span techniques in force (playing-technique state, technique lines), the event's and note's markings, playback passages and per-element overrides (SPEC-001-R-134), dynamics and hairpins, and the repeat pass. The intent MUST list each technique with its **source** (element ID, passage ID, instrument default, score default or built-in). [M09 → SPEC-062, SPEC-063]

**SPEC-064-R-10** A marking hosted by an event (a fall, SPEC-001-R-067) MUST be part of that event's attack intent even when its drawn symbol extends past the note, so that a sampled fall can be selected **before** the attack (PR-A 1). [M09 → SPEC-062]

**SPEC-064-R-11** A **tie continuation** MUST NOT create an attack, an intent or any switch, and MUST NOT retrigger the note; the whole tie chain sounds with the first note's intent. A release technique (R-12) of a tie chain belongs to its last note. Markings on continuation notes other than release techniques are ignored for playback and listed by the explanation (R-89) `[confirm]` SPEC-062. [M09 → SPEC-062]

**SPEC-064-R-12** **End-of-note triggers.** Where a profile declares a technique as an end-of-note trigger, the intent MUST carry it as a release technique of the note, timed relative to the note's sounding end (PR-A 1). [M09 → SPEC-064]

**SPEC-064-R-13** **Chords and repeated pitches.** Event-level markings give one intent per event; note-level markings give per-note additions. When one switch serves every note of a chord, exactly one switch MUST be sent for the chord (PR-A, case "Ties, chords and repeated pitches"). [M09 → SPEC-064]

**SPEC-064-R-14** Intent MUST be derived, never stored, and MUST be a pure function of the snapshot, the playback settings (including the embedded profiles, R-60) and the seed (ARCH-R-29). Intent MUST be independent of any plug-in, so that the built-in sampler (SPEC-071) and every profile use the same intents. [M09 → SPEC-062, SPEC-063]

**SPEC-064-R-15** **Per-note playback overrides.** The user MUST be able, for one note or event, to substitute, add or suppress a technique for playback without changing the printed mark (PR-A 4). Such overrides MUST follow SPEC-001-R-134's precedence (element → passage → instrument → score → default) and show their source (SPEC-001-R-137). ~~The data home is SPEC-001's playback override block extended with technique parameters (ED-02, owner approval needed); until it exists, the same effect for one patch is available through profile rules (R-27).~~ *(0.2, OD-936 item 1)* The data home is SPEC-001-R-233 (SPEC-001 v0.6): technique parameters `playAs`, `addTechnique`, `suppressTechnique` and `allowSyntheticWithSample` in override blocks of attachments and playback passages, and an optional technique override block on events and notes. The per-patch effect remains available through profile rules (R-27). [M09 → SPEC-062; model: SPEC-001-R-233]

### 5.3 The playback plan
**SPEC-064-R-16** Control events (switch notes, controllers, program and bank changes, channel changes, pitch bend, pressure, note expression, plug-in parameter changes) MUST exist **only** in the playback plan, produced by `perform`'s device-mapping stage (ARCH §5.8 P5) from intents and profiles. They MUST NOT be stored in the score, the undo history or notation exports (MusicXML, PDF; PR-A 2). [M09 → SPEC-060, SPEC-064]

**SPEC-064-R-17** **Deterministic order.** Plan events MUST be totally ordered by the key (time; route order; **phase**; channel; data order within the phase; source element ID), where the phases at one instant are, in order:

| Phase | Events |
|---|---|
| 0 | note-offs of musical notes that end at this instant (except a legato overlap that the profile asks for, R-52) |
| 1 | releases of held (momentary) switches and returns of temporary techniques (R-56) |
| 2 | program and bank changes, channel changes; latched and one-shot switch note-ons and their note-offs when they are zero-length |
| 3 | controller, pressure, pitch-bend and parameter values that must be in place at the attack |
| 4 | musical note-ons (ascending note number) |
| 5 | note expression and curves that start with the attack |
| 6 | end-of-note triggers due at this instant |

Data order within a phase MUST be defined by data (exclusivity-group order in the profile, then note or controller number), never by completion order (SPEC-002-R-116). SPEC-901's G5 sort key and SPEC-013-R-127's equal-tick order SHOULD adopt these phases at their next revision `[confirm]` (ED-03). [M09 → SPEC-060, SPEC-064]

**SPEC-064-R-18** **Timing.** Plan times MUST be in seconds from `perform`'s tempo map, with each event also given an exact score position for its source. Lead times, holds and compensation (§5.8) MUST be applied as offsets in seconds from the musical event's time; they MUST NOT change the time of any musical event of the score's timeline, of any other note, or of the beat (PR-A 6). Converting plan times to sample offsets at the render rate MUST be a deterministic function of the time and the rate (rounding half up) `[confirm]` SPEC-070. [M09 → SPEC-060, SPEC-064]

**SPEC-064-R-19** The plan MUST be a D1 output (SPEC-002-R-115): identical across runs, thread counts and platforms. Real-time playback and offline export of the same scope MUST use the **same plan** (PR-A case "Save, reopen, change library, export": "live and offline event order agree"). [M09 → SPEC-060]

**SPEC-064-R-20** **Incremental planning.** After an edit, only the affected time range MUST be re-planned (ARCH-R-30), extended on each route to the next event that fully determines the switch state (R-55), so that a changed technique early in a phrase still yields the right state later. [M09 → SPEC-060]

**SPEC-064-R-21** The plan MUST reach the audio thread only as prepared blocks (SPEC-002-R-54); the audio thread MUST NOT resolve intents, read profiles or compute state. [M10 → SPEC-070]

**SPEC-064-R-22** **Dump.** The G5 performance-event dump (SPEC-901-R-59) MUST include every control event with its phase, route, slot, technique ID, profile rule ID and, for fallbacks, the reason code (R-90), so that traces can be compared without any plug-in `[confirm]` SPEC-901. [M09 → SPEC-901]

### 5.4 Instrument profiles
**SPEC-064-R-23** An **instrument profile** MUST be a data document in a Jubelle-defined, versioned schema (schema version `major.minor`; unknown optional members preserved as SPEC-010-R-38 does for documents). It describes **one patch of one library version** for one plug-in (PR-A 3, "Treat each patch and version separately"). [M09 → SPEC-064]

**SPEC-064-R-24** **Identity and target.** A profile MUST hold: a profile ID (128-bit random UUID, kept across revisions), a revision number, ~~a content digest (SHA-256 of its canonical form)~~ *(0.3)* a content digest **computed, not stored in the document** (R-24a), a display name, an author field, and a **target**: plug-in format (`vst3`; others later), the plug-in's class identifier and the name, vendor and version **as the plug-in reports them** (SPEC-074), an accepted plug-in version range, and the **patch label**, **patch version label** and **library version label** as the user or a verified source states them. Profiles MUST NOT assume that two patches or two versions share keys or techniques. [M09 → SPEC-064; reporting: M11 → SPEC-074]

**SPEC-064-R-24a** *(0.3; review SPEC-REVIEW-GPT-001 finding 3)* **Canonical form and digest.** A profile's **canonical form** MUST be the byte string produced by this procedure, and its **digest** MUST be SHA-256 over exactly those bytes, written `sha256:` followed by 64 lower-case hexadecimal digits. No bytes are excluded: a profile document MUST NOT contain a member named `digest` at its top level (refused, `profile-has-digest-member`); the digest travels beside the document (in the project's embedded-profile object, SPEC-001-R-228; in the user library; in a package manifest).
1. Input MUST be UTF-8; one leading byte-order mark is removed; invalid UTF-8 is refused.
2. The text is parsed as JSON (RFC 8259); duplicate member names in one object are refused.
3. It is written back with no insignificant whitespace, members of every object sorted by member name in Unicode code-point order, arrays in their order, strings escaped exactly as SPEC-010-R-18 item 3, and a single trailing line feed.
4. Every number is converted from its token **in exact decimal arithmetic** (never through binary floating point): an integral value with magnitude ≤ 2⁵³ − 1 is written as an integer without sign for zero and without leading zeros; a non-integral value with magnitude < 2⁵³ and at most six digits after the decimal point (after removing trailing zeros) is written in fixed-point form (`0.5`, `-12.25`), with no exponent and no trailing zeros; any other number is refused (`profile-number-out-of-range`).
5. **Unknown optional members** (from a newer minor schema version, R-23) are canonicalised by the same syntactic rules, which need no knowledge of their meaning, and are then kept byte for byte: they are part of the digest, and a Jubelle that does not understand them MUST NOT drop, reorder or re-encode them.
Jubelle canonicalises a profile once, when it is created, imported or downloaded; stored, embedded and exported profiles are always canonical, and canonicalising a canonical document changes nothing. The procedure is identical on every platform; its fixtures are Appendix B (F-PD-1 to F-PD-6), to be passed by the M03 format writer and the M09 profile reader before either is called done. [M03 → SPEC-010-R-136; M09 → SPEC-064]

**SPEC-064-R-25** **Sections.** A profile MUST be able to hold: technique rules (R-27); combination rules (R-34); expression paths and curves (§5.6); playback transposition (R-44); timing (§5.8); note-length and transition behaviour (§5.9); the reset and default state (R-57); the route template of the patch (R-63): how many channels it listens on, and whether channels are **isolated** (R-67); an output map (R-70); a drum map (R-74); capabilities (pitch-bend range, note expression, release triggers; §5.6); and verification records (R-04). Every section is optional; a missing section means "unknown", never "the same as some other patch". [M09 → SPEC-064]

**SPEC-064-R-26** A profile MUST NOT contain sample content, audio, plug-in state blobs, licence data or executable content (scripts, expressions evaluated as code). It MUST be validated against its schema on load with limits on size (1 MiB `[confirm]`), rule count (4,096) and nesting; an invalid profile is refused with a plain message naming the member at fault (OM-A "Store no sample content"; L-1 of the review). [M09 → SPEC-064]

**SPEC-064-R-27** **Technique rules.** Each rule MUST record (PR-A 3): the technique ID or combination it serves; the target slot route (channel within the slot, R-63); the **action** list (R-29); for switch actions, the **switch note number** (0–127), **switch velocity** (1–127), **trigger mode** (R-30), **lead time** (ms), **hold or release timing**, and **return action** (R-56); the realisation flags of R-32; and its verification status. Any technique MAY be mapped, including a mapping that only one patch uses (the acceptance case: marcato → Growl and staccatissimo → Brass Shake for one patch only); such mappings are per profile and MUST NOT become defaults of the vocabulary or of other profiles. [M09 → SPEC-064]

**SPEC-064-R-28** **Note numbers.** Switch and drum note numbers MUST be stored as numbers 0–127. Octave labels (which octave "C" a number is called) are a display preference only (C3 or C4 for 60, `[confirm]` SPEC-098). Switch numbers MUST NOT be transposed by written or concert pitch, octave lines, instrument transposition, octave corrections or playback transposition (PR-A 3). [M09 → SPEC-064]

**SPEC-064-R-29** **Actions.** An action MUST be one of: switch note (with trigger mode); controller value (number 0–127, value, optional ramp time); program change and bank select; channel selection (send this attack on another channel of the slot); velocity range (the attack's velocity is constrained to a range, R-41); plug-in parameter value (by the parameter identifier the plug-in reports, SPEC-074); note expression value (where the plug-in supports it, SPEC-074); pressure. Actions MUST be combinable in one rule and are sent in R-17's phases. [M09 → SPEC-064; delivery M11 → SPEC-074]

**SPEC-064-R-30** **Trigger modes.** The engine MUST support:
1. **latched**: the switch sets the slot's state for its exclusivity group until another switch of the group;
2. **momentary**: the switch must be held for the duration of the note(s) it serves; Jubelle sends its note-on before the attack (lead time) and its note-off after the last served note ends (release timing);
3. **one-shot**: the switch affects the next attack only; the profile declares whether the patch **reverts by itself** (Jubelle then models the revert) or needs a return action; one-shot switches MUST be **re-armed** before every attack that needs them (PR-A case "correct one-shot rearming");
4. **end-of-note**: the action is timed relative to the note's sounding end (R-12).
[M09 → SPEC-064]

### 5.5 Combinations and realisation
**SPEC-064-R-31** Each technique of each attack MUST have exactly **one realisation**: `sampled` (a profile rule serves it), `synthesised` (SPEC-062's curves, lengths or loudness), `approximated` (a profile-declared substitute technique), or `unavailable` (the plain note, with a reason). The realisation and its reason MUST be in the plan dump and the explanation (R-89). [M09 → SPEC-064, SPEC-062]

**SPEC-064-R-32** **No double effects.** When a technique is realised `sampled` and its rule declares that the sample already contains the pitch shape (fall, doit, scoop, bend), the accent, or the shortness, SPEC-062's synthetic pitch curve, synthetic accent or synthetic shortening for that technique MUST NOT also be applied, unless the user's override asks for it (PR-A 5: "Avoid applying a second synthetic accent or shortening an already short sample unless requested"). *Reasoning: ARCH §5.8 P3 synthesises jazz articulations as curves; review finding C-3.* [M09 → SPEC-062, SPEC-064]

**SPEC-064-R-33** When no rule serves a technique, the technique MUST be realised `synthesised` where SPEC-062 defines a synthesis and the route supports it (pitch bend within the declared range, PLY-092), otherwise `unavailable`; never by guessing a switch. [M09 → SPEC-062, SPEC-064]

**SPEC-064-R-34** **Resolution order** (PR-A 4). For each exclusivity group of a slot, the technique sent for an attack MUST be chosen in this order: (1) a **combination rule** matching the attack's full set of techniques; (2) an **attack-specific** technique; (3) the active **span** technique; (4) the **patch default** (R-57). Compatible modifiers (accent, loudness, length) MUST then be applied separately through their own paths when the profile supports them. *Example (PR-A 4): an accented fall selects the fall sample and keeps the accent as velocity or controller where supported.* [M09 → SPEC-064]

**SPEC-064-R-35** **Never two exclusive switches.** Jubelle MUST NOT send, for one attack, two switches of one exclusivity group. When resolution leaves a conflict (two attack techniques of one group and no combination rule), Jubelle MUST choose deterministically (R-34's order, then the technique listed first in the profile's group), realise the other as `synthesised` or `unavailable`, and list the conflict as **unresolved** in the diagnostics and the explanation (PR-A 4 "Show unresolved conflicts"). For built-in sounds, the musical rule for two articulations on one note remains DN-25's (SPEC-062). [M09 → SPEC-064]

### 5.6 Velocity, dynamics, expression, controllers and curves
**SPEC-064-R-36** **Switch velocity** MUST be independent of the musical note's velocity (PR-A 5). [M09 → SPEC-064]

**SPEC-064-R-37** **Expression paths.** A profile MUST be able to declare which paths carry the musical dynamics and expression for its patch: note velocity, any controller number (for example modulation or expression controllers), channel or polyphonic pressure, plug-in parameters, and note expression. Several paths MAY carry the same musical quantity at once (for example velocity for the attack and a controller for the sustained level). The configured dynamics, controllers, volume and pan paths MUST be preserved when techniques change (PR-A 5; OM-A 4). [M09 → SPEC-063, SPEC-064]

**SPEC-064-R-38** **Response curves** (T-4). Each path MUST map its input (the dynamic level in dB relative to mf, SPEC-001-R-139, or a normalised 0–1 expression value) to its output range through a **response curve**: linear, a power curve with a parameter, an S-curve with a parameter, or a breakpoint table. Curves MUST be monotonic unless the user explicitly allows otherwise, MUST be evaluated exactly or by tables with the same operations on every platform (SPEC-002-R-118: no platform mathematics library in D1 outputs), and MUST quantise to the path's integer range by a stated rule. Curves MAY be set per profile and overridden per assignment (R-65). [M09 → SPEC-063, SPEC-064]

**SPEC-064-R-39** **CC routing** (T-4). An assignment MAY re-route any musical controller stream (for example, send expression on another controller number, or send one quantity to two controllers) and MAY send fixed controller values at the start of playback. Routing MUST NOT reuse a controller number that a rule of the same slot uses as a technique switch without showing a conflict. [M09 → SPEC-064; UI M14 → SPEC-098]

**SPEC-064-R-40** **Continuity.** A crescendo or diminuendo MUST continue smoothly through technique changes: a switch MUST NOT reset an expression controller unless the profile's return action requires it, and then the expression value MUST be re-sent in phase 3 before the next attack (PR-A, case "Soft and loud accented falls under a crescendo": "continuous expression"). [M09 → SPEC-063, SPEC-064]

**SPEC-064-R-41** **Velocity-selected techniques.** Jubelle MUST NOT reserve musical velocities globally for any technique (PR-A 5). If a profile declares that a patch selects a technique by velocity range, the mapping editor MUST show the trade-off (which dynamics can still be expressed by velocity) and let the user choose how dynamics are expressed for that patch (for example by a controller instead); ~~the default for a newly assigned patch is `[owner]` (Q-64-04).~~ *(0.2, OD-936 item 3; Q-64-04)* for a newly assigned patch, velocity MUST stay the dynamics path and the velocity-selected techniques MUST stay unmapped until the user maps them. [M09 → SPEC-064; UI M14 → SPEC-098]

**SPEC-064-R-42** **Volume and pan.** Mixer volume and pan (SPEC-001-R-152) MUST remain the mixer's; a profile that also uses the volume controller for dynamics MUST declare it, and Jubelle MUST NOT apply the dynamic level twice (once in the mixer, once by the controller) `[confirm]` SPEC-063, SPEC-070. [M10 → SPEC-063, SPEC-070]

**SPEC-064-R-43** **Per-note pitch.** Pitch curves that remain synthesised (R-33) and tuning offsets MUST use per-note expression where the plug-in supports it, so that a bend on one note never affects another note of the same instrument (ARCH §5.8 P5; PLY-066); otherwise SPEC-062's channel-wide fallback applies with its stated limits. [M11 → SPEC-074; M09 → SPEC-062]

### 5.7 Per-instrument playback transposition
**SPEC-064-R-44** An assignment and a profile MAY declare a **playback transposition** (whole semitones, optionally cents) applied to the musical notes sent to the slot, after concert pitch and tuning, for patches that sound at another octave or pitch than the note number suggests (T-5). It MUST NOT change notation, written or concert pitch, or the score's transposition data, and MUST NOT apply to switch notes or to drum-map notes (R-28, R-74). Notes transposed outside 0–127 MUST NOT be sent and MUST be reported. [M09 → SPEC-064; model: SPEC-001-R-231 (ED-12)]

### 5.8 Timing: lead time, attack and latency compensation
**SPEC-064-R-45** **Lead time.** A switch MUST be scheduled at its attack's time minus the rule's lead time. If that instant would fall while a note served by the same slot is still sounding and the profile declares that the switch **affects sounding notes**, Jubelle MUST, in this order: move the switch to just after that note's end if the lead time still allowed for the new attack is at least the rule's minimum lead (default 0 ms); otherwise send it at the minimum lead before the attack and report a **timing conflict**. It MUST NOT shorten, delay or move a musical note to make room (PR-A 6). [M09 → SPEC-064]

**SPEC-064-R-46** **Sample attack compensation** (T-6). A rule or profile MAY declare an **attack offset** in ms (the time from note-on to the perceived onset of the sample, per technique and optionally per dynamic range). Jubelle MUST then send that note-on earlier by the offset, so that the perceived onset is on the musical time; its switches move with it. Attack offsets MUST be capped (500 ms `[confirm]`), MUST be zero unless declared, and are part of the plan (D1). [M09 → SPEC-064]

**SPEC-064-R-47** **Pre-roll.** When playback or export starts at a position where the first events need earlier time (lead times, attack offsets, chase, R-58), Jubelle MUST begin sending those events in a **pre-roll** before the first sounding sample, of the length needed (up to 1 s `[confirm]`), and MUST NOT shift the musical start. Pre-roll time counts in the first-sound budget (PB-070, PB-071) `[confirm]` SPEC-900. [M10 → SPEC-070]

**SPEC-064-R-48** **Plug-in latency compensation** (T-6). The latency a plug-in reports and the host-process transport latency MUST be compensated in the **audio graph** (SPEC-070, SPEC-075), so that every instrument's output is aligned to the same timeline; it MUST NOT be baked into the plan, which stays plug-in independent (ED-07). A change of reported latency MUST be honoured at the next safe point without a stuck note `[confirm]` SPEC-074. [M10 → SPEC-070; M11 → SPEC-074, SPEC-075]

**SPEC-064-R-49** Live MIDI monitoring (playing a MIDI keyboard into a plug-in) cannot be compensated in advance; Jubelle MUST show the total monitoring latency for the instrument (PB-083) and MUST NOT apply attack offsets to live input `[confirm]` SPEC-072. [M10 → SPEC-072]

### 5.9 Note lengths and transitions
**SPEC-064-R-50** Note lengths from SPEC-062 (staccato percentages and the like) MUST be applied to the musical note-off; when the realisation is a sampled short technique, R-32 applies (no double shortening). [M09 → SPEC-062]

**SPEC-064-R-51** **Legato transitions** (T-7). A profile MAY declare how its patch plays a legato connection (slur): by overlapping the next note-on before the previous note-off by a declared time, by a switch or controller held across the phrase, or not at all. Jubelle MUST apply the declared method to legato connections of the intent (R-09), and MUST NOT create an overlap on a patch that does not declare one. [M09 → SPEC-064, SPEC-062]

**SPEC-064-R-52** A legato overlap MUST NOT change the time of either musical note in the score timeline; it is a plan offset of the earlier note's note-off (phase 0 exception of R-17). [M09 → SPEC-064]

**SPEC-064-R-53** **Repeated pitches** (T-7). For two attacks of the same pitch on one channel where the first would still sound, Jubelle MUST end the first note before the second note-on on that channel (by a declared minimum gap, default 1 ms `[confirm]`), unless the profile declares repetition or round-robin behaviour that needs otherwise. [M09 → SPEC-064]

**SPEC-064-R-54** Profiles MAY declare a **release behaviour** (release triggers, a hold time after note-off) that Jubelle uses only to compute when a note is "still sounding" for R-45 and R-67; it MUST NOT lengthen notes. [M09 → SPEC-064]

### 5.10 Switch state, reset and chase
**SPEC-064-R-55** **State tracking.** Jubelle MUST track, ~~per slot and per profile exclusivity group~~ *(0.3, finding 4)* per **state domain** (R-67) and per profile exclusivity group, the switch state at every plan position, as a function of the plan (AP5). Held momentary switches, controller values and parameter values set by rules are part of the state, each tracked in the domain of its own state kind (R-67). [M09 → SPEC-064]

**SPEC-064-R-56** **Return to the underlying state.** After a temporary (attack) technique, Jubelle MUST return the slot to the underlying span technique or the patch default **as the profile requires**: by sending the base switch in phase 1 or 2 before the next attack that needs it, by doing nothing for a one-shot that reverts by itself, or by an explicit reset action (PR-A 6). No switch MUST be left stuck: after the attack following a temporary technique, the state MUST equal what the intent requires (PR-A case 1). [M09 → SPEC-064]

**SPEC-064-R-57** **Default and reset state.** Each profile MUST declare (or leave unknown) the patch's default state per group and a reset action list. At the start of playback, at a route change, and after a patch reload, Jubelle MUST bring each slot to the state the plan requires at that point (R-58). [M09 → SPEC-064]

**SPEC-064-R-58** **Chase.** For any plan position p, Jubelle MUST be able to compute the state of every slot at p, and on **seek, loop wrap, repeat jump, restart, patch reload, host restart (R-101) and offline export from p** MUST send the actions that establish that state in the pre-roll before p (R-47). The state reached by chasing to p MUST equal the state reached by playing from the start to p (PR-A 6; property test T-15). Chase actions MUST be minimal (only groups whose state differs from the slot's last known state, or all groups after a reload). [M09 → SPEC-064; M10 → SPEC-070]

**SPEC-064-R-59** **Stop and route change.** On stop, pause, and before an assignment or route change takes effect, Jubelle MUST release every held switch and end every sounding note it started on the affected routes (PR-A 6), within PB-076's limit. It MUST NOT rely on a blanket "all notes off" message unless the profile declares it safe for the patch. [M10 → SPEC-070]

### 5.11 Routes, slots, multi-timbral instruments and shared-route conflicts
**SPEC-064-R-60** **Profiles in the project.** Every profile an assignment uses MUST be **embedded in the project** by content (its canonical form, identified by digest), so that playback is a function of the project alone (ARCH-R-29; review C-4) and a project opens with its mappings on another machine. A user-library profile is a template; updating a project to a newer revision of a profile MUST be an explicit, undoable user action, and an updated profile in the library MUST NOT change existing projects silently (PR-A 8 "Save versioned profile data and routing with the project"). *(0.2)* Stored as SPEC-001-R-228 and SPEC-010-R-124. [M03 → SPEC-010; M09 → SPEC-064]

**SPEC-064-R-61** **Plug-in instances** are project-level objects with stable IDs, each with its plug-in identity, saved states (R-89) and buses; several score instruments MAY use one instance (T-8; ED-04). [M03 → SPEC-001-R-224 to R-226 (v0.6, ED-04), SPEC-010-R-123; M11 → SPEC-074]

**SPEC-064-R-62** A **route** is (plug-in instance ID, event input bus index, MIDI channel 1–16), with a stable identity; route order (for R-17) is the instance order, then bus, then channel. [M09 → SPEC-064]

**SPEC-064-R-63** A **slot** is a user-declared patch inside an instance, with a label, the route(s) it listens on and the profile bound to it. Because a host may not reveal which patch it has loaded (PR-A "Kontakt alone does not identify the loaded instrument"), the slot's identity MUST come from the user's choice or a verified match (R-78), never from parsing the plug-in's state. [M09 → SPEC-064; M11 → SPEC-074]

**SPEC-064-R-64** An **assignment** links one score instrument (SPEC-001-R-015) to one slot, or to several slots with a per-technique choice (a library that plays some techniques from a separate patch), plus per-assignment overrides of the profile (curves, transposition, rules, timing: R-87). Each instrument of a player has its own assignment, so an instrument change (SPEC-001-R-016) changes route at the change position, with R-59's release first. [M09 → SPEC-064; model: SPEC-001-R-229 (ED-04)]

**SPEC-064-R-65** **Simultaneous parts** (PR-A 7). Jubelle MUST detect, per slot, overlapping attacks or sustained notes whose intents need different states of one exclusivity group, including a sustained note in one voice under a new attack in another voice or instrument on the same slot. [M09 → SPEC-064]

**SPEC-064-R-66** For such a conflict Jubelle MUST, in order: use another slot that the assignment declares as an **independent alternative** (a second instance or an isolated channel, R-67) where available; otherwise apply the documented **fallback**: keep the sounding note's state and play the new attack in that state, realising its technique `unavailable` with the reason "shared patch busy" (~~default `[owner]` Q-64-03~~ *(0.2, OD-936 item 3; Q-64-03)* this is the default; stored per assignment as SPEC-001-R-229's conflict choice `keepSounding`); and show the conflict, reproducibly, in diagnostics and the explanation. It MUST NOT steal a sounding voice (end a sounding note early to change state) unless the user chooses that fallback for the assignment. [M09 → SPEC-064]

**SPEC-064-R-67** Jubelle MUST NOT assume that different MIDI channels isolate a shared patch's switch state. ~~Channels are treated as **isolated** only when the profile's route template says so and that fact is verified, or the user states it for his setup; otherwise all channels of a slot share one state (PR-A 7).~~ *(0.3, finding 4)* **State domains.** For each slot and each state kind (`switch`: technique switch state and held switches; `controller`: controller, pressure and pitch-bend values; `program`: program and bank; `parameter`: plug-in parameter values), the routes that share state form one **state domain**, defined only by data persisted in the project:
1. `parameter`: one domain per instance (every slot and route of the instance), always;
2. `switch`, `controller`, `program`: if the slot's state-sharing statement (SPEC-001-R-245) for that kind is `isolatedPerRoute`, each route of the slot is its own domain; if it is `sharedAcrossRoutes` **or `unknown`**, all routes of the slot form one domain (the conservative default: unknown = shared, PR-A 7);
3. different slots never share a `switch`, `controller` or `program` domain, because a route belongs to at most one slot (SPEC-001-INV-061); an assignment that would put one route into two slots MUST be refused (`E-ROUTE-TAKEN`, "Channel 2 of Kontakt 1 already plays *Tbn 3*") (provisional, Q-64-14);
4. a profile's route template MAY declare isolation per kind with its evidence (R-115a); Jubelle offers it to the user, showing whose evidence it is, and writes it into the slot's statement only when the user accepts it; it never takes effect from the profile alone, so the domains are identical on every machine and after reopening.
Conflict detection (R-65), state tracking (R-55), chase (R-58), ordering (R-17) and the explanation (R-89) MUST use these domains. [M09 → SPEC-064; model: SPEC-001-R-245]

**SPEC-064-R-68** Trombone 3 and 4 (PR-A case 5) and any two parts MUST respond independently when assigned to independent slots, with no event of one part's plan affecting the other's state. [M09 → SPEC-064]

### 5.12 Multiple outputs, mixer routing, automation and effects
**SPEC-064-R-69** **Multiple outputs** (T-8). An instance's audio output buses MUST be connectable to mixer channels; a mixer channel has its own stable ID independent of instrument IDs (ED-08); several instances or buses MAY feed one channel and one instance MAY feed several channels. Output assignments MUST be saved with the project. [M10 → SPEC-070; M11 → SPEC-074; model: SPEC-001-R-224, R-227 (ED-08)]

**SPEC-064-R-70** A profile's **output map** MAY name which output bus carries what (for example drum kit components to separate outputs); Jubelle MUST offer to create mixer channels from it when the patch is assigned, and stems (SPEC-073; PLY-061, PLY-077) MUST be able to use those channels. Without an output map, Jubelle MUST NOT guess which bus carries what. [M10 → SPEC-073; M11 → SPEC-074]

**SPEC-064-R-71** **Mixer routing and effects** (T-10): plug-in instrument outputs MUST be ordinary mixer sources for channel strips, inserts, sends and buses (ARCH §5.9; SPEC-076 for built-in effects; third-party VST3 effects through the host process). [M10 → SPEC-070, SPEC-076; M11 → SPEC-074]

**SPEC-064-R-72** **Automation** (T-10): mixer parameters and plug-in parameters MAY be automated over musical time. Automation MUST be anchored to score positions (SPEC-001's position type), never printed, kept out of notation, and played through the plan (phase 3) for plug-in parameters and through the graph for mixer parameters. ~~Its data home and scope are `[owner]` (ED-13, Q-64-06); until decided, no automation data is written.~~ *(0.2, OD-936 item 3; Q-64-06)* Scope: mixer volume, mixer pan and plug-in parameters, with the editing interface in M14. Data home as ED-13 recommends (automation lanes in the playback setup, anchored to score positions), to be added to SPEC-001 by a later additive revision when SPEC-070 is written (M10); until that revision exists, no automation data is written. [M10 → SPEC-070; UI M14 → SPEC-098; model: ED-13, later SPEC-001 revision]

**SPEC-064-R-73** A plug-in parameter that a rule or automation sets MUST be addressed by the identifier the plug-in reports (SPEC-074), never by its display name, and MUST be validated against the instance's reported parameter list at load (missing → R-79's rule). [M11 → SPEC-074]

### 5.13 Drum mapping and percussion
**SPEC-064-R-74** **Drum maps** (T-9). A profile MAY carry a **drum map**: for each library sound, its note number (0–127), optional velocity range or switch, optional output bus, and the drum-kit component and variant (SPEC-001-R-025, R-026) or stem category it corresponds to. [M09 → SPEC-064]

**SPEC-064-R-75** For an unpitched percussion instrument assigned to a profile with a drum map, Jubelle MUST send each note's (component, variant) as the drum map says, using SPEC-001's library-specific mapping in the playback setup for per-score corrections (*(0.2)* SPEC-001-R-232). A component the drum map does not cover MUST NOT be guessed (no fallback to the General-MIDI number for a library sound): it is silent, listed in diagnostics and offered for mapping (PR-A "Missing patch or unknown switch": "No guessed notes"). [M09 → SPEC-064]

**SPEC-064-R-76** **Automatic drum configuration** (OR-V): when a drum instrument is assigned to a slot whose profile has a verified drum map, Jubelle MUST propose the mapping of the score's kit components to the library's sounds by stem category and component name, show the proposal, and apply it on the user's confirmation; unmatched components are listed. [M11 → SPEC-074; engine M09 → SPEC-064]

**SPEC-064-R-77** Drum maps MUST NOT be affected by playback transposition (R-44) or by switch handling, except where the drum map itself declares a switch. [M09 → SPEC-064]

### 5.14 Profile matching, automatic configuration, missing patches
**SPEC-064-R-78** **Matching suggests, asks, never assumes** (PR-A workflow). When a plug-in is assigned, Jubelle MUST list the profiles whose target matches the plug-in as it reports itself (class identifier and version in range), ordered verified first, and: apply one automatically only if exactly one **verified** profile matches **and** the patch can be confirmed (the user picks the patch label, or R-80's digest match); ask when several match or the patch is unknown; and always offer manual setup (R-83) and "no profile" (plain notes, no switches). *Reasoning: PR-A "Suggest verified matches, ask when ambiguous, and offer manual setup"; OR-V "configure plugins automatically".* [M11 → SPEC-074; engine M09 → SPEC-064]

**SPEC-064-R-79** **Missing or mismatched patches.** If an assignment's instance cannot load, its slot is unconfirmed, the plug-in reports a version outside the profile's range, or a rule refers to a parameter or bus the instance lacks, Jubelle MUST keep the score fully editable, MUST NOT send any switch, controller or note to that route that it cannot verify, MUST show a useful warning (what is missing, on which instrument, what to try) and MUST offer remapping (PR-A 8, 9; PLY-095). **Suppression:** switch notes of an unavailable or unconfirmed route MUST NOT be sent anywhere, so they cannot sound as bass notes (PR-A 9). [M11 → SPEC-074; engine M09 → SPEC-064]

**SPEC-064-R-80** **Confirmed-state recognition** (optional, `[owner]` licensing, review L-6): Jubelle MAY remember, per slot, the digest of a state the user confirmed as a patch, and later treat an identical digest as that patch. A different digest means "unconfirmed", never "different patch". [M11 → SPEC-074]

**SPEC-064-R-81** **Never parse opaque state.** Jubelle MUST NOT parse, decode or interpret a plug-in's saved state to identify the loaded patch or for any other purpose (review L-6). It MAY compare a state's digest with a digest the user previously confirmed as a given patch (R-80) `[owner]` licensing review. [M11 → SPEC-074]

**SPEC-064-R-82** **Library change.** Changing a slot's library or profile MUST keep the score canonically equal (R-05) and MUST re-plan every affected instrument; techniques the new profile does not serve are realised by R-33 and listed. [M09 → SPEC-064]

### 5.15 The mapping editor (engine side), audition, MIDI Learn, presets, overrides
**SPEC-064-R-83** The engine MUST provide, for the mapping editor (UI in SPEC-098, M14): create, edit, duplicate, reset and delete of profiles and rules; **manual numeric entry** of every field; timing controls (lead, attack offset, hold, release, minimum gap); curve editing (R-38); and validation with plain messages. Each change to a project's embedded profile or assignment MUST be one undoable step (SPEC-020). [M09 → SPEC-064; UI M14 → SPEC-098]

**SPEC-064-R-84** **Audition.** The user MUST be able to audition a rule (send its actions and a test note) and a score note (play its plan events), after which Jubelle MUST restore the slot's prior state by chase (R-58) (PR-A 8, 9). Audition MUST NOT change the document. [M11 → SPEC-074; engine M09 → SPEC-064]

**SPEC-064-R-85** **MIDI Learn from observable input.** MIDI Learn MUST fill a rule's note, controller or velocity from MIDI that Jubelle actually receives: from a MIDI input device (SPEC-072), or from a plug-in's event output bus when the plug-in has one and sends on it (SPEC-074). Jubelle MUST NOT assume that clicking a plug-in's on-screen keyboard produces MIDI that Jubelle can observe (PR-A 8); when nothing arrives within the learn window it MUST say so and offer manual entry. [M10 → SPEC-072; M11 → SPEC-074]

**SPEC-064-R-86** **Presets and reuse** (PR-A 8; T-16). The user MUST be able to save a profile, or a set of assignments (an ensemble setup: which instruments go to which slots with which profiles), as a **user preset** in his library and apply it to other projects. [M09 → SPEC-064; library storage: SPEC-010 user library `[confirm]`]

**SPEC-064-R-87** **Per-project overrides.** An assignment MAY override any profile field for one project (R-64); the override is stored with the assignment, the embedded profile stays unchanged, and the explanation shows "overridden in this project". [M09 → SPEC-064]

**SPEC-064-R-88** Clearing an override, resetting a rule or replacing a profile MUST be possible per field, per rule and per profile, each one undo step. [M09 → SPEC-064]

### 5.16 Explaining playback
**SPEC-064-R-89** For any selected note, Jubelle MUST be able to show the **resolved playback**: the instrument, slot, route, profile and revision; each technique with its source and realisation; the switch number(s), trigger mode and timing actually used; the expression paths and values at the attack; and every fallback or conflict with its reason (PR-A 9). The explanation MUST be computed from the same plan as playback (never a separate approximation). [M09 → SPEC-064; UI M13/M14 → SPEC-094, SPEC-098]

**SPEC-064-R-90** Reason codes MUST be a fixed, documented list (at least: `no-rule`, `unverified-route-suppressed`, `route-unavailable`, `exclusive-conflict`, `shared-patch-busy`, `timing-conflict`, `out-of-range`, `override`, `tie-continuation`, `synthesised`, `approximated`), each with a plain sentence (SPEC-903 localisation). [M09 → SPEC-064]

### 5.17 State restoration and saved data
**SPEC-064-R-91** **What is saved with the project** (T-11): the embedded profiles (R-60); plug-in instances with plug-in identity (class identifier, name, vendor, version as reported), and their saved states as **one or more named opaque blobs** (for VST3, the component state and the controller state, ED-09); slots, routes, assignments, overrides, output and mixer channel assignments; the playback transposition; and the profile **pin** of each slot (profile ID, revision, digest). Blobs follow SPEC-010-R-11 (stored once by digest). *(0.2)* Data: SPEC-001-R-223 to R-232 (v0.6); format: SPEC-010-R-123 to R-126 (v0.7). [M03 → SPEC-010; model: SPEC-001 v0.6 (ED-04, ED-09)]

**SPEC-064-R-92** **Restoring** (T-11). On open, Jubelle MUST restore each instance's states in the order the plug-in standard requires (SPEC-074), then bring each slot to the plan's state at the play position by chase (R-58) before the first sound. If the reported plug-in version differs from the saved one, Jubelle MUST still try the saved state, mark the slot "check this instrument" and tell the user once; it MUST NOT discard the state or the assignment. [M11 → SPEC-074]

**SPEC-064-R-93** States are captured at save as SPEC-010-R-52 says; a state that could not be read is saved as last known, and the user is told (SPEC-010-R-52). No timestamp or machine path MAY be stored in profile or assignment data (ARCH-R-53, ARCH-R-54). [M03 → SPEC-010; M11 → SPEC-074]

**SPEC-064-R-94** A project opened without the plug-in installed MUST keep every instance, state, slot and assignment byte for byte on re-save (SPEC-010 preserves unknown data likewise), so that opening on another machine never loses the setup. [M03 → SPEC-010; M11 → SPEC-074]

### 5.18 Real-time and offline rendering
**SPEC-064-R-95** Real-time playback and offline rendering MUST send identical plan events (R-19), including pre-roll and chase. Offline rendering MUST use the plug-in standard's offline processing mode where the plug-in supports it, and otherwise render at real-time pace with a progress indication `[confirm]` SPEC-073, SPEC-075. The resulting audio is D3 for third-party plug-ins (SPEC-002-R-115); the plan is D1. [M10 → SPEC-073; M11 → SPEC-075]

**SPEC-064-R-96** Hybrid audio caches (PLY-137) MUST include the embedded profile digests and the assignment data in their keys (SPEC-002-R-62, R-123). [M10 → SPEC-070]

### 5.19 CPU and memory
**SPEC-064-R-97** The mapping stage (intent to plan) MUST meet §8's targets so that it adds little to re-preparation (PB-073). It MUST NOT run on the audio thread (R-21). [M09 → SPEC-060, SPEC-900]

**SPEC-064-R-98** **Demanding plug-ins as fast as possible** (OR-V; T-13). Plug-in processing MUST be able to use several processor cores (independent host processes or threads in parallel, SPEC-075), MUST NOT make the audio thread wait (SPEC-002-R-60), and Jubelle's own overhead per instance MUST be budgeted (PB-084) and measured with JT-LOAD (SPEC-900). Instruments that are muted, have no notes in the playing range, or are frozen by hybrid audio SHOULD not be processed where the plug-in standard allows stopping processing safely `[confirm]` SPEC-074. [M11 → SPEC-075, SPEC-900]

**SPEC-064-R-99** Memory used by the plan MUST be bounded per event (§8) and plan blocks MUST follow SPEC-002's block lifetimes. Library memory (samples) is the plug-in's; Jubelle MUST report each host process's memory in diagnostics (R-103). [M10 → SPEC-070; M11 → SPEC-075]

### 5.20 Sandboxing and crash recovery
**SPEC-064-R-100** Plug-ins MUST run outside the main process by default (ARCH §12.7; PLY-146). A host crash or hang MUST NOT harm the document, the plan or other instruments (ROADMAP M11 exit). [M11 → SPEC-075]

**SPEC-064-R-101** **Recovery** (T-14). After a host crash, Jubelle MUST: silence the affected instruments, tell the user once which instruments are affected, restart the host (bounded retries, 3 `[confirm]`), reload each instance's last known state, chase every slot to the current position (R-58), and resume at a buffer boundary; on repeated failure it MUST mark the instance "crashed" with the reason and leave the rest playing. The process grouping (per instance, per plug-in, per vendor) is SPEC-075's; it MUST allow per-instance isolation (ED-17). [M11 → SPEC-075]

**SPEC-064-R-102** An in-process option, if offered (ARCH §12.7 `[confirm]`), MUST be per instance, off by default, and labelled as giving up crash protection. [M11 → SPEC-075]

### 5.21 Diagnostics and troubleshooting
**SPEC-064-R-103** **Compatibility diagnostics** (T-15). For each instance and slot Jubelle MUST show: load status, reported identity and version, latency, profile and pin, verification summary (how many rules verified, unverified, unsupported), unresolved conflicts, suppressed events, host-process restarts and drop-outs (SPEC-002-R-62). [M11 → SPEC-074; UI M14 → SPEC-098]

**SPEC-064-R-104** **Troubleshooting test.** Jubelle MUST offer a per-slot test that plays each mapped technique in turn (with chase before and after) and measures whether the slot produced any output signal above a threshold for each, listing silent techniques as "no sound detected: check the mapping" (a hint, never a verdict). [M11 → SPEC-074]

**SPEC-064-R-105** A **plan trace** export (the G5 events of a selected range, R-22) MUST be available for support, readable as text. [M09 → SPEC-064]

**SPEC-064-R-106** Diagnostics bundles and bug reports MUST NOT include plug-in states, audio or sample content, and MUST include profile data only when the user ticks it (review L-7; SPEC-123). [M12 → SPEC-123; M19 → SPEC-101]

### 5.22 User-created, reusable and shareable profiles
**SPEC-064-R-107** Users MUST be able to create profiles from scratch or from a copy (R-83) (T-16). [M09 → SPEC-064]

**SPEC-064-R-108** **Export and import.** A profile (or a set) MUST be exportable as a single file in the profile schema and importable on another machine; import validates (R-26), shows the target and verification status as recorded by the author, and stores the profile in the user library. Imported verification records MUST be shown as "verified by the profile's author", distinct from the user's own verification. *(0.2)* Downloaded profiles and packages follow §5.26. [M09 → SPEC-064; file handling: SPEC-010 `[confirm]`]

**SPEC-064-R-109** **Overrides travel separately.** Per-project overrides (R-87) belong to the project; exporting a profile exports the profile only, unless the user chooses "export with this project's adjustments" (which produces a new profile revision). [M09 → SPEC-064]

**SPEC-064-R-110** **Versioning.** Editing a library profile creates a new revision with the same profile ID; projects keep their pinned revision (R-60) until updated. Jubelle MUST show when a newer revision exists and what changed (rules added, removed, changed). [M09 → SPEC-064]

**SPEC-064-R-111** Shared profiles MUST NOT carry sample content, audio, plug-in states, licence data, user names or machine paths (R-26). The author field is free text the user chooses. Terms of sharing are `[owner]` (review L-5). [M09 → SPEC-064]

### 5.23 Performance MIDI export
**SPEC-064-R-112** SPEC-013's existing export modes MUST stay free of library data (SPEC-013-R-119 unchanged; PR-A 2 "Omit control notes from … ordinary musical MIDI export"). [M04/M09 → SPEC-013]

**SPEC-064-R-113** A separate **performance MIDI for this sound setup** option MUST be offered (PR-A 2): it writes the plan's events as sent to each route (switch notes, controllers, channels, timing including lead and attack offsets), one track per route or per slot, with the routes named. It MUST be off by default and labelled as tied to the current libraries (~~`[owner]` Q-64-05~~ *(0.2, OD-936 item 3; Q-64-05)* decided: offered, off by default). It is specified in SPEC-013's next revision using R-17's phase order. [M09 → SPEC-013]

### 5.24 Verification and the compatibility matrix
**SPEC-064-R-114** Verification MUST proceed in this order (PR-A "Validation"): (1) synthetic event traces and the mock instrument for every requirement (§9); (2) each profile rule checked against **authorised documentation** or **owner testing** with the actual library; (3) listening by the owner on both of the first two libraries. Results MUST be recorded per cell of Appendix A as `verified`, `unsupported` or `awaiting-hardware` with date, versions and method. [M09/M11 → SPEC-901]

**SPEC-064-R-115** A profile MAY be suggested automatically (R-78) only when verified; unverified profiles are offered only on request and labelled. [M11 → SPEC-074]

**SPEC-064-R-116** Profiles produced by owner testing MUST record, per rule, which acceptance tests (§9) passed with that library and version, so that a later library update can be re-checked against the same list. [M11 → SPEC-901]

### 5.25 Clean-room and commercial rules
**SPEC-064-R-117** Specification and implementation of this feature MUST use only permitted inputs (CLEANROOM §1). No vendor manual, SDK text beyond the MIT-licensed VST3 standard (verified in SPEC-074), or program of another vendor MAY be used as a design source; patch facts in profiles come only from authorised documentation or owner testing (OD-933), and each profile records its source. [all → CLEANROOM]

**SPEC-064-R-118** Until the owner's licensing review answers review L-4, Jubelle MUST ship **no** profile that names a commercial library, vendor or host. Profiles from the owner's testing are kept in his user library. *(0.2, OD-936 item 2)* This requirement **stands**: profiles are obtainable separately as downloads (§5.26), and the application itself contains no profile, catalogue or link naming a commercial library, vendor or host until the licensing review decides (R-123). [M22 → SPEC-125; `[owner]`]

**SPEC-064-R-119** The profile format, the mapping engine and the editor are Jubelle's own proprietary design and MUST NOT depend on any component under GPL or any licence not approved in `DEPENDENCIES.md` (CLEANROOM; D-005). [all]

### 5.26 Downloadable instrument profiles (added in 0.2, OD-936 item 2)
*The owner's decision (OD-936 item 2): "no jubelle will not ship those plugins. I want presets that people can download and it will configure the score to use what ever plugin". Recorded as: Jubelle ships no third-party plug-ins or their content; instrument profiles (presets) are downloadable separately, and loading one configures the score to use whichever plug-in it describes; R-118 stands; the source, hosting and naming of downloadable profiles stay `[owner]` for the licensing review.*

**SPEC-064-R-122** **No third-party plug-ins or content shipped.** Jubelle MUST NOT ship, bundle, install, download or redistribute any third-party plug-in, sample library, library content or vendor preset. The user obtains and licenses his plug-ins himself; Jubelle only hosts what is installed (OD-936 item 2). [all → SPEC-125; Rule]

**SPEC-064-R-123** **Downloadable profiles.** Instrument profiles MUST be obtainable separately from the application, as a **profile file** (one profile, R-108's format) or a **profile package** (several profiles and, optionally, one ensemble setup, R-86, with a package manifest listing them, its own package ID, version and author field). Jubelle MUST be fully usable without any download, and MUST NOT contact a network service unless the user starts a download or an update check himself (offline use). Where profiles are hosted, who publishes them, whether Jubelle offers a catalogue or a link to one, and whether profile names, files or catalogues may use the names of commercial libraries, vendors or hosts are `[owner]` for the licensing review (review L-4, L-5; Q-64-07); until decided, the application MUST contain no catalogue of, and no link to, profiles naming a commercial library, vendor or host (R-118). [M09 → SPEC-064; hosting and source M22 → SPEC-125 `[owner]`]

**SPEC-064-R-124** **Content of downloads.** A downloaded profile or package MUST contain only profile documents, at most one ensemble setup and its manifest, all in Jubelle's schemas. It MUST NOT contain sample content, audio, plug-in states, licence data, scripts, expressions evaluated as code, executable code, or any reference that would make Jubelle fetch or run something (R-26, R-111). Jubelle MUST refuse, plainly and without storing anything, a download containing any other member or failing validation (R-26 limits; T-30). Nothing in a download is ever executed. [M09 → SPEC-064]

**SPEC-064-R-125** **Installing.** Installing a profile or package MUST: validate it (R-124); check its provenance (R-126); show the user, before anything is stored, the targets (plug-in and patch labels as recorded, R-24), the author field, the verification status **as recorded by the author** ("verified by the profile's author", R-108), and any conflict with what is already installed (R-127); and store it in the user library on confirmation. Installing MUST NOT change any project. [M09 → SPEC-064; UI M14 → SPEC-098]

**SPEC-064-R-126** **Provenance and trust.** The user library MUST record for each installed profile where it came from (the source label the user or the package states, and the package ID and version), the content digest, and whether its origin was checked. Whether packages are signed, and by whom, is `[owner]` for the licensing review; until decided, every downloaded profile is labelled "from a source Jubelle has not checked". Trust in a source MUST NOT change a rule's verification status: an author's records are shown as the author's (R-108), and the user's own verification is separate (R-04). This record is kept in the user library, never in a project (no user names, paths or timestamps in project data, R-93). [M09 → SPEC-064; signing M22 → SPEC-125 `[owner]`]

**SPEC-064-R-127** **Versioning, updates and conflicts with user edits.** Profiles keep R-110's identity (profile ID, revision); packages carry a version. A profile whose schema major version is newer than Jubelle supports MUST be refused with a plain message; a newer minor version is accepted with unknown optional members preserved (R-23). When the user installs a newer revision of a profile already in his library:
1. the library keeps the older revision until the user removes it; projects keep their pinned revision (R-60) and are only offered the update (R-110: what changed: rules added, removed, changed);
2. if the user had edited his library copy (a revision he made himself from the downloaded one), the update MUST NOT overwrite his edits: Jubelle MUST offer "keep mine", "use the new download" and "keep both" (the user's copy then gets a new profile ID), with the changed rules listed; the default is "keep both";
3. when a project is updated to a newer revision, its per-project overrides (R-87) MUST be kept; overrides of fields that the new revision removed are listed and kept inactive, never silently dropped; the update is one undoable step (R-83).
[M09 → SPEC-064; UI M14 → SPEC-098]

**SPEC-064-R-127a** *(0.3; finding 3)* **Equal-revision conflicts.** A profile ID and revision do not identify content; the digest (R-24a) does. Two editors can produce different contents with the same profile ID and revision. Jubelle MUST therefore:
1. key the user library by digest; when the user installs or imports a profile whose ID and revision equal an installed one but whose digest differs, show "same revision number, different content" with the changed rules listed, and offer "keep the installed one", "use the new one" and "keep both" (default "keep both"); no choice changes any project (INV-10);
2. pin projects by digest (SPEC-001-R-228, R-247): a project's embedded copy is **never replaced** because another copy with the same ID and revision exists, is installed, is pasted in or is opened in another project; a project MAY hold both copies (for example after copying an instrument from another score), each slot keeping its own;
3. offer a project update only for a strictly greater revision of the same ID (R-110, R-127); replacing an embedded copy by a different-content copy of the same revision is possible only as the user's explicit choice ("replace with this version"), one undoable step, with the changed rules listed;
4. number a new revision made by editing as one more than the highest revision of that profile ID known to the library;
5. show the first 8 hexadecimal digits of the digest wherever two copies with the same ID and revision could be confused (library, explanation R-89, diagnostics R-103).
[M09 → SPEC-064; UI M14 → SPEC-098]

**SPEC-064-R-128** **Removing.** Removing an installed profile or package from the user library MUST NOT change any project: projects keep their embedded copies (R-60; SPEC-010-R-124) and keep playing. Jubelle SHOULD list the open or indexed projects that use the profile before removing it `[confirm]` SPEC-010 library index. A removed profile can be installed again from its file. [M09 → SPEC-064]

**SPEC-064-R-129** **Loading a profile or package configures the score.** Applying an installed profile or package to a score MUST configure the score to use the plug-in it describes, in one undoable step, after showing the user what will be set up and which score instruments it will apply to (proposed by instrument type and name, chosen by the user; nothing applied without confirmation): create or reuse a plug-in instance whose target matches (R-24; SPEC-001-R-224); declare slots and routes from the profile's route template (R-63; SPEC-001-R-226); embed the profiles (R-60; SPEC-001-R-228); create the assignments (R-64; SPEC-001-R-229) with the package's ensemble setup if any; offer mixer channels from an output map (R-70) and drum mapping (R-76); and re-plan (R-82). The music stays canonically equal (R-05). If the plug-in is not installed, or reports a version outside the profile's range, the configuration MUST still be applicable and saved, with the instance marked "plug-in not installed" or "check this instrument" and no events sent to it (R-79, R-94), so that a score set up on one machine plays on another where the plug-in is present. This is a user-chosen application and is not limited by R-78's rule for **automatic** suggestions; the profile's verification status is shown with it (R-115). [M09 → SPEC-064 (score side); M11 → SPEC-074 (instances); UI M14 → SPEC-098]

**SPEC-064-R-130** Profiles that Jubelle's publisher prepares for download follow the same rules as any other profile: patch facts only from authorised documentation or owner testing, with their source recorded (R-117); verification records per R-114 and R-116; no claim of compatibility before the matrix row is verified (R-03). [M22 → SPEC-125; Rule]

---

## 6. Invariants
- **SPEC-064-INV-01** Changing any profile, assignment, slot, instance or library leaves every SPEC-001 object outside the playback setup canonically equal (R-05).
- **SPEC-064-INV-02** No plan contains two switches of one exclusivity group of one slot for one attack (R-35).
- **SPEC-064-INV-03** For every plan position p: state(chase to p) = state(play from start to p) (R-58).
- **SPEC-064-INV-04** Every musical note's plan time equals its `perform` onset, minus only a declared attack offset (R-46); no other control event or rule moves it (R-18, R-45).
- **SPEC-064-INV-05** Every switch note number in a plan equals its rule's stored number (no transposition, R-28, R-44).
- **SPEC-064-INV-06** No event is addressed to an unavailable or unconfirmed route (R-79).
- **SPEC-064-INV-07** After stop, no held switch and no started note remains on any route (R-59).
- **SPEC-064-INV-08** Every embedded profile referenced by an assignment is present in the project and validates (R-60, R-26).
- **SPEC-064-INV-09** A tie continuation produces no note-on and no control event of its own (R-11).
- **SPEC-064-INV-10** *(0.2)* Installing, updating or removing a profile or package in the user library changes no project (R-125, R-127, R-128).
- **SPEC-064-INV-11** *(0.2)* No installed profile or package contains a member other than profile documents, an ensemble setup and a manifest, and nothing from a download is ever executed (R-124).

## 7. Operations and behaviours (summary, including errors)
| Operation | Behaviour | Errors and their handling |
|---|---|---|
| Assign a plug-in to an instrument | instance created or reused; R-78 matching; slot and assignment created; one undo step | plug-in fails to load: R-79 warning, score editable |
| Choose or change profile | profile embedded (R-60), plan rebuilt (R-82) | invalid profile: refused (R-26) |
| Edit a rule | revision of the project's embedded copy or the library copy (R-110), re-plan | invalid value: refused with the field named |
| Play, seek, loop, repeat | pre-roll with chase (R-47, R-58) | timing conflict: reported (R-45) |
| Stop | R-59 release | — |
| Host crash | R-101 | repeated failure: instance marked crashed |
| Save | R-91, R-93 | state unreadable: last known saved, user told (SPEC-010-R-52) |
| Open | R-92 restore, chase | version mismatch: "check this instrument"; missing plug-in: R-94 preserve |
| MIDI Learn | R-85 | nothing observed: say so, offer manual entry |
| Audition | R-84 | route unavailable: refused with reason |
| Export performance MIDI for this setup | R-113 | — |
| Import a profile | R-108 | invalid or over limits: refused, nothing stored |
| *(0.2)* Install a downloaded profile or package | R-124 to R-126 | forbidden content, invalid or newer major schema: refused, nothing stored; conflict with an installed profile: R-127 |
| *(0.2)* Update an installed profile | R-127 | user edits present: "keep mine", "use the new download", "keep both" (default) |
| *(0.2)* Remove an installed profile | R-128 | none: projects keep their embedded copies |
| *(0.2)* Load a profile or package into a score | R-129; one undo step | plug-in not installed or version out of range: configuration applied and saved, instance marked, nothing sent (R-79) |

## 8. Performance and quality targets
Measured as SPEC-900 measures (reference machines, HOT state); all `[confirm]` with SPEC-900 at its next revision.

| ID | Quantity | Document | Target |
|---|---|---|---|
| SPEC-064-P-01 | Intent resolution and mapping for the whole score (from performance events to plan) | BB-18×200, every instrument assigned to a mock profile with 40 rules | median ≤ 150 ms |
| SPEC-064-P-02 | Extra re-preparation time after a one-note edit due to mapping (PB-073) | BB-18×200 | p95 ≤ 5 ms |
| SPEC-064-P-03 | Chase computation for all slots at a seek | BB-18×200 | p95 ≤ 5 ms |
| SPEC-064-P-04 | Profile load and validation | a 4,096-rule profile | ≤ 50 ms |
| SPEC-064-P-05 | Plan memory | any | ≤ 64 bytes per control event on average |
| SPEC-064-P-06 | Pre-roll added to first sound | PLUG-18 with lead times ≤ 100 ms | within PB-071 |

## 9. Test obligations
All tests run first against **synthetic event traces and the mock instrument** (R-121 below), then, where marked "owner", with the real libraries (Appendix A). The mock instrument (a SPEC-901-R-20 test double, written by us) MUST emulate: latched, momentary, one-shot (self-reverting and not), end-of-note and velocity-range switches; shared state across channels or isolated channels; a reported latency; attack offsets; an event output bus for MIDI Learn; crashes and hangs. It records every received event with its sample offset.

**SPEC-064-R-120** Every requirement of §5 MUST be covered by at least one test below or in the owning specification, recorded in the test register (SPEC-901). [all → SPEC-901]

**SPEC-064-R-121** The mock instrument MUST exist as a test double before M09's mapping work is called done. [M09 → SPEC-901]


### 9.1 The proposal's acceptance cases (PR-A table, kept verbatim as the expected results)
| Test | Case | Expected result | Requirements |
|---|---|---|---|
| T-01 | Scoop → ordinary → fall → ordinary on a transposing trumpet | Correct samples, no stuck switch, no extra displayed or audible notes. Switching concert pitch leaves control numbers unchanged. | R-05, R-10, R-28, R-56, INV-05 |
| T-02 | Soft and loud accented falls under a crescendo | Same intended technique, distinct dynamics where supported, continuous expression and no double accent. | R-32, R-34, R-37, R-40 |
| T-03 | Marcato and staccatissimo | A user can map them to Growl and Brass Shake for one patch only. These are optional overrides, never universal defaults. | R-27 |
| T-04 | Begin mid-slur, loop across a fall, stop on a held switch | First attack has correct state, loop repeats consistently, stop releases the switch. | R-47, R-58, R-59 |
| T-05 | Trombone 3 and 4 plus overlapping voices | Each assigned part responds independently. A shared-route conflict is visible and reproducible. | R-65 to R-68 |
| T-06 | Ties, chords and repeated pitches | No retrigger on tie continuation, no duplicate switch per chord when a single switch suffices, correct one-shot rearming. | R-11, R-13, R-30, R-53 |
| T-07 | Save, reopen, change library, export | Mapping survives reopen, printed score stays identical, live and offline event order agree, ordinary MIDI contains no keyswitches. | R-19, R-60, R-82, R-91, R-112 |
| T-08 | Missing patch or unknown switch | No guessed notes. Show a useful warning and preserve the score. | R-75, R-79 |

### 9.2 Tests added by the review (gaps in the proposal's table)
| Test | Case | Expected result | Requirements |
|---|---|---|---|
| T-09 | Fall declared end-of-note on the mock | action at the note's sounding end, not at its attack | R-12, R-30 |
| T-10 | Patch selecting a technique by velocity range | trade-off shown; user's choice applied; no global velocity reservation | R-41 |
| T-11 | Two attack techniques of one exclusivity group, no combination rule | exactly one switch; conflict listed; deterministic choice | R-35, INV-02 |
| T-12 | Per-note override "play as growl" on one note | canonical dump of the music and PDF identical before and after; plan changed for that note only | R-05, R-15 |
| T-13 | Switch lead time 80 ms while the previous note on the slot still sounds, switch affects sounding notes | switch moved after the previous note's end or timing conflict reported; no musical note moved | R-45, INV-04 |
| T-14 | Momentary switch over a three-note phrase | held from before the first attack to after the last note-off; released on stop | R-30, R-59 |
| T-15 | Property test: for 10,000 random positions in SWING-SET and BB-DENSE with mock profiles | chase state equals play-from-start state | R-58, INV-03 |
| T-16 | Repeat and D.S. passes with a different technique on the second pass (playback passage on the pass) | each pass's state correct; jump chase correct | R-09, R-58 |
| T-17 | Player changes trumpet → flugelhorn mid-phrase, different slots | release on the old route before the change; new route chased | R-59, R-64 |
| T-18 | Patch reload and host crash during playback (mock crash) | state restored, slots chased, playing resumes; document untouched | R-92, R-101 |
| T-19 | Route unavailable with unverified switches | no event sent on any route for those switches (no bass notes) | R-79, INV-06 |
| T-20 | Transposition invariance: octave lines, concert/transposed layouts, instrument transposition change, playback transposition +12 | musical notes move as specified; switch and drum numbers never move | R-28, R-44, R-77 |
| T-21 | Mock reports 512 samples latency on one instance, 0 on another | outputs aligned within 1 sample; plan identical with and without latency | R-48 |
| T-22 | Attack offset 40 ms on bar 1 beat 1 at playback start | pre-roll used; perceived onset (mock's reported onset) on the beat | R-46, R-47 |
| T-23 | Legato patch declaring 30 ms overlap, and a patch declaring none | overlap only on the first; no score time changed | R-51, R-52 |
| T-24 | Two instruments on one instance, channels 1 and 2, isolation undeclared then declared | shared-state conflicts detected only in the first case | R-67 |
| T-47 | *(0.3, finding 4)* **State domains through playback.** The mock is configured with its true sharing (isolated per channel, or shared) independently of the slot's statement. (a) One slot, channels 1 and 2, statement `isolatedPerRoute`, mock isolated: two parts with simultaneous attacks needing different techniques of one group, then a seek into the middle, a stop and a save and reopen: at every attack the mock's per-channel state equals each part's intent; chase sends per channel; after stop no held switch on either channel; after reopen the same received sequence. (b) Statement `unknown`, mock isolated: the conflict is reported for each overlapping pair and R-66's fallback applies: the sustained part's received events are unchanged. (c) Statement `isolatedPerRoute`, mock shared (the user's statement is wrong): the plan is exactly the one of (a) (Jubelle follows the persisted statement) and the troubleshooting test (R-104) reports the channels as possibly sharing state. (d) A second slot claiming channel 2 is refused with `E-ROUTE-TAKEN`; the document is unchanged. (e) A route-template declaration with author evidence only is offered, not applied; the plan equals (b) until the user accepts it. | R-55, R-58, R-65 to R-68, SPEC-001-R-245, INV-061 |
| T-25 | Drum profile with output map to 6 buses; stems export | channels created on confirmation; stems per channel | R-69, R-70 |
| T-26 | Score kit component not in the library drum map | silent, listed, offered for mapping; no General-MIDI fallback | R-75 |
| T-27 | Dynamic ladder ppp–fff and a hairpin through a CC path with an S-curve | output monotonic, exact on both platforms; switch velocity unaffected | R-36, R-38 |
| T-28 | Determinism: the same score at 1, 4 and 64 workers on Windows and macOS; live versus offline | plans byte-identical in G5 form | R-17, R-19 |
| T-29 | Change library on a slot | music canonically equal; only device events differ | R-05, R-82, INV-01 |
| T-30 | Hostile and malformed profile files (fuzz), over-limit sizes | refused plainly; no crash; nothing stored | R-26, R-108 |
| T-48 | *(0.3, finding 3)* **Profile digest fixtures** (Appendix B) on Windows and macOS: F-PD-1 and F-PD-2 give their stated digests; each F-PD-3 variant canonicalises to F-PD-1's bytes and digest; F-PD-5 and F-PD-6 are refused with the stated codes. Equal-revision conflict: install F-PD-1, then F-PD-4 (same ID and revision, different content): the three choices behave as R-127a states; a project pinned to F-PD-1 keeps it after F-PD-4 is installed, after a copy of an instrument using F-PD-4 is pasted into it (both embedded, each slot keeping its own), and after reopening on a second machine that holds only F-PD-4 | R-24a, R-127a, SPEC-001-R-247 |
| T-31 | **No hard-coding:** a profile for an invented library generated at test time drives every T-01 to T-30 scenario; and a build check confirms no engine source or resource contains library, vendor or host names from a maintained deny-list | all pass with no code change | R-01, R-02 |
| T-32 | Explanation for each reason code | correct sentence, source and values; computed from the plan | R-89, R-90 |
| T-33 | Audition a note mid-phrase | prior state restored after | R-84 |
| T-34 | MIDI Learn with the fake MIDI device, with the mock's event output, and with neither | values learned in the first two; "nothing received" in the third | R-85 |
| T-35 | Targets P-01 to P-06 | met on the reference machines | §8 |
| T-36 | Performance MIDI for this setup | contains the plan's switches and controllers in R-17 order; ordinary modes contain none | R-112, R-113 |
| T-37 | Sampled fall on a profile that declares the pitch shape | no synthetic pitch bend sent | R-32 |
| T-38 | Save and reopen without the plug-in installed, then re-save | instances, states, assignments byte for byte preserved | R-94 |
| T-39 | Automatic drum configuration proposal | proposal by stem category; nothing applied without confirmation | R-76, R-78 |
| T-40 | *(0.2)* Downloads holding a script member, an executable, a plug-in state, an audio file, a reference to a URL, an over-limit profile, a newer major schema | each refused plainly; nothing stored; nothing run | R-124, R-127, INV-11 |
| T-41 | *(0.2)* Load a package for an invented library (two profiles, an ensemble setup, an output map, a drum map) into a big-band score on the mock | one undo step creates instance, slots, routes, embedded profiles, assignments, offered channels and drum mapping; music canonically equal; undo restores the document exactly | R-129, R-05 |
| T-42 | *(0.2)* The same with the plug-in not installed, then with it installed after save and reopen | configuration saved; nothing sent while missing; plays after reopen on the machine with the plug-in | R-129, R-79, R-94 |
| T-43 | *(0.2)* Install revision 2 over a library copy the user edited from revision 1 | "keep mine", "use the new download" and "keep both" each behave as stated; no project changes; a project offered the update keeps its overrides, removed-field overrides listed | R-127, INV-10 |
| T-44 | *(0.2)* Remove an installed profile used by two saved projects | both projects open and play unchanged | R-128, INV-10 |
| T-45 | *(0.2)* A downloaded profile whose author records rules as verified | shown as "verified by the profile's author", labelled as from an unchecked source; the user's own verification status unchanged; not suggested automatically unless R-115 allows | R-108, R-115, R-126 |
| T-46 | *(0.2)* Network monitor during start, open, play, edit, save, import of a local profile file | no network contact unless the user starts a download or update check | R-123 |

### 9.3 Owner checks (with the actual libraries; Appendix A)
- **OC-01** T-01 to T-08 on Straight Ahead Jazz Horns and on Session Horns Pro, with profiles made from authorised documentation or owner testing, then listening (PR-A "listen on both libraries").
- **OC-02** Drum mapping, automatic configuration and multi-output stems on Steven Slate Drums.
- **OC-03** Techniques, legato and repeated notes on Shreddage 3 Stratus.
- **OC-04** Profile matching, missing patches, state restoration and crash recovery with Kontakt 8 and SINE Player as hosts of libraries.
- **OC-05** Each result recorded in Appendix A (R-114).

## 10. Allocation by area (OD-934's sixteen areas and PR-A)
"OR-V" marks areas the 23 Dec request already asked for.

| Area | Model (SPEC-001, ED) | M03 SPEC-010 | M04 SPEC-013 | M09 SPEC-060..063 / SPEC-064 | M10 SPEC-070..073, 076 | M11 SPEC-074, 075 | UI | OR-V |
|---|---|---|---|---|---|---|---|---|
| T-1 automatic and customisable profiles | assignment (ED-04) | embedded profiles R-60 | — | profile format R-23–R-30, matching engine R-78 | — | matching against reported identity R-78, R-115 | M14 SPEC-098 | yes ("configure plugins automatically") |
| T-2 key switches and mapping | override params (ED-02) | — | — | R-06–R-35 (SPEC-062 vocabulary; SPEC-064 mapping) | — | delivery R-29 | M13/M14 | — |
| T-3 independent velocity, dynamics, expression | — | — | — | R-36–R-43 (SPEC-063) | R-42 | note expression R-43 | — | — |
| T-4 CC routing and curves | — | — | — | R-38, R-39 | — | — | M14 | — |
| T-5 playback transposition | ED-12 | saved R-91 | — | R-44 | — | — | M14 | — |
| T-6 attack and latency compensation | — | — | — | R-45, R-46 | R-47, R-48 (graph) | reported latency R-48 | — | yes (performance) |
| T-7 lengths and transitions | — | — | — | R-50–R-54 (SPEC-062) | — | — | — | — |
| T-8 multi-timbral, multiple outputs | ED-04, ED-08 | R-91 | — | R-60–R-68 | R-69 | buses R-69 | M14 | — |
| T-9 drum mapping | SPEC-001-R-025 (exists) | — | — | R-74, R-75, R-77 | stems R-70 | auto-config R-76 | M14 | yes ("drum plugin … automatically configured") |
| T-10 mixer routing, automation, effects | ED-13 | later | — | — | R-71, R-72 | VST3 effects R-71, R-73 | M14 | — |
| T-11 state restoration | ED-09 | R-91, R-93, R-94 | — | — | — | R-92 | — | — |
| T-12 real-time and offline rendering | — | — | — | R-19 | R-95, R-96 | offline mode R-95 | — | yes |
| T-13 CPU and memory | — | — | — | R-97 | R-99 | R-98 | — | **yes** ("as fast as possible, even very demanding plugins") |
| T-14 sandboxing and crash recovery | — | — | — | — | — | R-100–R-102 | — | — |
| T-15 diagnostics | — | — | — | R-89, R-90, R-105 | — | R-103, R-104 | M12 SPEC-123, M14 | — |
| T-16 shareable profiles | — | user library `[confirm]` | — | R-107–R-111 | — | — | M14 | — |
| PR-A 2 performance MIDI | — | — | R-112, R-113 | plan R-16 | — | — | M15 export UI | — |
| Verification | — | — | — | mock R-121 | — | R-114–R-116 | — | — |
| *(0.2)* Downloadable profiles (OD-936) | SPEC-001 v0.6 objects | embedded copies R-60 | — | install, provenance, updates, removal, load R-122–R-129 | — | instances on load R-129 | M14 SPEC-098; hosting M22 SPEC-125 `[owner]` | yes ("configure plugins automatically") |

## 11. Open questions
- **Q-64-01** ~~`[coordinator]` Tempo recording renumbered SPEC-066 (review C-1): confirm.~~ *(0.2, OD-936 item 5)* Confirmed by the coordinator: tempo recording is SPEC-066.
- **Q-64-02** ~~`[owner]` SPEC-001 v0.6 additive changes ED-02, ED-04, ED-08, ED-09, ED-12, before M03's format work.~~ *(0.2, OD-936 item 1)* Approved in principle ("Approve additions (Recommended)"); written as SPEC-001 v0.6 (R-223 to R-236) and SPEC-010 v0.7 (R-123 to R-126, ED-05).
- **Q-64-03** ~~`[owner]` Shared-patch conflict fallback (R-66): keep the sounding note's state (proposed) or switch for the new attack and let the sounding note change.~~ *(0.2, OD-936 item 3)* Owner: "you choose"; the coordinator chose the recommended option: keep the sounding note's state (R-66).
- **Q-64-04** ~~`[owner]` Velocity-selected techniques (R-41): for a newly assigned patch, keep velocity for dynamics and leave those techniques unmapped (proposed), or map them and move dynamics to a controller.~~ *(0.2, OD-936 item 3)* Coordinator's choice (owner: "you choose"): keep velocity for dynamics; those techniques stay unmapped unless the user maps them (R-41).
- **Q-64-05** ~~`[owner]` Performance MIDI for this sound setup (R-113): offered, off by default (proposed).~~ *(0.2, OD-936 item 3)* Coordinator's choice (owner: "you choose"): offered, off by default (R-113).
- **Q-64-06** ~~`[owner]` Automation (R-72): scope and timing (proposed: mixer volume, pan and plug-in parameters, in M14, data per ED-13).~~ *(0.2, OD-936 item 3)* Coordinator's choice (owner: "you choose"): mixer volume, pan and plug-in parameters, in M14, data per ED-13 (R-72).
- **Q-64-07** `[owner]` Licensing review items L-2 to L-6 of the review, including R-80 and R-118; *(0.2, OD-936 item 2)* and, for downloadable profiles, their source, hosting, publisher, catalogue, naming (use of library, vendor and host names) and signing (R-123, R-126, R-130).
- **Q-64-08** `[owner]` How the owner's library tests are run (DN-33 applies: the libraries are on his machine). *(0.2, OD-936 item 4)* Still open: the owner wrote "lets worry about that later"; to be settled before M11.
- **Q-64-09** `[confirm]` SPEC-901-R-59 and SPEC-013-R-127 adopt R-17's phases (ED-03).
- **Q-64-10** `[confirm]` SPEC-062: markings on tie continuations (R-11); the built-in notation-to-technique table (R-08).
- **Q-64-11** `[confirm]` SPEC-074: which public VST3 concepts (event output bus, offline mode, note expression, reported latency, component and controller state) are available as R-29, R-48, R-85, R-91, R-95 assume; verified against the SDK's own documentation when SPEC-074 is written.
- **Q-64-12** `[confirm]` SPEC-900: targets P-01 to P-06 and pre-roll in PB-070/071.

## 12. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 30 Dec 2026 | A-ARTMAP-001 (ENV-A) | First draft from OD-933 and OD-934 (the OD-934 widening received during the session); status Draft, owner-requested. |
| 0.2 | 30 Dec 2026 | A-ARTMAP-002 (ENV-A) | Applies OD-936. **Item 2:** new §5.26 **R-122** (no third-party plug-ins or content shipped), **R-123** (downloadable profile files and packages; offline; source, hosting, catalogue and naming `[owner]`), **R-124** (data only: no samples, audio, states, licence data, scripts or executable code), **R-125** (install), **R-126** (provenance and trust), **R-127** (versioning, updates, conflicts with user edits), **R-128** (removal), **R-129** (loading a profile or package configures the score to use its plug-in, one undo step), **R-130** (publisher-prepared profiles follow the same verification rules); R-118 **stands** (note added); R-02 wording ("downloaded"); new INV-10, INV-11; operations rows; tests T-40 to T-46; §0, §1.1, §1.2, §2, §10 rows; inventory PLY-178. **Item 1:** data homes now cited as SPEC-001 v0.6 and SPEC-010 v0.7 in R-15, R-44, R-60, R-61, R-64, R-69, R-75, R-91. **Item 3:** Q-64-03 (R-66), Q-64-04 (R-41), Q-64-05 (R-113), Q-64-06 (R-72) answered with the recommended options. **Item 5:** Q-64-01 confirmed (SPEC-066). Q-64-02 answered; Q-64-07 widened to downloads; **Q-64-08 left open** (item 4). Old wording struck through, not deleted. |

---

## Appendix A: compatibility matrix (priority targets, OR-T)
Every cell starts **unverified**. A cell changes only by R-114 (method, date, library and plug-in versions). The host each library runs in is recorded from the owner's setup; it is not assumed here. "Host" rows (Kontakt 8, SINE Player) are tested as hosts of libraries; the library rows are tested inside whichever host the owner uses `[owner]`.

| Target | Loads and restores state | Profile matching / patch confirmation | Key switches and techniques | Independent dynamics and expression | CC routing and curves | Playback transposition | Attack and latency compensation | Lengths and legato | Multi-timbral / shared-route | Multiple outputs | Drum map | Offline render | Crash recovery | Diagnostics |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kontakt 8 (host) | unverified | unverified | n/a (per library) | n/a | unverified | n/a | unverified | n/a | unverified | unverified | n/a | unverified | unverified | unverified |
| Straight Ahead Jazz Horns | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | n/a | unverified | unverified | unverified |
| Session Horns Pro | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | n/a | unverified | unverified | unverified |
| Steven Slate Drums | unverified | unverified | unverified | unverified | unverified | unverified | unverified | n/a | unverified | unverified | unverified | unverified | unverified | unverified |
| Shreddage 3 Stratus | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | n/a | unverified | unverified | unverified |
| SINE Player (host) | unverified | unverified | n/a (per library) | n/a | unverified | n/a | unverified | n/a | unverified | unverified | n/a | unverified | unverified | unverified |

"n/a" marks only areas that do not apply to the row's role as stated by the owner (a host's techniques are its libraries'; drum maps apply to drum libraries); if a row's role turns out otherwise, the cell becomes "unverified".

## Appendix B: profile digest fixtures *(0.3; review SPEC-REVIEW-GPT-001 finding 3)*
These fixtures test only R-24a's canonical form and digest, and R-127a's equal-revision handling. Their member names (`name`, `profileUuid`, `revision`, `rules`, `leadMs`, `switchNote`, `technique`, `trigger`, `schema`, `xFutureHint`) are fixture data, not the profile schema, which §5.4 and SPEC-064's later schema appendix fix; the procedure of R-24a does not depend on member meaning. Each canonical fixture is one line of UTF-8 text followed by exactly one line feed (0x0A); the byte counts include it. The digests were computed over exactly these bytes.

| Fixture | Bytes (canonical form, or input) | Expected |
|---|---|---|
| **F-PD-1** | `{"name":"Fixture horn","profileUuid":"6f1c2a8e-3b4d-4e5f-9a0b-1c2d3e4f5a6b","revision":3,"rules":[{"leadMs":30,"switchNote":24,"technique":"brass.fall.long.smooth","trigger":"latched"}],"schema":"1.0"}` + LF (202 bytes) | canonical; digest `sha256:0a327a286b6b8bcf50c71565466f1cf1111ea4cae7375c4c7c7aba47cd809a76` |
| **F-PD-2** (unknown optional member) | `{"name":"Fixture horn","profileUuid":"6f1c2a8e-3b4d-4e5f-9a0b-1c2d3e4f5a6b","revision":3,"rules":[{"leadMs":30,"switchNote":24,"technique":"brass.fall.long.smooth","trigger":"latched"}],"schema":"1.1","xFutureHint":{"a":"x","b":1.25}}` + LF (235 bytes) | canonical; digest `sha256:3420511749e0afe6b22eb812a710b4fd5721a0980989b36bdf9923ceb167c17a`; a reader that knows only schema 1.0 keeps `xFutureHint` and every byte, and reports this digest |
| **F-PD-3a** | F-PD-1's value pretty-printed with two-space indentation, CR LF line ends, members of every object in reverse code-point order, no final line feed | canonicalises to F-PD-1's bytes; same digest |
| **F-PD-3b** | F-PD-1 with `"leadMs":30.0` and `"switchNote":2.4e1` | canonicalises to F-PD-1's bytes; same digest |
| **F-PD-3c** | F-PD-1 with `"technique":"\u0062rass.fall.long.smooth"` and no final line feed, preceded by a byte-order mark | canonicalises to F-PD-1's bytes; same digest |
| **F-PD-4** (equal revision, different content) | F-PD-1 with `"switchNote":26` + LF (202 bytes) | canonical; digest `sha256:4151c5c3672472367655208ebc4c64218cecc856ff8622eca51f05d4bade5b70`; same profile ID and revision as F-PD-1 |
| **F-PD-5** | F-PD-1 with a top-level member `"digest":"sha256:0a32…"` | refused, `profile-has-digest-member` |
| **F-PD-6** | F-PD-1 with `"leadMs":30.1234567` | refused, `profile-number-out-of-range` (seven fractional digits) |

The fixtures are stored as files under the implementation repository's test data by the M03 format-writer task, byte for byte as above, and are run on Windows and macOS (T-48; SPEC-010 T-73).
