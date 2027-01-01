# Jubelle Next: Feature Inventory

**Status:** Draft 1, session A1b (fresh specification agent), 1 Dec 2026. Not reviewed by another agent. Not approved by the owner.
**Supersedes:** `sessions/2026-12-01-A1-draft0-FEATURE_INVENTORY.md` (draft 0, written without the screened inputs). IDs from draft 0 are kept where the item matches; see "ID history" below.
**Companion:** `BACKLOG_CURRENT_JUBELLE.md` (known issues of the current Jubelle, each tied to the `BUG-` and feature IDs here).
**Changes (OD-933):** 30 Dec 2026, session A-ARTMAP-001 (fresh specification agent): the owner-requested articulation-to-key-switch playback (OD-933) and third-party instrument integration (OD-934) added as PLY-147 to PLY-177 (category 5), with the 23 Dec VST3 request (PLY-169, PLY-170); PLY-022, PLY-094, PLY-098 and PLY-122 updated; source keys OR-A, OR-T, OR-V; summary counts updated. Specified in `specs/SPEC-064-articulation-playback-mapping.md`. Every changed row is marked `(OD-933)`.
**Changes (OD-936):** 30 Dec 2026, session A-ARTMAP-002 (fresh specification agent): the owner's decisions on SPEC-064 v0.1 recorded: PLY-178 (downloadable instrument profiles that configure the score; Jubelle ships no third-party plug-ins or content) added; the `[owner-decision]` flags of PLY-152, PLY-153, PLY-156, PLY-157, PLY-158, PLY-163 and PLY-174 marked decided; PLY-167, PLY-173 and PLY-177 notes updated; source key `OD-936`; summary counts updated. Every changed row is marked `(OD-936)`.
**Changes (OD-937):** 30 Dec 2026, session A-FBG-001 (fresh specification agent): the owner-approved mixer feedback prevention (OD-937) added as PLY-179 to PLY-183 (category 5); PLY-004 and PLY-028 notes; source keys `OR-F`, `AP-F`; summary counts updated. Specified in `specs/SPEC-077-mixer-routing-and-feedback-prevention.md`. Every changed row is marked `(OD-937)`.
**Changes (OD-942):** 30 Dec 2026, session A-TITLE-001 (fresh specification agent): the owner-requested imported title page (OD-942) added as ENG-115 to ENG-122 and FIL-054 to FIL-056 (category 5); source key `OR-TP`; summary counts updated. Reviewed in `reviews/TITLE-001-review.md`; storage in SPEC-010 §5.13.5. Every changed row is marked `(OD-942)`.
**Changes (A-PLAY-001):** 31 Dec 2026, session A-PLAY-001 (fresh specification agent): notes of PLY-003, PLY-011, PLY-017, PLY-030, PLY-033, PLY-035, PLY-051, PLY-069, PLY-114, PLY-143 and FIL-044 now cite `specs/SPEC-060-performance-model-and-repeats.md` and `specs/SPEC-070-audio-engine-and-real-time-rules.md` (both Draft). No item, category, status or count changed.

## Purpose and rules
This is the complete functionality checklist for Jubelle Next. The owner does not want any feature forgotten (BR §3, §11.6). Every specification declares which IDs it covers (`specs/SPEC-000-process.md` §2), so every item here must eventually be claimed by a specification and a milestone.

- An item states **what** the product must do. It never says how current Jubelle implements anything (clean room). Statements about current Jubelle are black-box observations reported in the screened inputs.
- The owner's own words (`inputs/user/`) take priority over the screened material, and the screened material over the professional baseline.
- An item in category 1 or 2 is **still a requirement on Jubelle Next**. The category records where current Jubelle stands, which tells us what must not be lost.
- Items marked `(added: professional baseline)` come from general, black-box knowledge of what professional notation software offers. They are **not owner requirements** until the owner accepts them (open decision OD-01).
- `[confirm]` = requirement or status not fully recoverable from the inputs; must be confirmed (by the owner, or by black-box observation of current Jubelle). `[owner-decision]` = an open choice only the owner can make. `decided (owner): …` = an owner decision already recorded in the inputs; it is cited, not re-asked.
- Target milestones are placeholders (`M?`) until the architecture and roadmap session (A2) assigns them.

### Source keys
| Key | Source |
|---|---|
| `BR §n` | `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` (owner, 1 Dec), section n |
| `OM hh:mm` | `inputs/user/2026-12-01 Owner messages (verbatim).md`, message time |
| `REQ <heading>` | `inputs/user/2026-11-14 Requirements (authoritative).md` (owner, verbatim). Headings used: Perf (Performance, stability, and reliability), Condensing, Engraving (Custom engraving controls), Courtesy, Chord ID, ArtPlay (Advanced articulation playback), Swing, SwingMark (Automatic swing marking), §5 Repeats, §6 Stems, Video, Timeline, Proj §1–§3 (Project Organization), §4 New Score, Linked (Defined Linked Musical Passages), §10 Platforms |
| `FB X` | `inputs/screened/feature-brief.md`, section letter X (A–AD). The brief's own sub-sources (OR, DA, RC2, CB1, …) are given there |
| `BBH §n` | `inputs/screened/big-band-harmony-requirements.md`, section n (1, 2.1–2.11) |
| `CR <section>` | `inputs/screened/condensing-requirements.md`: Goals, Current (Current Jubelle), Groups, Textures (Phrases and textures), Markings, Accidentals, Options, Labels, Layout (Layout interaction), Editing, Parts (Parts, playback, export), Tests (Test obligations), Later |
| `DEC DN-nn`, `D-nnn` | `DECISIONS.md` (coordinator's register: DN = awaiting the owner; D = coordinator decisions within the owner's authorisation). Not owner decisions unless stated |
| `LR-nn` | `LEGAL_RISKS.md` |
| `PD` | the owner's project description (offline, reliable, crash-safe, realistic playback), as quoted in the 1 Dec brief's context |
| `OR-A` | `inputs/user/2026-12-30 Owner request - Articulation keyswitch mapping.md` (owner, 30 Dec; OD-933): `OM n` = point n of his message, `PR n` = item n of his proposal, `PR tests` = its acceptance table (OD-933) |
| `OR-T` | `inputs/user/2026-12-30 Owner request - Third-party instrument integration.md` (owner, 30 Dec; OD-934): `T-n` = the n-th of his sixteen areas (OD-933) |
| `OR-V` | `inputs/user/2026-12-23 Owner request - VST3 performance and automatic plug-in configuration.md` (owner, 23 Dec) (OD-933) |
| `OD-936` | `DECISIONS.md` OD-936: the owner's answers of 30 Dec on SPEC-064 v0.1 and `architecture/ARTMAP-EARLY-DECISIONS.md`, `item n` = its numbered item (OD-936) |
| `OR-F` | `inputs/user/2026-12-30 Owner request - Mixer feedback prevention.md` (owner, 30 Dec; OD-937): `n` = the n-th point of his "The system should" list; `scope` = his list of node kinds (OD-937) |
| `AP-F` | `inputs/astra/feedback-guard/Jubelle-Feedback-Guard.md` and its mockup (Astra's proposal approved by the owner, OD-935, OD-937): `¶n` = its n-th paragraph, `case n` = its n-th acceptance case (OD-937) |
| `OR-TP` | `inputs/user/2026-12-30 Owner request - Imported title page.md` (owner, 30 Dec; OD-942): `1` = his first message ("add a custom title page"), `2` = his answer ("import a title page, and that replaces the one in the score") (OD-942) |

### Status vocabulary (current Jubelle, as reported)
| Status | Meaning |
|---|---|
| `Impl-OV` | implemented; the owner verified it hands-on |
| `Impl-OU` | implemented; the owner has not tested it |
| `Impl` | implemented; whether the owner tested it is not stated |
| `Impl?` | the inputs imply it exists but do not say so directly |
| `Inherited?` | very probably present because current Jubelle is built on a base notation program, but not itemised in the inputs; black-box knowledge, needs confirmation by observation |
| `Partial` | partly built |
| `Defective` | exists, but the owner reported it broken |
| `Not impl` | required or approved, not built |
| `Planned` | approved or proposed for later; not built |
| `Limited` | limited by a third party |
| `Delivered (legacy)` | delivered for current Jubelle as a one-off (not a product feature) |
| `New` | not in current Jubelle; new for Jubelle Next |
| `Rule` | a constraint or process requirement, not a user feature |

### Area codes
NOT music notation and editing · ENG engraving and layout · PLY playback and audio · FIL file handling · APP application experience · WFP workflow profiles · ARR arranging tools (Big Band Harmony, chord identification, linked passages) · CND presentation and condensing · COM commercial infrastructure · BUG known bugs.

### ID history (changes from draft 0)
IDs are never reused. An item may change category without changing its ID.

| Draft-0 ID | What happened |
|---|---|
| NOT-001, NOT-014, NOT-030 to NOT-035 | Kept, but listed under **ARR** (arranging tools), which did not exist in draft 0. The `NOT-` prefix is kept for stability. |
| ENG-017, ENG-018, ENG-019 | Kept, but listed under **CND** (condensing). |
| ENG-022 | Kept; meaning corrected. Draft 0 guessed "score and parts designed together"; the inputs show G3 is the **joint layout system** (collision avoidance + engraving rules + magnetic layout). |
| FIL-002 | **Retired**: merged into APP-016 (Big Band template). |
| FIL-019 | Narrowed to Opus: Ogg Vorbis export already exists (FIL-001). |
| FIL-024 | Now "saving never corrupts the last good version" (exists in current Jubelle). |
| FIL-028 | Now the import report (exists in current Jubelle). |
| APP-050 | Now the Proofread feature (exists in current Jubelle). |
| PLY-018 | Kept as audio synchronisation (score with an audio track), category 5. |
| PLY-024 | Now the owner's swing-feel set (FB AB), category 2. |
| WFP-007, WFP-008 | WFP-008 (user-created profiles) moved to category 3: the owner's RC2 notes say "custom user profiles come later". |
| NOT-002 to NOT-028, ENG-002 to ENG-016, PLY-003 to PLY-017, others | Moved from "not yet screened" (category 3) to category 1 where the inputs show, or strongly imply, that current Jubelle has them. |
| BUG-001 to BUG-010 | Kept. BUG-006 to BUG-010 were placeholders and now point to the specific bugs BUG-011 to BUG-038. |

## Summary: item counts by category and area
Counts are by the group an item is listed in (ARR and CND include the kept `NOT-`/`ENG-` IDs). Generated from the tables below.

| Area | 1 Available | 2 Partial / needs improvement | 3 Previously planned | 4 Known bugs | 5 New | Total |
|---|---|---|---|---|---|---|
| Music notation and editing (NOT) | 61 | 3 | 0 | 0 | 7 | 71 |
| Engraving and layout (ENG) | 69 | 26 | 2 | 0 | 18 (OD-942) | 115 (OD-942) |
| Playback and audio (PLY) | 54 | 43 | 29 | 0 | 51 (OD-937) | 177 (OD-933, OD-936, OD-937) |
| File handling (FIL) | 23 | 11 | 3 | 0 | 14 (OD-942) | 51 (OD-942) |
| Application experience (APP) | 69 | 30 | 25 | 0 | 15 | 139 |
| Workflow profiles (WFP) | 10 | 1 | 1 | 0 | 4 | 16 |
| Arranging tools (ARR) | 75 | 4 | 7 | 0 | 2 | 88 |
| Presentation and condensing (CND) | 3 | 0 | 69 | 0 | 1 | 73 |
| Commercial infrastructure (COM) | 17 | 1 | 9 | 0 | 24 | 51 |
| Known bugs (BUG) | 0 | 0 | 0 | 38 | 0 | 38 |
| **Total** | **381** | **119** | **145** | **38** | ~~125~~ **136** (OD-937, OD-942) | ~~808~~ **819** (OD-933, OD-936, OD-937, OD-942) |

Items carrying `[confirm]`: ~~199~~ 200 *(OD-942: ENG-117)*. Items carrying `[owner-decision]`: ~~57~~ ~~51~~ ~~53~~ 57 *(OD-936: 7 decided, 1 added; OD-937: 2 added, PLY-181, PLY-182; OD-942: 4 added, ENG-115, ENG-116, ENG-119, ENG-121)*. Items marked `(added: professional baseline)`: 73. *(OD-933: 31 PLY rows added, 9 of them `[owner-decision]`; PLY-022 is now owner-requested.)*

---

## Category 1: Available in current Jubelle
Everything here must exist in Jubelle Next, re-specified and re-implemented independently. Items marked `Inherited?` come from the base program on which current Jubelle is built; the inputs mention or depend on them, but no input itemises them.

### Music notation and editing (NOT)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| NOT-002 | Note entry by mouse, computer keyboard and MIDI keyboard, with note-input preferences | Inherited? | BR §3; FB P | M? | [confirm] |
| NOT-003 | Note editing: change pitch and duration, insert, delete, move notes between voices | Inherited? | BR §3 | M? | [confirm] |
| NOT-004 | All standard durations (at least whole to 64th), dotted and double-dotted notes and rests | Inherited? | BR §3; FB P | M? | [confirm] shortest duration |
| NOT-005 | Ties, including across barlines and systems | Inherited? | BR §3; FB AB | M? | [confirm] |
| NOT-006 | Tuplets (triplets and others, nested) | Inherited? | BR §3; CR Textures | M? | [confirm] nesting |
| NOT-007 | Beaming by beat and metre, with manual override (break and join beams) | Inherited? | BR §3; FB P; FB S | M? | [confirm] |
| NOT-008 | Articulations: staccato, staccatissimo, tenuto, accent, marcato (rooftop accent) and others | Inherited? | BR §3; FB AB | M? | [confirm] |
| NOT-009 | Clefs and clef changes, with courtesy clefs | Inherited? | BR §3; FB S | M? | [confirm] |
| NOT-010 | Key signatures and key changes; initial key chosen in New Score | Inherited? | BR §3; REQ §4 New Score | M? | [confirm] |
| NOT-011 | Time signatures and changes; initial time signature chosen in New Score | Inherited? | BR §3; REQ §4 New Score | M? | [confirm] |
| NOT-047 | Pickup (anacrusis) measure created from New Score; irregular measures | Inherited? | REQ §4 New Score | M? | [confirm] |
| NOT-012 | Transpose a selection or the score; written-pitch and concert-pitch display | Inherited? | BR §3; FB T; FB R | M? | [confirm] |
| NOT-020 | Transposing instruments, including E♭, B♭ and octave-transposing (guitar, bass) | Inherited? | BR §3; FB X | M? | [confirm] |
| NOT-019 | Instrument changes on a staff (doublings, e.g. Alto Sax ↔ Flute) | Inherited? | BR §3; FB R | M? | [confirm] |
| NOT-013 | Chord symbols: entry, display, transposition with the instrument | Inherited? | BR §3; BBH §2.11 | M? | [confirm] |
| NOT-079 | Realise chord symbols (write chord symbols out as notes) | Inherited? | FB T | M? | [confirm] |
| NOT-015 | Lyrics: verses, hyphens, extenders, melismas; Copy lyrics command | Inherited? | BR §3; FB T | M? | [confirm] |
| NOT-016 | Text: staff, system, tempo, rehearsal marks, frame text (title, subtitle, composer, lyricist, part name), free text, images | Inherited? | BR §3; FB Z | M? | [confirm] |
| NOT-017 | Dynamics (ppp–fff and others) and hairpins | Inherited? | BR §3; FB C | M? | [confirm] |
| NOT-018 | Expression and playing-technique text (e.g. "mute") | Inherited? | BR §3; CR Markings | M? | [confirm] |
| NOT-021 | Multiple voices per staff; Voices command (exchange, move) | Inherited? | BR §3; FB T | M? | [confirm] |
| NOT-022 | Repeats, voltas, D.C., D.S., Segno, Coda, To Coda, Fine | Inherited? | BR §3; REQ Video; FB Y | M? | [confirm] |
| NOT-080 | Unroll repeats (write repeated sections out) | Inherited? | FB T | M? | [confirm] |
| NOT-023 | Multimeasure rests | Inherited? | BR §3; FB S | M? | [confirm] |
| NOT-024 | Drum-kit notation on a five-line staff with a drum-kit map; unpitched percussion staves | Inherited? | BR §3; FB X; REQ §6 Stems | M? | [confirm] |
| NOT-025 | Guitar notation, tablature (guitar + tab, tab only) and chord diagrams | Inherited? | BR §3; FB X | M? | [confirm] chord diagrams |
| NOT-044 | Slash notation: Fill with slashes, rhythmic slashes | Inherited? | FB T; FB X | M? | [confirm] |
| NOT-048 | Explode and Implode (split chords across staves; combine staves) | Inherited? | FB T | M? | [confirm] |
| NOT-062 | Regroup rhythms (re-notate durations by metre) | Inherited? | FB T | M? | [confirm] |
| NOT-056 | Enharmonic respelling | Inherited? | FB T; FB S | M? | [confirm] |
| NOT-065 | Measures: insert, append, delete; Remove empty trailing measures | Inherited? | FB T | M? | [confirm] |
| NOT-066 | Rehearsal marks, with Resequence rehearsal marks | Inherited? | FB T; FB S | M? | [confirm] |
| NOT-026 | Orchestral, jazz and contemporary notation in general | Inherited? | BR §3 | M? | [confirm] scope |
| NOT-027 | Palettes of notation symbols; custom palette items | Inherited? | BR §3; FB C | M? | [confirm] |
| NOT-028 | Selection (single, range, list), copy, paste, undo, redo | Inherited? | BR §3; BR §7 | M? | [confirm] |
| NOT-050 | Add, remove and reorder instruments; staff visibility | Inherited? | REQ §4 New Score | M? | [confirm] (added: professional baseline) |
| NOT-039 | Jazz articulation symbols: falls, doits, scoops, plops, lifts/rips, smears, bends, flips, valve trills; glissandos | Impl | FB C; FB T | M? | |
| NOT-036 | Grace notes (before and after) | Inherited? | BBH §1 | M? | [confirm] (added: professional baseline) |
| NOT-037 | Ornaments and trills, with trill lines | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-038 | Tremolos (single- and two-note) | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-040 | Fermatas, breath marks, caesuras | Inherited? | BBH §1 | M? | [confirm] (added: professional baseline) |
| NOT-041 | Ottava lines and pedal markings | Inherited? | CR Markings; BBH §1 | M? | [confirm] (added: professional baseline) |
| NOT-042 | Cross-staff notes and beams | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-043 | Cue notes | Inherited? | FB S; CR Markings | M? | [confirm] (added: professional baseline) |
| NOT-073 | Ossia staves | Inherited? | FB K; FB S | M? | [confirm] |
| NOT-045 | Figured bass and Roman-numeral analysis | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-046 | Fingering, string numbers, bowing marks | Inherited? | BBH §1 | M? | [confirm] (added: professional baseline) |
| NOT-051 | Microtonal accidentals | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-053 | Custom staff types (line count, notehead sets, percussion maps) | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-054 | Arpeggios | Inherited? | — | M? | [confirm] (added: professional baseline) |
| NOT-055 | Chord-symbol styles (incl. handwritten-style chord symbols) | Inherited? | FB X | M? | [confirm] (added: professional baseline) |
| NOT-029 | Courtesy accidentals built into the notation engine (no plug-in), with an on/off option | Impl-OU | REQ Courtesy; FB F; FB R | M? | |
| NOT-058 | Courtesy-accidental presets Off / Standard / Thorough | Impl | FB R; FB Y | M? | |
| NOT-059 | Customisable courtesy-accidental rules, each with a small live example | Impl | REQ Courtesy; FB F; FB Y | M? | |
| NOT-060 | Courtesy accidentals update automatically when notes are edited | Impl? | REQ Courtesy | M? | [confirm] |
| NOT-061 | Courtesy accidentals score on/off toggle in a menu | Impl | FB R; FB T; FB Y | M? | |
| NOT-049 | Find and Select… dialog (e.g. every staccato eighth in one instrument) | Impl | FB Q; FB W | M? | |
| NOT-067 | Find and Select criteria: element type, instrument, staff, voice, pitch range (written or sounding), duration range, articulation or marking type, measure range or current selection | Impl? | FB W | M? | [confirm] which criteria were built |
| NOT-068 | Find and Select: combined criteria, live match count before selecting, saved filters (in user settings, not the score), quick entries in the right-click Select menu | Impl? | FB W | M? | [confirm] |
| NOT-069 | Select similar (whole score, same staff, in range); select by type, staff, measure, beat, system; notes by pitch, notehead, type, duration, string, beat, measure, staff, voice; add, replace, subtract, within selection | Inherited? | FB W | M? | [confirm] black-box baseline |
| NOT-070 | Selection filter (which voices and element types a range selection includes) | Inherited? | FB W | M? | [confirm] |

### Engraving and layout (ENG)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ENG-002 | Automatic engraving of all notation | Inherited? | BR §1; BR §3 | M? | [confirm] |
| ENG-003 | Page and system layout: system and page breaks, keep-together marks, system locks, per-bar widths, staff spacers, measures per system | Inherited? | BR §3; FB Z; FB T | M? | [confirm] |
| ENG-004 | Staff and system distances: within an instrument, within a section, between sections, between systems; first-system indent | Inherited? | BR §3; FB X | M? | [confirm] |
| ENG-005 | Improved collision avoidance, using exact outlines, between items of different kinds | Impl | REQ Engraving; FB R; FB AA | M? | |
| ENG-022 | Joint layout system: collision avoidance, rule-based engraving overrides and magnetic layout as one rule set with no conflicting logic | Impl-OU | FB AA; FB V | M? | decided (owner): G3 approved 15 Nov |
| ENG-042 | Engraving-rule scope: whole score, one instrument, or one family (woodwind, brass, strings, voices, keyboards…) | Impl? | FB AA | M? | |
| ENG-043 | Engraving rules can control: placement above/below; minimum distances; shape (slur and tie height and curvature limits, stem direction in beamed groups); beams (across rests, flat for repeated notes); spacing (extra space below a staff with lyrics, minimum gap) | Impl? | REQ Engraving; FB AA | M? | |
| ENG-044 | Engraving-rule presets: Standard, Jazz big band, Choral, Orchestral | Impl? | FB AA | M? | |
| ENG-023 | Engraving presets: save and reuse the user's own | Impl | REQ Engraving; FB R; FB AA | M? | |
| ENG-045 | Rules saved with the score only when changed; rule changes undoable | Impl? | FB AA | M? | |
| ENG-046 | Collision pairs handled: dynamics vs lyrics, articulations vs slurs and ties, text vs hairpins, rehearsal marks vs tempo and system text, tuplet numbers vs slurs, condensing labels vs text | Impl? | FB AA | M? | |
| ENG-047 | Collision priority (the more important item stays): notes > articulations > slurs and ties > dynamics and hairpins > lyrics > text > rehearsal marks and tempo | Impl? | FB AA | M? | |
| ENG-048 | Moving item tries a small vertical move, then a limited sideways move, then a further vertical push | Impl? | FB AA | M? | |
| ENG-049 | Magnetic rows: items of one kind line up across a system (dynamics with hairpins, expressions, lyric lines, rehearsal marks with tempo); leave a row only to avoid a collision, return when possible | Impl | FB Q; FB W; FB AA | M? | |
| ENG-050 | Sideways nudging of text-like items (dynamics, expressions, staff text, chord symbols): default ½ space, maximum 2 spaces; a dynamic never leaves its note's beat | Impl? | FB AA | M? | |
| ENG-051 | Layout steadiness: positions computed from defaults each time (no creep); only affected systems move; small hysteresis while editing; laying out twice changes nothing | Impl? | FB W; FB AA | M? | |
| ENG-052 | Manual overrides always win: a dragged item, or one with automatic placement off, never moves and becomes an obstacle; a "keep my position" lock survives layout resets | Impl? | FB W; FB AA | M? | |
| ENG-053 | Magnetic layout defaults: on for new scores, off for existing scores; with everything off, layout is the unmodified default | Impl? | FB AA; FB W | M? | decided (owner): G3, 15 Nov. [confirm] FB W (14 Nov) said "off by default at first"; G3 is later and is taken as current |
| ENG-054 | One style page: magnetic layout on/off (and each behaviour), sideways limit, collision avoidance on/off, editable rule list with presets | Impl? | FB AA | M? | |
| ENG-055 | Layout interactions: condensed staves take part like ordinary staves; linked-passage markers don't; title-page items keep fixed positions; courtesy-accidental parentheses are part of note outlines | Impl? | FB AA | M? | |
| ENG-056 | Further magnetic behaviours: tempo, rehearsal and system text stack consistently; consistent lyric line spacing across systems; articulations inside/outside slurs by rule; items already clear of collisions don't move | Impl? | FB W | M? | [confirm] |
| ENG-057 | Detailed control of note spacing, measure spacing and element positioning | Impl | REQ Engraving; FB R | M? | |
| ENG-006 | Beam placement (slopes, positions) | Inherited? | BR §3 | M? | [confirm] |
| ENG-007 | Slur and tie placement | Inherited? | BR §3 | M? | [confirm] |
| ENG-008 | Articulation placement | Inherited? | BR §3 | M? | [confirm] |
| ENG-009 | Text and symbol positioning | Inherited? | BR §3 | M? | [confirm] |
| ENG-010 | Manual layout adjustments: drag, offsets, automatic placement off | Inherited? | BR §3; FB AA | M? | [confirm] |
| ENG-011 | Page sizes: Letter, 9×12, 11×17 portrait and landscape, A4, B4, A3, custom sizes | Impl | BR §3; FB A; FB X | M? | |
| ENG-012 | 11 × 17 in landscape page format | Impl | BR §5; FB A | M? | |
| ENG-058 | Page classes: US or A sizes by user preference (Letter → A4, 9×12 → B4, 11×17 → A3); all other sizes still available | Impl | FB A; FB X | M? | |
| ENG-059 | Page size by ensemble: Letter (general, choral, solo, lead sheet, Jazz Combo, popular); 9×12 (chamber, string orchestra); 11×17 portrait (bands, orchestras); 11×17 landscape (big-band family) | Impl | FB A | M? | decided (owner): T6 |
| ENG-082 | House styles, one per ensemble type (orchestral; concert and brass band; big band; small jazz and lead sheet; choral; chamber; solo and keyboard; guitar and tablature; marching and percussion; popular), each setting page, staff size, distances, indent, names, brackets, text styles, fonts, spacing, multimeasure rests, part defaults | Impl? | FB A; FB X | M? | [confirm] |
| ENG-013 | Part extraction and linked parts | Inherited? | BR §3; REQ §6 Stems | M? | [confirm] |
| ENG-035 | Part-specific layout and formatting independent of the score | Inherited? | FB Z | M? | [confirm] |
| ENG-014 | Apply Part Layout…: copy one part's layout to other parts | Impl | FB Z; FB AB; FB S | M? | owner had not reported on it |
| ENG-060 | Apply Part Layout dialog: choose the source (preset when opened from a part); tick destinations with Select all / Clear; nothing ticked at first | Impl | FB Z; FB AB | M? | decided (owner): 14 Nov |
| ENG-061 | Apply Part Layout copies: system and page breaks, keep-together marks, system locks, per-bar widths, staff spacers (skipped where staff counts differ), page and spacing settings | Impl | FB Z | M? | |
| ENG-062 | Apply Part Layout never copies notes, markings, text, chord symbols, repeats, tempo, instruments, names or individual element positions | Impl | FB Z | M? | |
| ENG-063 | Apply Part Layout replaces the destination's layout items (no mixing); section breaks left alone | Impl | FB Z; FB AB | M? | decided (owner): replace, not mix |
| ENG-064 | Apply Part Layout copies page and spacing settings by default (left untouched when off) | Impl | FB AB | M? | decided (owner) |
| ENG-065 | Breaks inside multimeasure rests copied by default, with a warning and a "Skip breaks that fall inside this part's multimeasure rests" option | Impl | FB Z; FB AB | M? | decided (owner) |
| ENG-066 | Before applying, each part shows ✓ Matches or ⚠ Partly, with plain sentences per issue | Impl | FB Z | M? | |
| ENG-067 | Apply Part Layout: one undo step, per-part report, one-off copy (no ongoing sync), whole part only | Impl | FB Z; FB AB | M? | decided (owner): whole part only (bar range later, ENG-107) |
| ENG-020 | Title-page alignment | Impl-OV | FB Z; FB R | M? | decided (owner): "keep as is" after hands-on pass |
| ENG-068 | Align left / centre / right, top / centre / bottom, centre on both axes; distribute horizontally and vertically (3+ items, outer items stay) | Impl-OV | FB Z | M? | |
| ENG-069 | Align to Page / Margins (default) / Each other (2+ items); several items move as a group and the command name says so | Impl-OV | FB Z | M? | |
| ENG-070 | Alignment commands in a Format › Align submenu, the right-click menu and a Properties button row with tooltips; assignable shortcuts | Impl-OV | FB Z | M? | |
| ENG-071 | Alignable: frame text, images, free text (horizontal only); never moved: notes, rests, staves, bars, systems, frames, each refusal with a plain reason; music-attached items centre horizontally only | Impl-OV | FB Z | M? | |
| ENG-072 | Items on different pages aligned page by page; a move that pushes text outside its frame happens with a warning; frame text centred to the margins becomes centre-aligned | Impl-OV | FB Z | M? | |
| ENG-073 | Alignment guarantees: positions only (no size, font or aspect change); one undo step; a part's title page separate from the score's; verified to a fraction of a millimetre on odd and even pages | Impl-OV | FB Z | M? | |
| ENG-074 | Page turns… (Format menu): page-turn optimisation for parts with long rests | Impl | FB Q; FB R; FB V; FB W | M? | |
| ENG-075 | Page turns: Preview, then apply to this part or all parts; user's own page breaks kept as fixed; "Remove Jubelle's turns"; one undo | Impl | FB Q; FB R; FB W | M? | |
| ENG-076 | Page-turn analysis: find turn boundaries (after odd pages in two-sided layout, or every page); score candidates by rest length before and after, phrase ends, note density and difficulty, page fullness; fit bars to pages without changing the music | Impl? | FB W | M? | [confirm] |
| ENG-077 | Page-turn review dialog with reasons and a preview per part; honest warning when there is no good turn | Impl? | FB W | M? | [confirm] |
| ENG-016 | Music fonts and SMuFL symbols | Impl | BR §3; FB B; FB X | M? | |
| ENG-106 | Music fonts in current Jubelle: Leland (default), Bravura, Petaluma, MuseJazz, Finale Maestro, Finale Broadway, Gootville, MScore/Emmentaler, Sebastian, Eugene, Leipzig | Impl | FB B; FB X | M? | [confirm] licence of each before Jubelle Next bundles it (LR-07); default font is DN-07 |
| ENG-078 | Music font is a style setting, changeable at any time without rebuilding the score; switching back restores the original look | Impl | FB B; FB X | M? | |
| ENG-033 | "Jazz handwritten look" vs "Standard engraved look": music font, matching text font and chord-symbol style set together | Impl | FB B; FB X; FB T | M? | |
| ENG-079 | Bundled extra fonts Sebastian, Eugene, Leipzig (SIL OFL), after a coverage test | Impl | FB B | M? | |
| ENG-080 | Font chooser showing samples | Impl | FB B | M? | |
| ENG-081 | Finale fonts are not bundled; Jubelle uses them if the user installed them | Impl | FB B | M? | |
| ENG-026 | Brackets, braces and barline grouping by section | Inherited? | FB X | M? | [confirm] (added: professional baseline) |
| ENG-027 | Instrument names: long on the first system, short afterwards | Inherited? | FB X; FB S | M? | [confirm] |
| ENG-028 | Bar numbers (every system, or every bar in parts, by choice) | Inherited? | FB S | M? | [confirm] |
| ENG-029 | Headers, footers, page numbers, copyright line | Inherited? | — | M? | [confirm] (added: professional baseline) |
| ENG-030 | Hide empty staves in systems | Inherited? | — | M? | [confirm] (added: professional baseline) |
| ENG-034 | Text styles editable per text type | Inherited? | FB A; FB X | M? | [confirm] |
| ENG-015 | PDF export and printing | Inherited? | BR §3 | M? | [confirm] |
| ENG-037 | Graphics export (PNG, SVG) of pages | Inherited? | — | M? | [confirm] (added: professional baseline) |

### Playback and audio (PLY)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| PLY-003 | Playback engine | Inherited? | BR §1; BR §3 | M? | [confirm]; (A-PLAY-001) SPEC-070 |
| PLY-004 | Mixer: volume, pan, mute, solo per instrument; VST3 effects as mixer channels | Inherited? | BR §3; FB R | M? | [confirm]; (OD-937) routing never loops: PLY-179 |
| PLY-005 | Sound selection per instrument | Inherited? | BR §3 | M? | [confirm] |
| PLY-006 | SoundFont playback (SF2, SF3) | Impl | BR §3; FB E; FB R | M? | |
| PLY-063 | A built-in General-MIDI-style SoundFont, level-balanced | Impl | FB AC | M? | The base program's sound set; **not** reusable in Jubelle Next (see PLY-021) |
| PLY-008 | VST3 instrument and effect hosting (Windows) | Impl-OU | BR §3; BR §4; FB E; FB R | M? | |
| PLY-054 | Plug-in instrument and preset chosen per instrument, saved with the score's playback setup | Impl | FB D; FB AC | M? | |
| PLY-055 | SFZ libraries through an SFZ player plug-in | Impl | FB E; FB AC | M? | |
| PLY-009 | MIDI input (note entry; tempo tapping by MIDI key or sustain pedal) | Inherited? | BR §3; FB Q | M? | [confirm] |
| PLY-010 | MIDI output to external devices | Inherited? | BR §3 | M? | [confirm] |
| PLY-011 | Tempo playback: tempo marks, changes, ritardando/accelerando, fermatas | Inherited? | BR §3 | M? | [confirm]; (A-PLAY-001) SPEC-060 (recorded tempo: SPEC-061) |
| PLY-012 | Dynamics playback ppp–fff by decibels and instrument family; VST3 instruments follow the same steps | Impl | BR §3; FB C | M? | |
| PLY-015 | Expression playback: hairpins, sustained-note dynamics, expression and technique text that changes sound | Inherited? | BR §3; REQ ArtPlay | M? | [confirm] |
| PLY-052 | Even built-in levels: perceived loudness at three pitches, acoustic roles, ensemble trim, safety limiter | Impl | FB D | M? | |
| PLY-053 | Gain method: a defined test note per instrument at about −20 dBFS RMS; per-instrument gain table from measurements; dynamic range kept; headroom checks; limiter only near 0 dBFS; ensemble trim | Impl | FB D; FB X | M? | decided (owner): P1 |
| PLY-013 | Articulation playback dialog (score-wide, saved in the score): staccato, staccatissimo, tenuto and rooftop-accent length as % of the written note; accent and marcato loudness | Impl | REQ ArtPlay; FB AB | M? | |
| PLY-042 | Falls, doits, scoops, plops, lifts, smears, bends: start, range, length, curve; glissandos: start and speed | Impl | FB Z; FB AB | M? | |
| PLY-043 | Articulation playback responds to tempo and note duration, with sensible limits so extreme tempos still sound right | Impl | REQ ArtPlay; FB AB | M? | |
| PLY-044 | Per-instrument articulation playback overrides (e.g. shorter staccato for trumpets than strings) | Impl | REQ ArtPlay; FB AB | M? | |
| PLY-014 | Articulation playback for a passage (selection) | Impl? | FB C; FB Z | M? | [confirm] status |
| PLY-041 | Articulation playback precedence: passage → instrument → whole score → built-in default; editable at score, instrument, passage and Properties level | Impl? | FB C; FB Z | M? | decided (owner): APO, 14 Nov |
| PLY-045 | Passage override = hidden, never-printed playback line per instrument over the selected bars or beats; moves with inserted/deleted bars and copy/paste; drag ends to resize; delete to remove; grey label (e.g. "Playback: stacc. 25%") when invisibles are shown | Impl? | FB Z | M? | decided (owner) |
| PLY-047 | Right-click › Articulation Playback for Selection…: popup listing only articulations present (Show all); value and its source ("set here ✕" / "from Trumpets" / "from whole score"); ✕ resets; clearing all removes the line; one undo per change; same rows in Properties | Impl? | FB Z | M? | decided (owner) |
| PLY-048 | Articulation Playback dialog Passages tab: list with Go to and Remove; precedence chain shown (e.g. Global 50% → Trumpets 40% → bars 33–40: 25%) | Impl? | FB Z | M? | decided (owner) |
| PLY-050 | Playback settings never change written notation or its appearance | Impl | REQ ArtPlay; REQ Swing; FB Z | M? | |
| PLY-038 | Falls and doits in real time, by instrument, tempo and register; fade during the fall; no snap-back; smooth natural curves | Impl | REQ ArtPlay; FB C; FB X | M? | reworked after BUG-029 |
| PLY-064 | Instrument- and symbol-specific falls: trumpet rough and smooth, trombone slide, sax fingered or lip | Impl? | FB X | M? | [confirm] |
| PLY-065 | Fall length in milliseconds, scaled by tempo and register; small repeatable variation | Impl? | FB X | M? | [confirm] |
| PLY-066 | A pitch bend on one note never affects other notes sounding on the same instrument | Impl? | FB X | M? | [confirm] |
| PLY-039 | Playback of other jazz articulations (bend, lift/rip, smear, flip, valve trill, scoop, plop), on the same principles as falls | Impl? | FB C; FB X | M? | [confirm] which are built |
| PLY-040 | Jazz turn plays a real turn (upper, main, lower, main) into the note, timed to the swing at a tempo-linked speed; adjustable speed, width (half or whole steps), start (on or before the beat) | Impl | REQ ArtPlay; FB C; FB AB; FB T | M? | decided (owner): P3 |
| PLY-037 | Automatic swing marking when swing is on: text only / text plus equation (two eighths = triplet quarter and eighth, in the music font) / custom description; placed just above the first tempo marking (or at the start); updates with the swing; removed when swing is off; recognised so never duplicated; can be switched off | Impl | REQ SwingMark; FB C; FB AB | M? | |
| PLY-051 | Playback repeat controls: "Play this repeat" per repeated section and volta; when off, playback goes straight on and the printed repeat signs stay | Impl | REQ §5 Repeats; FB F; FB AB | M? | (A-PLAY-001) SPEC-060 §5.2 (engine) |
| PLY-184 | Choose any repeat passes for selected instruments over a passage (e.g. second only or first and third only), leaving other parts and the repeat order unchanged | Planned | Owner request 2027-01-01 | M09 | [Proposal and acceptance cases](SECOND-PASS-ONLY.md) for SPEC-001 and SPEC-060 |
| PLY-067 | Playback › Repeats… dialog: every repeated section (bars, rehearsal letters) with a checkbox; Play all, Play none | Impl | FB AB; FB F | M? | |
| PLY-068 | Properties "Repeat playback" section on any repeat barline, volta, jump (D.C., D.S.) or marker (Segno, Coda), with everything the dialog offers | Impl | FB Y; FB T | M? | |
| PLY-069 | D.C. and D.S. jumps keep their own "play repeats" option | Impl | FB AB | M? | (A-PLAY-001) SPEC-060-R-13 (engine) |
| PLY-017 | Repeats and navigation marks played back correctly | Inherited? | BR §3 | M? | [confirm]; (A-PLAY-001) SPEC-060 |
| PLY-057 | Record tempo… (Playback menu), tapping only: space bar or any key, mouse click, MIDI key or sustain pedal; playback then follows the rubato | Impl | FB Q; FB R; FB V | M? | decided (owner): tapping only |
| PLY-070 | Recorded tempo: correct single points in a list; one Undo removes the whole recording; remove the recording | Impl | FB Q; FB R | M? | |
| PLY-071 | "Follow me" on/off (tap-driven playback) | Impl | FB Q; FB R | M? | [confirm] P6D placed follow-me "later, reliability first" (PLY-134) |
| PLY-072 | Recorded tempo lane in the Timeline: view, change and remove points | Impl | FB Q; FB R | M? | |
| PLY-073 | Smoothing between taps keeps real rubato and ignores jitter, adjustable strength | Impl? | FB R; FB W | M? | [confirm] |
| PLY-059 | Recorded tempo hidden in print and PDF; survives save and reopen; re-editable without corrupting the score; written notes unchanged | Impl | FB V | M? | decided (owner): P6D |
| PLY-031 | Export individual instrument parts as audio | Inherited? | REQ §6 Stems | M? | [confirm] |
| PLY-061 | File › Export drum stems…: individual drum-kit components exported separately, with suggested groups and presets | Impl-OU | REQ §6 Stems; FB J; FB R | M? | |
| PLY-074 | Drum components: kick, snare, closed hi-hat, open hi-hat, hi-hat pedal, high tom, mid tom, floor tom, ride, crash cymbals, tambourine, other percussion where supported | Impl-OU | REQ §6 Stems | M? | |
| PLY-075 | Custom stem groups: create, rename, delete groups; move components between groups | Impl-OU | REQ §6 Stems; FB J | M? | |
| PLY-076 | Reusable stem-grouping presets | Impl-OU | REQ §6 Stems; FB J; FB R | M? | |
| PLY-077 | Export individual and grouped components together (e.g. Kick.wav, Snare.wav, Toms.wav, Cymbals.wav, Percussion.wav); formats WAV, FLAC, MP3, OGG | Impl-OU | REQ §6 Stems; FB R | M? | |
| PLY-062 | Sound sources status and Reload sounds commands | Impl? | FB T | M? | [confirm] |
| PLY-027 | Playback cursor follows the score | Inherited? | FB J | M? | [confirm] |
| PLY-025 | Metronome click and count-in | Inherited? | FB W | M? | [confirm] (added: professional baseline) |
| PLY-026 | Loop playback of a selection | Inherited? | — | M? | [confirm] (added: professional baseline) |
| PLY-034 | Chord-symbol playback | Inherited? | — | M? | [confirm] (added: professional baseline) |

### File handling (FIL)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| FIL-001 | Audio export in WAV, FLAC, MP3, OGG and AAC | Impl | BR §6; FB J; FB R | M? | AAC: see FIL-013, BUG-005 |
| FIL-010 | WAV export | Impl | BR §3; FB J | M? | |
| FIL-011 | FLAC export | Impl | BR §3; FB J | M? | |
| FIL-012 | MP3 export | Impl | BR §3; FB J | M? | [owner-decision] encoder for Jubelle Next (D-17, LR-10) |
| FIL-009 | PDF export of score and parts | Impl | BR §3; REQ Proj §3 | M? | |
| FIL-005 | MusicXML import | Impl-OU | BR §3; FB G; FB R | M? | |
| FIL-030 | Noteflight import (via its exported files) | Impl-OU | FB G; FB R | M? | |
| FIL-028 | Import report; importing the same file twice does not duplicate it | Impl | FB G | M? | |
| FIL-006 | MusicXML export | Inherited? | BR §3; FB T | M? | [confirm] |
| FIL-022 | Compressed and uncompressed MusicXML | Inherited? | — | M? | [confirm] (added: professional baseline) |
| FIL-007 | MIDI import | Inherited? | BR §3 | M? | [confirm] |
| FIL-008 | MIDI export | Inherited? | BR §3; FB M; FB T | M? | [confirm] |
| FIL-032 | Import files of the base program into Projects | Impl | FB R | M? | For Jubelle Next see FIL-004 [owner-decision] |
| FIL-024 | Saving never corrupts the last valid version of a score | Impl | REQ Perf; FB M | M? | |
| FIL-014 | Reliable save | Inherited? | BR §3 | M? | [confirm] |
| FIL-015 | Autosave | Inherited? | BR §3; BR §4; FB M | M? | [confirm] |
| FIL-016 | Crash recovery (scores preserved on crash) | Inherited? | BR §3; BR §4; FB M; PD | M? | [confirm] |
| FIL-017 | Automatic backups into the project's Backups folder | Impl | BR §3; REQ Proj §3 | M? | |
| FIL-029 | Score information: title, subtitle, composer, arranger, lyricist, copyright and other metadata | Inherited? | REQ §4 New Score | M? | [confirm] |
| FIL-027 | Recent files | Inherited? | — | M? | [confirm] (added: professional baseline) |
| FIL-033 | Compatibility with the base program: Jubelle-only data (recorded tempo, markers, page-turn breaks) degrades gracefully; scores from refined templates are ordinary files | Impl | FB Q; FB R | M? | Legacy behaviour; meaning for Jubelle Next depends on DN-04 [owner-decision] |
| FIL-038 | Publish › Publish to YouTube… | Impl-OU | FB J; FB U | M? | [owner-decision] keep in Jubelle Next (online service; offline rule) |
| FIL-039 | YouTube publishing: the user's own Google Cloud OAuth client; upload permission only; "Connected" status; Disconnect revokes access; verified only after the owner's private test upload | Impl-OU | FB J; FB U | M? | |

### Application experience (APP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| APP-003 | Menus (nine top-level menus) | Impl | BR §3; FB H | M? | |
| APP-005 | Toolbars | Inherited? | BR §3 | M? | [confirm] |
| APP-006 | Palettes | Inherited? | BR §3 | M? | [confirm] |
| APP-007 | Properties (inspector) panel | Inherited? | BR §3; FB T | M? | [confirm] |
| APP-008 | Score canvas: page and continuous views, zoom, scroll | Inherited? | BR §3 | M? | [confirm] |
| APP-024 | Playback controls (transport) | Inherited? | BR §7 | M? | [confirm] |
| APP-025 | Import and export interface | Impl | BR §7; FB T | M? | |
| APP-026 | Note entry and editing interface | Inherited? | BR §7 | M? | [confirm] |
| APP-010 | Keyboard shortcuts, set per workflow profile | Impl | BR §3; FB P | M? | |
| APP-037 | Shortcut editor | Inherited? | — | M? | [confirm] (added: professional baseline) |
| APP-011 | Customisable workspaces (panel arrangements) | Inherited? | BR §3 | M? | [confirm] |
| APP-013 | Window and document management (several scores open) | Inherited? | BR §7 | M? | [confirm] |
| APP-019 | Preferences and settings | Inherited? | BR §3; FB D | M? | [confirm] |
| APP-038 | Light and dark themes | Impl | FB H | M? | light theme review outstanding (APP-136) |
| APP-042 | Status bar (selection, position, pitch) | Inherited? | — | M? | [confirm] (added: professional baseline) |
| APP-049 | Out-of-range note colouring by instrument range | Inherited? | FB S | M? | [confirm] (added: professional baseline) |
| APP-009 | Timeline in the main window (inspired by a DAW marker timeline) | Impl | REQ Timeline; FB Q; FB W | M? | |
| APP-083 | Timeline: horizontal, toggled on and off, resizable, no separate window | Impl? | REQ Timeline | M? | [confirm] |
| APP-084 | Timeline shows structure: time signatures, tempo, rehearsal marks, keys, barlines; bar ruler with measure numbers | Impl? | REQ Timeline; FB W | M? | [confirm] |
| APP-085 | Timeline playhead (pink) moves in sync with playback | Impl | REQ Timeline; FB Q | M? | |
| APP-086 | Rehearsal marks automatically become timeline markers at their exact positions, showing name or letter; selecting one in the score highlights its marker; adding, deleting, renaming or moving marks updates the timeline; markers stay right when bars are inserted, deleted or rearranged | Impl? | REQ Timeline | M? | [confirm] |
| APP-087 | Clicking a marker navigates the score to the exact location and scrolls it into view, clearly identified; playback can start from a marker ("Play from here") | Impl | REQ Timeline; FB Q | M? | |
| APP-088 | Custom timeline markers (right-click › Add marker here…): name, rename, move, delete; at measures or musical positions; visually distinct; never printed or exported; saved with the project | Impl | REQ Timeline; FB Q | M? | |
| APP-089 | Timeline zoom; easy navigation of long compositions; sections distinguished; always in sync with editing and playback | Impl? | REQ Timeline | M? | [confirm] |
| APP-090 | Custom markers and recorded tempo sections share one "position in the score" that survives measure edits | Impl? | FB W | M? | [confirm] |
| APP-012 | Projects library and project management | Impl | BR §3; REQ Proj §1; FB G; FB R | M? | |
| APP-091 | Main project folder "[Name] Projects" created automatically on the Desktop at first setup; location changeable in settings and remembered; reachable from the project library | Impl | REQ Proj §1 | M? | |
| APP-052 | Project categories (e.g. Big Band - Jazz Band, Concert Band, Orchestra, Small Ensembles, Other): create, rename, delete, reorder, move projects between them, all in the app | Impl | REQ Proj §2 | M? | |
| APP-053 | A project folder per new score, named after the composition, containing the main score file, Backups, PDF Exports (Full Score, Individual Parts, Combined Parts), Audio Exports, Video Exports, Other Exports | Impl | REQ Proj §3 | M? | |
| APP-054 | Export folders created with the project but no export generated automatically; each export lands in its folder; Backups receives backups | Impl | REQ Proj §3 | M? | |
| APP-055 | Safe project management: rename updates the folder and project info; move between categories keeps scores and exports; duplicate names never overwrite; category and location remembered; no broken internal references | Impl | REQ Proj §3 | M? | |
| APP-092 | Project tags | Impl? | FB R | M? | [confirm] |
| APP-058 | Project pictures: one card picture per project (choose, position or auto-centre, remove) plus an optional Pictures folder; stored beside the project, never in the score file; survives restart, rename and move | Impl? | FB G; FB X | M? | decided (owner): P4. [confirm] status |
| APP-059 | Bring existing files into Projects: a slim "not in Projects" bar (Add to Projects… · Not now); Add asks category and name, creates the folders and copies the file; the original is never moved or changed | Impl? | FB G; FB Y | M? | decided (owner): D3. [confirm] status |
| APP-093 | Projects import asks once on first save ("Don't ask again for this file"); duplicates detected by original path and content fingerprint; Import… handles several files at once | Impl? | FB Y | M? | [confirm] |
| APP-035 | New Score dialog: choose instruments and combinations, template, title, subtitle, composer and other information, key, time signature, tempo, pickup measure; from scratch or from a template | Impl | REQ §4 New Score | M? | |
| APP-056 | New Score project integration: composition name (used for folder and file, changeable later); project category (incl. creating one in the dialog); templates easy to find for the chosen category; location automatic | Impl | REQ §4 New Score; FB R | M? | |
| APP-057 | Instrumentation always flexible: one instrument, two or more, a full ensemble template, or from scratch | Impl | REQ §4 New Score | M? | |
| APP-014 | Templates offered at New Score | Impl | BR §3; REQ §4 New Score | M? | |
| APP-015 | Professional template set: refined general set (house styles, page sizes, instrument order, spacing, text styles) plus 18 new templates (59 in all) | Impl-OU | BR §4; FB A; FB X | M? | For Jubelle Next the set is re-authored independently (FB X) |
| APP-128 | The owner's required template list: Big Band / Jazz Band, Jazz Combo, Concert Band, Full Orchestra, String Orchestra, Chamber Ensembles, Solo Instrument with Piano, Piano, SATB Choir, Blank Custom Score | Impl | FB X | M? | decided (owner): T1–T4 |
| APP-094 | General templates: treble clef, bass clef, grand staff | Impl | FB X | M? | |
| APP-095 | Choral templates: SATB; SATB + organ; SATB + piano; closed score (+ organ, + piano); voice + piano; barbershop (men, women); liturgical unmetrical (+ organ) | Impl | FB X | M? | |
| APP-096 | Chamber templates: string quartet, wind quartet, wind quintet, sax quartet, brass quartet, brass quintet, piano trio, string trio | Impl | FB X; FB A | M? | |
| APP-097 | Solo templates: guitar, guitar + tab, guitar tab, piano | Impl | FB X | M? | |
| APP-098 | Jazz templates: lead sheet, Big Band, jazz combo, Big Band + Vocal, Little Big Band, Jazz Octet | Impl | FB X; FB A | M? | |
| APP-099 | Popular templates: rock band, bluegrass band | Impl | FB X | M? | |
| APP-100 | Band and percussion templates: concert band, small concert band, brass band, marching band, small marching band, battery percussion, large and small pit percussion, European concert band | Impl | FB X | M? | |
| APP-101 | Orchestral templates: classical orchestra, symphony orchestra, string orchestra, Studio Orchestra | Impl | FB X; FB A | M? | |
| APP-102 | 11 Solo + Piano templates (violin, viola, cello, flute, oboe, B♭ clarinet, alto sax, tenor sax, B♭ trumpet, horn in F, trombone): solo staff slightly smaller above the grand staff; solo part full size | Impl | FB X; FB A | M? | |
| APP-103 | New-template instrumentation: Big Band + Vocal (vocal above the rhythm section); Little Big Band (alto, tenor, bari, 2 trumpets, trombone, rhythm); Jazz Octet (alto, tenor, trumpet, trombone, rhythm); Studio Orchestra (big band + violins I and II, violas, cellos; 11×17 portrait) | Impl | FB A | M? | decided (owner): DA |
| APP-104 | Blank custom score ("choose instruments") gets the general house style unless the user has a default style of their own | Impl | FB A; FB X | M? | decided (owner): DA |
| APP-105 | Save as Template (name plus existing or new category); user-defined template categories; supplied templates never overwritten | Impl | FB A; FB X | M? | |
| APP-017 | A jazz band template built from the owner's chart *I Just Might*, made from a copy so the original score is not altered | Delivered (legacy) | OM 17:31; FB A | M? | User template for current Jubelle; see APP-126 |
| APP-018 | In that template, Alto Sax 3 and Hand Clap removed | Delivered (legacy) | OM 17:41; FB A | M? | |
| APP-022 | Learning Center: 25 guides, 3 tutorials, shortcuts reference, search (e.g. "tempo") | Impl | BR §3; BR §4; FB L; FB R | M? | |
| APP-021 | Help menu gives access to the Learning Center | Impl | BR §3; FB T | M? | |
| APP-050 | Proofread score: runs on request; findings with severity (Error, Warning, Suggestion), category and location; click to jump; Dismiss; Mark as intentional (saved with the score); never changes notation; adjustable thresholds | Impl | FB Q; FB R; FB W | M? | |
| APP-106 | Proofread checks: range (amateur and professional), large leaps per family, accidentals (cautionary needed, doubly augmented spellings), empty bars and incomplete voices, dynamics (first note without one, repeated unchanged), rehearsal marks (gaps, duplicates, missing in a part), instrument labels (missing or duplicate short names), voice crossings | Impl? | FB R; FB W | M? | [confirm] which checks are built |
| APP-107 | Proofread preparation checks: long rest with no cue, no tempo, no title, no composer, bar numbers off, long stretches without rehearsal marks; voice 2 crossing above voice 1 on a staff | Impl | FB AD | M? | |
| APP-108 | Proofread findings can appear as timeline markers | Impl? | FB W | M? | [confirm] |
| APP-061 | Plugins page (renamed from "Extensions"): install from file, open the plug-ins folder, enable, disable, remove | Impl | FB H | M? | |
| APP-044 | Scripting plug-ins | Impl | FB E; FB R | M? | [owner-decision] scripting interface for Jubelle Next (OD-32) |
| APP-062 | Jubelle redesign applied to the whole interface; Jubelle startup screen | Impl | FB H; FB Y | M? | decided (owner): D4 mockups, 15 Nov. Jubelle Next must not copy the base interface (BR §12) |
| APP-063 | The name "Jubelle" everywhere: installer, Start menu, shortcuts, Programs list, install folder, title bar, About, dialogs, macOS app and disk image | Impl | FB H; FB R | M? | |
| APP-065 | No third-party getting-started, onboarding or promotion screens | Impl | FB H; FB Y | M? | |
| APP-064 | Coexistence: installs and runs alongside other notation programs with its own folders and settings, never touching their files | Impl | FB Q; FB U | M? | |
| APP-028 | Windows support | Impl | BR §1; REQ §10 Platforms | M? | |
| APP-109 | Works offline | Impl? | FB U; PD | M? | [confirm] |

### Workflow profiles (WFP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| WFP-001 | View › Workflow profile, switched live | Impl | BR §3; FB P | M? | |
| WFP-002 | Jubelle (default) profile | Impl | BR §3; FB P | M? | |
| WFP-003 | MuseScore Studio-style profile: the base program's menu layout (no Playback menu) and default shortcuts | Impl | BR §3; FB P | M? | [owner-decision] name (DN-10, LR-08) |
| WFP-004 | Finale-style profile: 1–8 add intervals above, Shift+2–9 below; durations on keypad / Alt+2–7 / Ctrl+Alt+Shift+n; L flips, H hides, / breaks beams; accidentals apply to the selected note; Utilities, Document, MIDI/Audio, Tools menus; toolbar durations whole to 64th | Impl | BR §3; FB P | M? | [owner-decision] name (DN-10) |
| WFP-005 | Noteflight-style profile: Space = rest, P = play, Z = respell, ":" = tenuto; Score, Staff, Measure, Notes, Text menus | Impl | BR §3; FB P | M? | [owner-decision] name (DN-10) |
| WFP-009 | Each profile changes shortcuts, menu arrangement, toolbar order and note-input preferences | Impl | FB P | M? | |
| WFP-012 | No command is ever lost: anything a profile does not place goes to a menu that takes it | Impl | FB P; FB H | M? | |
| WFP-013 | User changes kept per profile | Impl | FB P | M? | |
| WFP-011 | "Restore this profile's defaults…" | Impl | FB P | M? | |
| WFP-014 | Profiles documented as approximations of the other programs | Impl | FB P | M? | |

### Arranging tools (ARR)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| NOT-001 | Big Band Harmony and Orchestration System: Tools › Arranging › Harmonise melody…, beside the chord identifier and linked passages, with a Learning Center guide | Impl | BR §4; BBH §1 | M? | decided (owner): proposal approved. [confirm] owner's listening test not recorded |
| NOT-031 | Non-AI harmonisation from a melody and chord symbols: deterministic, rule-based, offline, using independently developed arranging rules | Impl | BR §4; BBH §1 | M? | |
| ARR-001 | Harmonise workflow: select a melody → choose instruments or sections → choose a technique → set options → preview and listen → apply as ordinary, editable notes | Impl | BBH §1 | M? | |
| ARR-002 | Never changed: the melody, the rhythm section, staves the user chose to leave alone | Impl | BBH §1 | M? | |
| ARR-003 | Regenerate one passage without changing the rest | Impl? | BBH §1 | M? | [confirm] |
| ARR-004 | Ensembles: trumpets 1–4, trombones 1–4 (lead and bass roles), altos 1–2, tenors 1–2, bari; any combination up to full band; instruments left out, doubled, given roles, or left on their own material | Impl | BBH §1 | M? | |
| ARR-005 | A staff that already has notes: Leave alone (default) or Replace; never silently overwritten | Impl | BBH §1 | M? | "write elsewhere" missing: ARR-069 |
| ARR-006 | Compare approaches by ear (closed vs Drop 2, Drop 2 vs Drop 2 and 4, chord treatments, section combinations); keep up to four versions | Impl | BBH §1 | M? | |
| ARR-007 | Score integration: transposing instruments, clefs, undo and redo, save and reopen, parts | Impl | BBH §1 | M? | |
| NOT-035 | The owner's arranging preferences preserved: the decisions in ARR-008 to ARR-014 and ARR-053 | Impl | BR §4; BBH §1 | M? | decided (owner) |
| ARR-008 | Owner decision: the Big Band Harmony proposal approved | Rule | BBH §1 | M? | decided (owner): BBH-I decision 1 |
| ARR-009 | Owner decision: optional extras off in the first version (chord suggestion without symbols; voice-leading tie-break; trombone-led closed voicing) | Rule | BBH §1 | M? | decided (owner): decision 2. Whether they come later: ARR-074 [confirm] |
| ARR-010 | Speed thresholds: under 0.2 s per note = fast → unison, octave unison or at most closed; spread voicings need most notes longer than 0.4 s; bari "short notes" under 0.3 s | Impl | BBH §1; BBH §2.9 | M? | decided (owner): decision 3 |
| ARR-011 | Chord symbols written on the piano staff, else guitar, else the top staff | Impl | BBH §1 | M? | decided (owner): decision 4 |
| ARR-012 | Alterations on a resolving V on by default, ♭9♯5 preferred where the melody allows | Impl | BBH §1; BBH §2.7 | M? | decided (owner): decision 5 |
| ARR-013 | Half-step slide (tritone substitution) off by default | Impl | BBH §1; BBH §2.8 | M? | decided (owner) |
| ARR-014 | Altos filling high trumpet triads off by default | Impl | BBH §1; BBH §2.6 | M? | decided (owner) |
| ARR-015 | Trumpets control: automatic (closed, or trumpet triads above concert A5) [default], closed, trumpet triads, unison, leave out | Impl | BBH §1 | M? | |
| ARR-016 | Trombones control: octave below the trumpets [default], unison, leave out | Impl | BBH §1 | M? | |
| ARR-017 | Saxophones control: full band (double the trombones, bari on roots) [default], unison, octave unison 4/1, octave unison 2/3, two-part, closed, Drop 2, Drop 2 and 4, four-part Drop 2, Drop 2 with bari roots, leave out | Impl | BBH §1 | M? | |
| ARR-018 | Passing-notes control: choose per note [default], chromatic planing, diatonic, diminished | Impl | BBH §1 | M? | |
| ARR-019 | Explanations instead of silent behaviour: no bari (bass trombone takes roots); fewer than four trumpets; a missing section; triads chosen for a low lead; four-part Drop 2 leaves tenor 2 free; alto fill needs full band; melody staff is itself trumpet 1; chords, grace notes or other voices in the melody; N.C. or unreadable chord symbols (passage stays in unison) | Impl | BBH §1 | M? | |
| ARR-020 | After preview, a report: notes written, treatment of each passing note, chord symbols changed, staves left alone, anything out of range (with bar), unison bars, steps no spelling can make read correctly | Impl | BBH §1 | M? | |
| ARR-021 | Markings copied from the melody: ties, tuplets, articulations, slurs, dynamics, hairpins, breaths. Not copied: lyrics, chord symbols, other text, fingering, ottavas, grace notes | Impl | BBH §1 | M? | |
| ARR-022 | Proofread check from the spelling lesson: "looks like a third but sounds like a second", and the reverse | Impl | BBH §1 | M? | |
| ARR-023 | Technique: three chord families (major: 6, 6/9, maj7, maj9, maj13; minor: m, m6, m7, m9, m11; dominant: 7, 9, 13); colours swapped within a family so a closed voicing fits an octave; alterations a separate, deliberate choice | Impl | BBH §2.1 | M? | |
| NOT-032 | Technique: four-voice closed voicing downward from the lead: ≥ minor third between lead and second voice; omit the root unless the melody is on the 3rd (then the second voice takes the root); melody on the root gets the 6th or 13th beneath; all four voices within an octave; classical parallel-fifth/octave rules don't apply | Impl | BR §4; BBH §2.2 | M? | |
| ARR-024 | Closed voicing: when a fourth voice won't fit without doubling the melody, use another colour of the same family; diminished sevenths stacked in minor thirds | Impl | BBH §2.2 | M? | |
| ARR-025 | Technique: full-band closed ("ensemble soli"): trumpets 1–4 closed; trombones 1–4 an octave lower; altos 1–2 and tenors 1–2 on the trombone notes in the same octave (an octave away where out of reach) | Impl | BBH §2.3 | M? | |
| ARR-026 | Bari mostly on roots, other chord tones possible on short notes; with no bari the bass trombone takes the roots | Impl | BBH §2.3 | M? | |
| ARR-027 | Full-band closed suits a shout chorus while the lead trumpet is at or below about concert A at the top of the treble staff (trombone 1 at or below the A at the top of the bass staff) | Impl | BBH §2.3 | M? | |
| ARR-028 | Technique: reduced textures with the same closed parts (brass only; trumpets plus saxes only) so players rest or a section is free for a counter-line | Impl | BBH §2.4 | M? | |
| ARR-029 | Counter-melody: harmonise at most one line, the others in unison or octave unison (e.g. trombones in unison; altos and tenors in unison with bari on roots; saxes in octave unison with bari an octave below) | Impl | BBH §2.4 | M? | |
| ARR-030 | Non-chord tones: harmonise all chord tones first; tool 1, diminished passing chord (stack minor thirds down from the melody note; typical of early swing, not to be overused) | Impl | BBH §2.5 | M? | |
| ARR-031 | Tool 2, diatonic passing chord: on a major chord usually its V7 (sometimes ii, IV or vi); on a minor chord its V7; on a dominant chord its ii; if the note fits neither, offer the other tools | Impl | BBH §2.5 | M? | |
| ARR-032 | Tool 3, chromatic planing: a non-chord tone moving by half step to a chord tone → voice the target, then move every voice the same half step in the lead's direction | Impl | BBH §2.5 | M? | |
| ARR-033 | Analysis hints (chord tones on strong beats; phrases end on chord tones); default tie-break order: planing for a chromatic approach, diatonic otherwise, diminished as fallback | Impl | BBH §2.5 | M? | decided (owner): proposal |
| NOT-033 | Trumpet ranges: altissimo always loud; a professional lead reaches about concert F, a sixth above the concert-A threshold | Impl | BR §4; BBH §2.6 | M? | |
| ARR-034 | Lead trombone range: strong from about B♭ or C at the top of the bass staff up to the C above; usually stop at A; higher only for a specific player | Impl | BBH §2.6 | M? | |
| ARR-035 | Sax comfort: with alto 1 in the treble staff and closed voicing down to the bari an octave below, every sax is comfortable | Impl | BBH §2.6 | M? | |
| ARR-036 | Trumpet triads (lead above about concert A5): trumpets 1 and 4 in octaves; trumpet 2 a chord tone ≥ minor third under the lead; trumpet 3 the chord tone nearest the midpoint; trombone 1 in its strong range (B♭3–A4) below trumpet 4, others closed under it | Impl | BBH §2.6 | M? | decided (owner): trumpet 3 rule |
| ARR-037 | Very high trumpets: altos may fill the middle (off by default, ARR-014); keep lower voices close; going beyond limits is the arranger's choice | Impl | BBH §2.6 | M? | |
| ARR-038 | Alterations on V (♯5, ♭5, ♯9, ♭9) chosen by the melody, keeping ≥ minor third under the lead: no ♯9 under a melody on the 3rd; no ♭5 under a melody on ♯5 | Impl | BBH §2.7 | M? | [confirm] as built: no altered 5th under a melody on the 5th or 13th |
| ARR-039 | Alteration voicing: ♯9 above the 3rd (♯9 in trumpets, 3rd in trombones or saxes); ♭9 only without the root, never below a present root; ♯5/♭5 in any octave; simultaneous counterpoint must not clash with the spelling | Impl | BBH §2.7 | M? | |
| ARR-040 | Default alteration ♭9 with ♯5; V9sus as an alternative; every copy of the chord symbol updated | Impl | BBH §2.7 | M? | |
| ARR-041 | Tritone substitution option (ii–V–I with V replaced a tritone away); off by default; in ensemble passages rhythm-part symbols must state exactly what the horns play | Impl | BBH §2.8 | M? | |
| NOT-034 | Saxophone section voicings, nine from tight to spread (ARR-042 to ARR-050), with the faster the line, the tighter the voicing | Impl | BR §4; BBH §2.9 | M? | |
| ARR-042 | Sax voicing: unison (all five; bari drops out when the line is too high for it) | Impl | BBH §2.9 | M? | |
| ARR-043 | Sax voicing: octave unison 4/1 (altos and tenors in unison, bari an octave below) | Impl | BBH §2.9 | M? | |
| ARR-044 | Sax voicing: octave unison 2/3 (altos above; tenors and bari an octave below) | Impl | BBH §2.9 | M? | |
| ARR-045 | Sax voicing: two-part (altos on the melody; tenors and bari on a second line mostly in 3rds or 6ths, same rhythm, some freedom at cadences) | Impl | BBH §2.9 | M? | |
| ARR-046 | Sax voicing: closed (alto 1 melody; bari the melody an octave below; others between) | Impl | BBH §2.9 | M? | |
| ARR-047 | Sax voicing: Drop 2 (second voice of closed dropped an octave; tenor 2 takes the melody an octave below; often a 4th or 5th gap below the lead) | Impl | BBH §2.9 | M? | |
| ARR-048 | Sax voicing: Drop 2 and 4 (slow music only; tenor 1 doubles the melody an octave below; others a 5th or 6th apart) | Impl | BBH §2.9 | M? | |
| ARR-049 | Sax voicing: four-part Drop 2 (one sax busy elsewhere; Drop 2 on the other four without the doubled melody) | Impl | BBH §2.9 | M? | |
| ARR-050 | Sax voicing: Drop 2 with bari roots (Drop 2 in altos and tenors; bari mostly on roots) | Impl | BBH §2.9 | M? | |
| ARR-051 | The section's octave chosen phrase by phrase, avoiding octave jumps inside a line | Impl | BBH §2.9 | M? | |
| ARR-052 | Spelling generated parts: fewest symbols; respect the key signature; descending chromatic lines in flats even in sharp keys; avoid B♯, C♭, E♯, F♭ (respell a whole phrase if needed); intervals must look the way they sound; spell per player as written for that player | Impl | BBH §2.10 | M? | |
| ARR-053 | Spelling priority: fewest wrong-looking steps, then fewest B♯/C♭/E♯/F♭, then the chord's own spelling; no double accidentals; report unspellable steps | Impl | BBH §2.10 | M? | decided (owner): accepted as built |
| ARR-054 | Chords: read chord symbols where they exist; where none, name the chord the rhythm section plays with the chord identifier (horns and melody not counted); never alter, substitute or invent symbols; polychords, N.C. or unreadable symbols → unison with an explanation | Impl | BBH §2.11 | M? | decided (owner) |
| NOT-014 | Built-in chord identification (no separate plug-in), reachable through the normal notation workflow | Impl? | REQ Chord ID; FB R; FB T; BBH §2.11 | M? | [confirm] status (Big Band Harmony uses it, so it exists) |
| ARR-055 | Chord identifier recognises standard, extended, altered and complex jazz chords | Impl? | REQ Chord ID | M? | [confirm] |
| ARR-056 | Improved chord-naming accuracy | Impl? | REQ Chord ID | M? | [confirm] measurable target |
| ARR-057 | Customisable chord-symbol conventions | Impl? | REQ Chord ID | M? | [confirm] which conventions |
| ARR-058 | Inversions and enharmonic spellings recognised | Impl? | REQ Chord ID | M? | [confirm] |
| NOT-030 | Linked musical passages | Impl-OV (engine); Impl-OU (interface) | REQ Linked; FB F; FB Y | M? | |
| ARR-059 | Manually select a passage in one instrument and link it to passages in one or more others, which may differ in pitch, octave, transposition and instrument | Impl-OV | REQ Linked | M? | |
| ARR-060 | Edits propagate by chosen types: note positions and rhythms; durations; articulations; dynamics and expression; slurs, ties and other markings; all types or only selected ones | Impl-OV | REQ Linked | M? | |
| ARR-061 | Unlink individual passages without affecting the others; edits never overwrite independent musical differences in another passage | Impl-OV | REQ Linked | M? | |
| ARR-062 | Linked passages visibly identified: an on-score bracket with a link icon and the leading staff's name, never printed | Impl-OU | REQ Linked; FB F; FB Y | M? | decided (owner): D5 |
| ARR-063 | Right-click "Link to…" with target staves picked in the score; right-click Re-sync and Unlink | Impl-OU | FB F; FB Y | M? | decided (owner): D5 |
| ARR-064 | Properties section for a linked-passage marker: what it follows or leads, what is copied, Re-sync, Unlink | Impl-OU | FB F; FB T; FB Y | M? | decided (owner): D5 |
| ARR-065 | "Your own" hand-edited notes marked with a small dot in editing view | Impl-OU | FB F; FB Y | M? | decided (owner): D5 |
| ARR-066 | No technical text on screen for linked passages | Impl-OU | FB Y | M? | owner's interface fix; see BUG-035 |
| ARR-067 | Links survive save, close and reopen, and measures inserted, deleted or rearranged | Impl-OV | REQ Linked | M? | [confirm] which parts the owner verified |

### Presentation and condensing (CND)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| CND-001 | Condensed copy of a score (separate file) | Impl-OV | CR Current; FB R | M? | superseded by live condensing (ENG-017) for Jubelle Next |
| CND-002 | The condensed copy shares staves for pairs of woodwind or brass players: a2, chords, two voices, 1./2., separate, divisi per system | Impl-OV | CR Current | M? | |
| CND-003 | The condensed copy places dynamics, slurs, ties and hairpins, with player labels and staff names | Impl-OV | CR Current | M? | limitations: BUG-033, BUG-034 |

### Commercial infrastructure (COM)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| COM-001 | Windows MSI installer with versioned releases and MSI upgrade (e.g. pre-release v4.7.7.261118230, 19 Nov 2026) | Impl | BR §6; OM 17:36; FB I | M? | |
| COM-036 | Jubelle's own installer artwork and licence text | Impl | FB Y; FB R | M? | |
| COM-023 | About with third-party licences and attributions; About › Fonts lists font licences | Impl | FB B; FB X; FB R | M? | |
| COM-004 | Professional updater (only the product's own releases) | Impl? | BR §4; BR §7; FB I; FB R; FB Y | M? | decided (owner): D6. [confirm] build status |
| COM-025 | Update verification: HTTPS from the release host only; the checksum file's Ed25519 signature checked against a built-in public key; SHA-256 must match; any mismatch stops and deletes the download | Impl? | FB I; FB Y | M? | decided (owner): D6 |
| COM-020 | Update channels Stable and Testing; development builds never offered | Impl? | FB Y | M? | decided (owner): D6 |
| COM-026 | Automatic update checks off by default; Help › Check for updates…; offline is silent | Impl? | FB I; FB Y | M? | decided (owner): D6 |
| COM-027 | Update notice shows version, channel and notes; Download and install / Later / Skip this version | Impl? | FB Y | M? | decided (owner): D6 |
| COM-028 | In-place upgrade with rollback; user data outside the program folder; previous installer kept for "Reinstall previous version" | Impl? | FB I; FB Y | M? | decided (owner): D6 |
| COM-029 | The private signing key is held by the owner only and never exposed in the repository, logs or an AI conversation | Rule | FB U; FB Y | M? | |
| COM-008 | Crash reporting: local, cleaned of personal data, sent only by the user | Impl? | BR §7; FB I; FB Y | M? | decided (owner): D7. [confirm] build status |
| COM-030 | Crash handler plus a "session open" marker; on next start: Review report / Send / Don't send | Impl? | FB Y | M? | decided (owner): D7 |
| COM-031 | Crash-report contents: version, OS, crash type, stack as module plus offset only, cleaned last log lines | Impl? | FB Y | M? | decided (owner): D7 |
| COM-032 | Crash-report cleaning: user name and paths replaced; titles, file names and note content removed; tokens and e-mails removed | Impl? | FB I; FB Y | M? | decided (owner): D7 |
| COM-033 | Memory dumps off by default; opt-in per report with a warning | Impl? | FB Y | M? | decided (owner): D7 |
| COM-034 | "Send" opens the browser on a pre-filled issue in a private tracker; no stored token; nothing sent without the user's review | Impl? | FB I; FB Y | M? | decided (owner): D7 |
| COM-035 | Crash signatures group duplicates (+1 instead of a new issue); version labels show regressions; debug symbols kept privately; works offline (sending waits) | Impl? | FB Y | M? | decided (owner): D7 |

---

## Category 2: Partially implemented or needing improvement
Each item exists in some form in current Jubelle but is incomplete, defective, or below the owner's requirement. The improvement is the requirement on Jubelle Next.

### Music notation and editing (NOT)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| NOT-072 | Jazz-turn palette item, findable by "jazz" and "jazz turn" | Partial | FB C | M? | |
| NOT-081 | When the music font has no jazz-turn glyph, the symbol is drawn from a fallback font | Impl? | FB C | M? | [confirm] |
| NOT-076 | Tacet indications, including "tacet al fine" | Partial | FB K; FB S; FB R | M? | |

### Engraving and layout (ENG)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ENG-001 | Music symbols drawn at the size and proportions their font defines, on screen and in print | Defective | OM 17:31; OM 17:36; FB B; FB N | M? | BUG-002 |
| ENG-102 | Font compatibility test before accepting any font: it loads; a coverage score shows no missing symbols; no overlaps; a reference picture is kept | Impl? | FB B; FB X | M? | did not prevent BUG-002 |
| ENG-103 | Font picker in Style and New Score: real musical excerpts; filters for engraved, handwritten and jazz | Partial | FB B; FB X | M? | chooser with samples exists (ENG-080) |
| ENG-104 | A missing font gives a clear notice and is never silently replaced in the saved score | Impl? | FB X | M? | [confirm] |
| ENG-105 | Owner's font wish list (F1): Finale Jazz, Finale Ash, Finale Engraver, Sebastian, Leipzig; optionally Finale Legacy and Eugene, each only if it passes the compatibility test | Partial | FB B | M? | Finale fonts only if user-installed (licence); [owner-decision] for Jubelle Next |
| ENG-021 | Engraving to professional music-preparation standards (AFM copying categories, MPA *Standard Music Notation Practice*, copyists' practice), restated in our own words | Partial | FB S | M? | per-rule status not stated [confirm] |
| ENG-083 | Notes and rhythm: spacing proportional to duration; no accidental or dot collisions; beat 3 of 4/4 shown; beaming by beat and metre | Partial | FB S | M? | [confirm] |
| ENG-084 | Stem directions by staff position; voices up and down; two-voice rests kept clear | Partial | FB S | M? | [confirm] |
| ENG-085 | Simplest enharmonic spelling; range warnings (professional and comfortable); unintended voice crossing flagged; every bar full in voice 1 | Partial | FB S | M? | [confirm] |
| ENG-086 | Instrumental dynamics below the staff, vocal dynamics above | Partial | FB S | M? | [confirm] |
| ENG-087 | Dynamics, hairpins and text aligned on one line through a phrase; lower-priority markings move on collision | Partial | FB S | M? | see ENG-049 |
| ENG-088 | A dynamic at the first entry and after long rests; hairpins start or end at a dynamic; no repeated identical dynamic | Partial | FB S | M? | [confirm] |
| ENG-089 | Articulations on the notehead side, inside or outside slurs by rule | Partial | FB S | M? | [confirm] |
| ENG-090 | Tempo marking at the start; tempo and rehearsal marks above the system | Partial | FB S | M? | [confirm] |
| ENG-091 | Title and composer/arranger on the first page; bar numbers (every system, or every bar in parts); rehearsal marks every 8–16 bars, in order, never repeated | Partial | FB S | M? | [confirm] |
| ENG-092 | Numbered parts for players with the same name; short names on later systems | Partial | FB S | M? | [confirm] |
| ENG-093 | Multimeasure rests in parts, broken at rehearsal marks, double bars, and key, time and tempo changes | Partial | FB S | M? | [confirm] |
| ENG-094 | Cues after long rests; page turns only where the player has time | Partial | FB S | M? | [confirm] |
| ENG-095 | The same system breaks across a section's parts (Apply Part Layout) | Partial | FB S | M? | |
| ENG-096 | Parts 9×12 or Letter; scores 11×17 for large ensembles | Partial | FB S | M? | |
| ENG-032 | Lyric spacing: hyphen and extender spacing; consistent lyric line spacing across systems | Partial | FB K; FB S; FB W | M? | |
| ENG-097 | Cue and ossia sizes against a house-style table | Partial | FB K; FB S | M? | |
| ENG-098 | Courtesy clefs and keys at page turns in parts | Partial | FB K; FB S | M? | |
| ENG-099 | Part title pages with instrument and doubling | Partial | FB K; FB R | M? | |
| ENG-100 | One "Prepare parts" step for every part | Partial | FB K; FB R; FB T | M? | |
| ENG-101 | The owner's visual review of printed parts | Not impl | FB S | M? | test obligation |

### Playback and audio (PLY)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| PLY-001 | Swing playback engine with research-based feels | Defective | OM 17:31; OM 17:36; FB C; FB N | M? | BUG-001 |
| PLY-016 | Swing playback musically right and at least as good as the base program's in a side-by-side listening test on the same score | Defective | OM 17:31; FB C; FB N | M? | BUG-001 |
| PLY-024 | Swing feels: Straight; Light, Medium, Heavy (tempo-dependent: a low tempo, a high tempo and a ratio at each, or one ratio at all tempos); fixed 2:1 and 3:1; Basie; custom feels | Defective | FB AB; FB C | M? | numbers not settled [confirm] |
| PLY-079 | Swing amount shown as a ratio and a percentage; eighths or sixteenths can be swung | Impl | FB AB | M? | |
| PLY-080 | Swing applies to the whole score, from a point (a swing text with a feel choice), or one instrument; turning swing off gives straight playback | Impl | FB AB | M? | |
| PLY-081 | Swing is playback-only: written eighths remain unchanged | Impl | REQ Swing; FB C | M? | |
| PLY-082 | Swing handles different tempos and musical contexts | Defective | REQ Swing; FB Y | M? | BUG-001 |
| PLY-036 | Dedicated Basie swing with band roles (drums, horns, rhythm section) | Defective | REQ Swing; FB C; FB R; FB AB | M? | no Basie numbers settled [confirm]; BUG-001, BUG-012 |
| PLY-083 | Swing presets clearly and audibly distinct (Light, Medium, Basie, Heavy) | Defective | FB R; FB Y | M? | BUG-011 |
| PLY-084 | A swing text marking never silently overrides the feel the user chose; precedence explicit and visible | Defective | FB Y | M? | BUG-013 |
| PLY-085 | Swing marking drawn at metronome-mark size | Defective | FB Y | M? | BUG-014 |
| PLY-086 | Compact swing dialog with presets and an "Edit values…" section; saved custom feels | Defective | FB Y | M? | BUG-015 |
| PLY-088 | Jazz turn in Properties shows the score default next to the note's own value | Not impl | FB C; FB T | M? | |
| PLY-060 | Glissando "Slide starts at" (0–90% of the first note) and a "Speed" curve, at score, instrument or passage level; the glide arrives at the next note's onset; ascending and descending; never changes written notes | Partial | REQ ArtPlay; FB C; FB R | M? | |
| PLY-089 | Per-glissando start (percentage or musical position, e.g. "beat 4") stored on that glissando, with score and passage settings as defaults | Not impl | FB C; FB R; FB T | M? | |
| PLY-090 | On-screen glissando timing bar (never printed) | Not impl | FB C; FB R; FB T | M? | |
| PLY-091 | Stepped (chromatic or white-key) glissandos for piano and harp hold the first note, then step in the remaining time; same start control | Not impl | FB C; FB R | M? | |
| PLY-092 | No pitch jumps: per-instrument plug-in bend range; wide glides split into steps when a plug-in can't bend that far | Not impl | FB C; FB R | M? | BUG-030 |
| PLY-093 | Glissandos aim at swung onsets and work with accents and falls on the target; checked with whole, dotted, tied and tuplet notes | Not impl | FB C; FB R | M? | test obligation |
| PLY-002 | Playback and audio-export quality improvements | Partial | BR §5; FB J | M? | BUG-006 → BUG-019, BUG-023 to BUG-028 |
| PLY-020 | Realistic instrument playback overall | Partial | BR §1; FB D; PD | M? | |
| PLY-094 | Realistic big band (saxes especially) through commercial or physical-modelling libraries via VST3 | Limited | FB D; FB AC; OR-T | M? | BUG-038. (OD-933) The owner's own libraries are the priority targets: PLY-175 |
| PLY-095 | Clear message when a plug-in can't load: the file, the reason, what to try | Not impl | FB E; FB R | M? | |
| PLY-096 | Rescan plug-ins | Not impl | FB E; FB R | M? | |
| PLY-097 | Per-plug-in enable and disable; audio and scripting plug-ins listed on one Plugins page | Not impl | FB E; FB H; FB R | M? | |
| PLY-098 | Key switches for articulations in VST3 libraries (staccato, falls, mutes) | Not impl | FB D; FB AC; OR-A; OR-T T-2 | M09, M11 | (OD-933) **owner-requested** (OD-933, OD-934); detailed by PLY-147 to PLY-177; SPEC-064 |
| PLY-099 | Per-instrument level trims for VST3 instruments | Not impl | FB D; FB X; FB AC | M? | |
| PLY-100 | Plain explanation when a third-party sound engine can't play in Jubelle (current: MuseSounds refuses to start outside its own host), shown in Preferences › Sound and the Learning Center, as a quiet status line rather than a start-up warning | Limited | FB D; FB L; FB Y | M? | decided (owner): accepted, no vendor contact. [confirm] wording for Jubelle Next, which has no base-program engine |
| PLY-019 | Native video export (MP4) of the score synchronised with playback, built in, from the normal menus, no plug-in or external application | Partial | BR §3; REQ Video; FB J; FB R | M? | |
| PLY-101 | Video shows static, printed-looking pages on white paper, each filling the frame | Partial | FB J; FB R | M? | BUG-016 |
| PLY-102 | No cursor or interface elements by default; "Show playback cursor" option, off by default | Partial | FB J; FB R | M? | BUG-016 |
| PLY-103 | No title screen: the lead-in is the first page itself, silent for the lead-in time | Not impl | FB J; FB R | M? | BUG-017 |
| PLY-104 | No ending screen ("Made with…" removed); pages change only at page turns | Impl | FB J; FB R | M? | BUG-018 (fixed) |
| PLY-105 | Page choice: single pages, ranges, exclusions, custom order, repeats | Partial | REQ Video; FB J; FB R | M? | logic done |
| PLY-106 | Page-sequence builder: strip of page thumbnails to tick; ordered list to drag; "Add again"; "Remove"; a sentence describing the sequence and its total length; text shortcut such as "2-3, 1, 3" | Not impl | FB J; FB R | M? | |
| PLY-107 | Preview playing the first seconds of each sequence entry | Not impl | FB J; FB R | M? | |
| PLY-108 | Sound follows skipped and repeated pages, with a short (~20 ms) crossfade at each join | Partial | FB J; FB R | M? | BUG-031 |
| PLY-109 | Video audio quality has its own setting, not borrowed from MP3 | Not impl | FB J; FB R | M? | BUG-019 |
| PLY-110 | Automatic WAV-against-MP4 comparison: timing, pitch, sample rate, channels, peak, clipping, loudness, joins | Not impl | FB R | M? | test obligation |
| PLY-111 | Video handles repeats, D.C., D.S., Coda and To Coda | Impl? | REQ Video | M? | [confirm] |
| PLY-112 | Video resolution, frame rate and audio quality customisable; rendered in the background | Impl? | REQ Video | M? | [confirm] |
| PLY-113 | Video export built in: normal menus, no plug-in, no external video application, encoder included | Impl | REQ Video; FB R | M? | [owner-decision] encoder for Jubelle Next (OD-12, LR-10) |
| PLY-114 | Limiter latency of a few milliseconds, with audio and video kept in step | Impl? | FB J | M? | [confirm]; (A-PLAY-001) SPEC-070-R-50, R-60 |

### File handling (FIL)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| FIL-036 | Audio export settings: bit depth (16, 24, 32-bit float), sample rate (32, 44.1, 48, 96 kHz), compressed bit rate; MP3 capped at 48 kHz | Impl | FB J; FB R | M? | [owner-decision] defaults conflict: 17 Nov (24-bit, 48 kHz) vs 18 Nov (44.1 kHz, WAV 32-bit float, FLAC 16-bit, MP3 128 kbps) |
| FIL-040 | Export settings pane scrolls; explanations wrap and are never cut; dialog resizable; checked at 100%, 150% and 200% scaling | Defective | FB J; FB R | M? | BUG-020 |
| FIL-041 | "Bit depth" (WAV, FLAC) and "Bit rate" (MP3, OGG, AAC) labelled separately, each shown only for its formats | Defective | FB R | M? | BUG-021. [confirm] owner's list "16, 24, 48, 96" read as bit depth + sample rate |
| FIL-042 | Exported files actually have the chosen bit depth and sample rate, checked automatically | Not impl | FB R; FB AD | M? | BUG-022 |
| FIL-043 | Velocity-driven instruments don't sound darker in export than in the base program | Defective | FB J | M? | BUG-023 |
| FIL-044 | Safety limiter never crackles: look-ahead, smooth release, never above −1 dBFS, quiet music untouched | Defective | FB J | M? | BUG-024; (A-PLAY-001) SPEC-070 §5.8 |
| FIL-045 | 16-bit exports dithered, repeatably | Defective | FB J | M? | BUG-025 |
| FIL-046 | Exports never clip | Defective | FB J | M? | BUG-026 |
| FIL-047 | Repeated exports of the same score are identical | Defective | FB J | M? | BUG-027 |
| FIL-013 | Compressed audio export through properly licensed encoders (AAC as shipped on 19 Nov lacked its licence notice) | Defective | BR §6 | M? | BUG-005; [owner-decision] formats and encoders for Jubelle Next (D-17, LR-10) |
| FIL-034 | Librarian export: numbered part file names (e.g. "03 Tenor Sax 1.pdf"), an instrumentation list, a set list / folder index | Partial | FB K; FB R | M? | |

### Application experience (APP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| APP-001 | Report a Bug works reliably end to end | Defective | OM 17:43; BR §5; FB N | M? | BUG-004 [confirm] symptom |
| APP-023 | Help › Report a bug…: fields; up to 5 screenshots (PNG/JPEG, max 10 MB each); captures only Jubelle's own window | Defective | BR §3; BR §4; FB O | M? | BUG-004 |
| APP-111 | Report a Bug: optionally attach the score (off by default; the last saved version, read only when ticked) | Impl | FB O | M? | |
| APP-112 | Report a Bug: preview and "What is included" text; creates a ZIP and can show it in its folder; saved locally | Impl | FB O | M? | |
| APP-113 | Report a Bug privacy: removes home folder, user name, paths, file names and score titles, e-mail, tokens and secrets (passwords, API keys, authorization headers, private keys, common token formats); the user's own text keeps its words | Impl | FB O | M? | |
| APP-114 | Report a Bug diagnostics: application, system, hardware, engine, workflow profile, last crash | Impl | FB O | M? | |
| APP-115 | Online submission of bug reports | Not impl | FB O | M? | [owner-decision] channel (OD-17) |
| APP-016 | Big Band template: 5 saxophones, 4 trumpets, 4 trombones including bass trombone, rhythm section (piano, guitar, bass, drums); landscape 11 × 17; designed for 17 instruments | Defective | BR §5; OM 17:31; FB A; FB X | M? | BUG-003; decided (owner): T1 and 1 Dec brief |
| APP-116 | Big Band order: Alto 1, Alto 2, Tenor 1, Tenor 2, Bari; Trumpets 1–4 (B♭); Trombones 1–3 and Bass Trombone; Piano, Guitar, Bass, Drums | Impl-OU | FB X | M? | decided (owner): T1 |
| APP-117 | Big Band grouping: a bracket per horn section; the rhythm section bracketed with a brace on the piano; barlines joined within each section | Impl-OU | FB X | M? | decided (owner): T1 |
| APP-118 | Big Band transpositions: altos and bari in E♭; tenors and trumpets in B♭; guitar and bass sound an octave lower; drums on a five-line staff with a drum-kit map | Impl-OU | FB X | M? | decided (owner): T1 |
| APP-119 | Big Band layout: one system per page (18 staves), readable, room for chord symbols on piano and guitar | Defective | FB X | M? | BUG-003 |
| APP-120 | Big Band spacing: tighter within sections, wider between them, extra room above the rhythm section | Defective | FB X | M? | BUG-003 |
| APP-121 | Big Band: 4–8 bars per system | Defective | FB X | M? | BUG-003 |
| APP-122 | Big Band: long names on the first system, short after; large boxed rehearsal marks; tempo and style text above the saxes | Impl-OU | FB X | M? | |
| APP-123 | Big Band parts: portrait Letter (or A4), multimeasure rests, slashes and chord symbols in the rhythm parts | Impl-OU | FB X | M? | |
| APP-124 | Big Band template judged on real music: sax soli in 16ths and 8ths; brass shouts with accents, marcatos, falls and doits; rehearsal and style text; dynamics in every section; chord symbols with slashes and comping; walking bass; drums with time and fills; a sparse ballad; the densest tutti | Not impl | FB A; FB X | M? | test obligation |
| APP-125 | Big Band template measured (bars per system, systems per page, no overflow, minimum distances); finished only when professionally engraved, readable and practical; the owner's verdict decides | Not impl | FB A; FB X | M? | test obligation |
| APP-126 | The owner's preferred big-band layout is that of their own chart *I Just Might* (Alto Sax 3 and Hand Clap removed) | Delivered (legacy) | OM 17:31; OM 17:41; FB A; FB X | M? | [owner-decision] should Jubelle Next's bundled Big Band template follow it (OD-04) |
| APP-127 | Every template checked: conventional order, transpositions and clefs, names, grouping, grand staves (piano, organ, harp), fit on the page; a new score from it lays out without collisions or overflow | Partial | FB X; BR §5 | M? | BUG-007 |
| APP-067 | Learning Center instrument ranges and transposition reference | Partial | FB L; FB R | M? | |
| APP-130 | Instrument ranges: families as collapsible sections (woodwinds, brass, strings, pitched percussion, keyboards, guitar and bass, voices, other) | Not impl | FB L; FB R | M? | |
| APP-131 | Instrument ranges: ensemble presets read from the templates, in score order (Big Band, Concert Band, Orchestra, Jazz Combo…) | Not impl | FB L; FB R | M? | |
| APP-132 | Instrument ranges: tick instruments in or out and save one's own selection | Not impl | FB L; FB R | M? | |
| APP-133 | Instrument ranges: written and sounding columns; professional and comfortable ranges | Partial | FB R | M? | |
| APP-134 | Consistency pass over every dialog; compact dialogs | Not impl | FB H; FB Y | M? | BUG-036 |
| APP-135 | No visible base-program wording outside legal, file-format and compatibility notices | Partial | FB H; FB Y | M? | BUG-036 |
| APP-136 | Light theme reviewed | Not impl | FB H | M? | BUG-036 |
| APP-031 | Editing at least as responsive as the base program; faster loading, saving, editing, engraving, scrolling and playback | Partial | REQ Perf; BR §4; BR §8; FB M | M? | BUG-032 |
| APP-110 | Baseline timings on the owner's machine (open + PDF, open + MIDI, open + save) for a 39-staff 285-bar orchestral score and an 18-staff 40-bar big-band score | Rule | FB M | M? | baselines for BR §8 benchmarks |

### Workflow profiles (WFP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| WFP-007 | Customisable workflow profiles | Partial | BR §4; FB P | M? | per-profile changes exist; custom profiles later (WFP-008) |

### Arranging tools (ARR)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ARR-069 | Harmonise into a staff that already has notes: "write into another staff" (in addition to leave alone / replace) | Not impl | BBH §1 | M? | owner asked for replace / keep / write elsewhere |
| ARR-070 | Section voicing checks between instruments in Proofread: section spacing and crossings; lead doubled in the wrong octave | Partial | FB K; FB R; FB AD | M? | |
| ARR-071 | Warning when an instrument change (doubling) leaves too little time | Partial | FB K; FB R; FB AD | M? | |
| ARR-072 | "Who is playing" overview per passage in the Timeline | Partial | FB K; FB R; FB AD | M? | |

### Commercial infrastructure (COM)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| COM-011 | Complete third-party licence notices shipped with every release | Defective | BR §6; BR §9 | M? | BUG-005 |

---

## Category 3: Previously planned
Approved or proposed for current Jubelle but not built, items the owner placed "later", and planned test obligations. Live condensing (the owner's final gate) is here.

### Engraving and layout (ENG)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ENG-107 | Apply Part Layout for a range of bars | Planned | FB AB | M? | decided (owner): later |
| ENG-109 | Joint layout costs no more than about 10% extra layout time on a 39-staff score | Planned | FB AA | M? | performance target |

### Playback and audio (PLY)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| PLY-115 | Audio Units plug-ins (macOS) | Not impl | FB E; FB R | M? | |
| PLY-116 | CLAP plug-ins (candidate after VST3) | Planned | FB E; FB R | M? | [owner-decision] priority |
| PLY-117 | LV2 plug-ins (low priority) | Planned | FB E; FB R | M? | |
| PLY-118 | VST2 not supported (no longer licensable) | Limited | FB E; FB R | M? | Rule |
| PLY-119 | No plug-in format is called compatible until it is built and tested | Rule | FB R | M? | |
| PLY-120 | SFZ player (sfizz, BSD-2-Clause) built in, rather than only as a plug-in | Planned | FB AC | M? | [owner-decision] |
| PLY-121 | Free sound libraries recommended to users, not bundled unless redistributable (VSCO 2 CE, VCSL; Virtual Playing Orchestra not bundled; GeneralUser GS bundling is the owner's call) | Planned | FB D; FB AC | M? | decided (owner): P2 recommend, don't bundle non-redistributable. [owner-decision] GeneralUser GS |
| PLY-007 | Other sound-library formats supported where feasible (beyond SoundFont, SFZ and VST3) | Planned | BR §3; FB D; FB AC | M? | [confirm] which formats |
| PLY-122 | Sample-based falls through plug-in libraries with key switches (to investigate) | Planned | FB X; OR-A PR 4–5 | M09, M11 | (OD-933) now required, no longer "to investigate": a sampled fall is selected by the profile and never gets a second synthetic fall, accent or shortening (SPEC-064-R-31 to R-33) |
| PLY-123 | Role-aware Basie model: ride and hi-hat on the drummer curve; horns on a lower ratio, downbeats slightly behind, offbeats with the cymbal; guitar and bass in even quarters (guitar short and light); tempo-dependent placement; tight ensemble, no random timing | Planned | FB R; FB Y | M? | proposal only; owner's listening required [confirm] |
| PLY-124 | Basie horn phrasing in playback only: unmarked quarters short; eighths long except before rests and at phrase ends; last offbeat of a phrase accented and clipped; kicks accented | Planned | FB R; FB Y | M? | [confirm] |
| PLY-125 | Feel characters: Light (soloist-like), Medium (moderate triplet feel), Heavy (shuffle-like, keeps unevenness at speed) | Planned | FB Y | M? | [confirm] |
| PLY-126 | Swing specification grounded in cited public literature (Friberg & Sundström 2002; Datseris et al. 2022; Corcoran & Frieler; Dittmar, Pfleiderer & Müller 2015; Bash; Schuller; Korall; jazz-education guides) | Planned | FB Y | M? | |
| PLY-127 | Research another professional application's published swing controls before finalising; do not lock the 2.5:1–3:1 proposal | Planned | REQ Swing; FB C; FB Y; FB AB | M? | decided (owner): REQ |
| PLY-128 | Swing tested at 80, 120, 160, 200 and 240 bpm with measured ratios, then the owner's A/B listening against reference recordings | Planned | FB Y | M? | test obligation |
| PLY-129 | Recorded tempo drives tempo-dependent swing; tested together | Planned | FB W | M? | |
| PLY-130 | Tempo recording of a chosen passage or the whole score, with a count-in, tapping on a chosen beat unit (quarter, half, whole bar) | Planned | FB W | M? | [confirm] status |
| PLY-131 | Select a stretch of recorded tempo and choose its transition (steady, gradual, curve shape) | Planned | FB V; FB W | M? | |
| PLY-132 | Re-record bars N–M with smooth joins; printed tempo markings untouched; recorded points recognisable so re-recording replaces only them | Planned | FB V; FB W | M? | |
| PLY-133 | Recorded tempo: one tempo per written bar first; repeat-aware later | Planned | FB W | M? | |
| PLY-134 | Tap-driven "follow me" playback with delay calibration on real hardware (later; reliability first) | Planned | FB V; FB W | M? | decided (owner): P6D order |
| PLY-135 | MIDI tap input with delay calibration | Planned | FB V; FB W | M? | |
| PLY-136 | No camera conducting, hand or motion tracking or gesture recognition | Rule | FB V; FB R | M? | decided (owner): tapping only |
| PLY-137 | Hybrid audio: real time where interaction needs it; cached rendering only where safe, invalidated automatically on any change | Planned | FB M | M? | |
| PLY-138 | The owner's listening test: the 40-bar big-band chart and a ballad, judged on tone, dynamics (pp–ff), falls, swing, section blend, CPU and memory | Planned | FB AC | M? | test obligation |
| PLY-139 | Articulation passage overrides applied in MIDI export (not for now; audio export and the saved score keep them) | Planned | FB Z | M? | [owner-decision] when |
| PLY-140 | Dynamic in Properties shows what it plays as (dB relative to mf for this instrument family; read-only) | Planned | FB T | M? | |
| PLY-141 | Properties for falls, doits, scoops, plops, lifts, smears, bends (start, range, length, curve) and other articulations (length, loudness) | Planned | FB T | M? | |
| PLY-087 | Swing marking in Properties: the feel it plays, with a link to Swing settings | Planned | FB T | M? | |

### File handling (FIL)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| FIL-037 | Project files work between Windows and macOS | Planned | REQ §10 Platforms | M? | |
| FIL-048 | MusicXML/Noteflight import tested with the owner's real Noteflight exports | Planned | FB G | M? | test obligation |
| FIL-018 | Compatibility testing with real-world scores; representative score corpus and regression suite | Planned | BR §3; BR §8 | M? | |

### Application experience (APP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| APP-004 | Menu and Properties reorganisation (approved 17 Nov, not implemented) | Not impl | FB H; FB T; FB R | M? | Jubelle Next carries over the principles only (BR §12) |
| APP-137 | Menu principles: a compact set of top-level menus, none nearly empty; submenus for long groups; playback settings grouped; arranging and score-and-parts tools grouped; no duplicate entries; icons beside labels, never replacing them; every command reachable | Not impl | FB H; FB T | M? | decided (owner): 17 Nov |
| APP-138 | Automatic test that no command disappears from the menus | Not impl | FB H; FB T | M? | |
| APP-139 | No separate Arrange menu (arranging commands in Tools submenus); icons on menu titles | Not impl | FB H; FB T | M? | decided (owner) for legacy; [confirm] for Jubelle Next |
| APP-140 | Commands placed: Import scores; Export (PDF, audio, video, MusicXML, MIDI), Drum stems, Parts for the library; Find and Select; Playback setup, Swing, Articulation playback, Repeats, Record tempo, Sound sources status, Reload sounds; Style, Page settings, Engraving presets, Look, Courtesy accidentals, Align and distribute, Stretch, Measures per system, Reset; Linked passages, Chord identifier, Explode, Implode, Realise chord symbols, Fill with slashes, Rhythmic slashes, Transpose; Proofread, Apply Part Layout, Page turns, Prepare parts, Resequence rehearsal marks, Remove empty trailing measures, Condensed score; Voices, Measures, Enharmonic spelling, Regroup rhythms, Unroll repeats, Copy lyrics; Manage plug-ins; Learning Center, Check for updates, About, Accessibility | Not impl | FB T | M? | [confirm] menu placement of Apply Part Layout (FB Z) |
| APP-141 | Layout commands Align and distribute, Stretch, Measures per system, Reset | Inherited? | FB T | M? | [confirm] |
| APP-142 | Contextual Properties: only what belongs to the selection; where a default exists, show both, e.g. "Slide starts at 70 % · score default 0 % · [Use default]" | Not impl | FB H; FB T | M? | decided (owner): 17 Nov |
| APP-143 | One shared multi-level Properties pattern, built once and used everywhere: shows where a value comes from ("set here", "from whole score", "from [instrument]", "default"), lets the user choose the level to edit, highlights set values, has "Use default" | Not impl | FB AD | M? | |
| APP-144 | Properties for a timeline marker (name, play from here, delete), a recorded-tempo point (tempo, remove), a tool-placed page-turn break ("keep as my own break", remove) | Not impl | FB T | M? | |
| APP-145 | Score-wide settings stay central, not in Properties | Not impl | FB T | M? | |
| APP-129 | Templates for further ensembles | Planned | FB A | M? | [owner-decision] which ensembles (OD-03) |
| APP-029 | macOS support (macOS app and disk image) | Not impl | BR §1; REQ §10 Platforms; FB R | M? | [confirm] whether any macOS build was made |
| APP-034 | Web version: research only | Planned | FB U | M? | decided (owner): research only |
| APP-032 | Performance on large orchestral and large big-band scores, and scores with many systems and pages | Planned | REQ Perf; BR §8 | M? | |
| APP-146 | Performance priority: fast, responsive work after startup; a longer launch is acceptable | Planned | FB M | M? | decided (owner): 17 Nov |
| APP-147 | Profile first: opening, editing, note entry and selection, scrolling and zoom, layout, rendering, part switching, large scores, playback start, plug-in loading, audio export, memory, CPU, GPU, disk, save, autosave, recovery, undo and redo | Planned | FB M; FB R | M? | |
| APP-148 | Performance test scores: small, medium big band, large big band or orchestral, articulation- and dynamics-heavy, several plug-ins with playback | Planned | FB M | M? | |
| APP-149 | Background startup preparation with visible status (not loading every plug-in or library) | Planned | FB M | M? | |
| APP-150 | Adaptive performance profiles (Automatic, High Performance, Balanced, Low Resource) that change real settings | Planned | FB M | M? | |
| APP-151 | Editing always ahead of background work; no loss of accuracy, stability or compatibility for benchmark gains | Planned | FB M | M? | |
| APP-152 | Layout and collision rules recomputed only on the systems an edit touches; no slower than the base program on any score | Planned | FB R | M? | |
| APP-153 | Measure opening, saving, part switching and undo/redo on the large scores; frame times while scrolling and zooming; peak memory and leaks across open/close; playback time to first sound, preparation after an edit, CPU, plug-in loading, drop-outs under load | Planned | FB R | M? | |
| APP-154 | Proofread collision checks, using the same overlap definition as layout | Planned | FB W; FB AA | M? | |
| APP-155 | Proofread tests: one score per check with known problems; a clean score with zero findings | Planned | FB W | M? | test obligation |
| APP-157 | Plain-language interface and explanations; the owner is never asked to edit code or run development commands | Rule | FB U | M? | |

### Workflow profiles (WFP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| WFP-008 | User-created custom profiles | Planned | FB P | M? | decided (owner): "later". [confirm] timing |

### Arranging tools (ARR)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ARR-073 | Big Band Harmony test material: ballad, medium and fast swing, fast figures, sustained melodies, chromatic passages, non-chord tones, extended harmony; each section and full band; every method; with and without chord symbols; with existing parts. The owner's listening decides | Planned | BBH §1 | M? | test obligation |
| ARR-074 | Optional extras later: chord suggestion when there are no symbols; voice-leading tie-break; trombone-led closed voicing | Planned | BBH §1; BBH §2.11 | M? | off in v1 (decided). [owner-decision] whether they come later (OD-13) |
| ARR-075 | Later candidate: Drop 3 voicings | Planned | BBH §1 | M? | research and assess |
| ARR-076 | Later candidate: spread five-part brass | Planned | BBH §1 | M? | research and assess |
| ARR-077 | Later candidate: upper-structure triads | Planned | BBH §1 | M? | research and assess |
| ARR-078 | Later candidate: quartal voicings | Planned | BBH §1 | M? | research and assess |
| ARR-079 | Later candidate: clusters | Planned | BBH §1 | M? | research and assess |

### Presentation and condensing (CND)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ENG-017 | Live condensing in the full score (the owner's final gate; replaces the condensed copy) | Not impl | BR §1; BR §3; BR §4; REQ Condensing; CR Goals; FB R; FB Y | M? | decided (owner): condensing spec approved 18 Nov (D-E); live direction |
| ENG-018 | Condensing reversible and controllable at every level: whole score, group, passage, system | Not impl | BR §4; CR Goals | M? | |
| ENG-019 | On/off control: turning condensing off shows every player separately at once and keeps the settings for later | Not impl | REQ Condensing; BR §4; CR Editing | M? | |
| CND-004 | Players of the same instrument share staves automatically wherever readable, and get their own staves back (divisi) where not | Not impl | REQ Condensing; CR Goals | M? | |
| CND-005 | The music is never changed: each player's part stays complete; condensing only changes how it is shown | Not impl | CR Goals; FB Y | M? | |
| CND-006 | Condensing settings and overrides stored with the score; the condensed display itself is never saved, played, exported or put into parts | Not impl | FB Y | M? | |
| CND-007 | Accepted engraving practice: a2/a3, "1."/"2.", chords on one stem, two voices, player labels, divisi staves, staff labels naming the players present | Not impl | CR Goals | M? | |
| CND-008 | Parts are never condensed; a combined part (e.g. "Trumpets 1–2") is a layout with two players and condensing on | Not impl | CR Goals; CR Parts | M? | |
| CND-009 | Live speed: an edit re-condenses only what it touches; ≤ 2 ms added per edit; ≤ 10% added to a full layout of a 39-staff score | Not impl | CR Goals | M? | |
| CND-010 | Default groups: maximal runs of adjacent players in score order with the same instrument type, transposition and staff type | Not impl | CR Groups | M? | |
| CND-011 | Woodwind and brass only by default; strings, keyboards, voices and percussion not condensed | Not impl | CR Groups | M? | |
| CND-012 | Group size 2–4 players; a group of 3–4 uses up to ⌈players/2⌉ staves | Not impl | CR Groups | M? | |
| CND-013 | Horn pairing 1+3 / 2+4 by default, option 1+2 / 3+4 | Not impl | CR Groups; CR Options | M? | |
| CND-014 | Custom groups: split or regroup (e.g. Trumpet 1 alone, 2–4 together) | Not impl | CR Groups | M? | decided (owner): D-E12 groups configurable |
| CND-015 | Transpositions never mixed, except in a concert-pitch layout with an option (off by default) | Not impl | CR Groups | M? | |
| CND-016 | Phrase boundaries: rests of ≥ 1 beat in every player of the group, or a full bar of silence in any one; rehearsal marks, double barlines, key or meter changes, flow starts; manual condensing changes; system starts | Not impl | CR Textures | M? | |
| CND-017 | Texture Tacet: nobody plays → rests (multimeasure rest if the whole system is tacet) | Not impl | CR Textures | M? | |
| CND-018 | Texture Solo: one player plays → that player's music with "1." / "2." | Not impl | CR Textures | M? | |
| CND-019 | Texture Unison a2/a3: identical pitches, rhythms, ties and articulations → one voice with "a2"; differing dynamics prevent a2 | Not impl | CR Textures | M? | |
| CND-020 | Texture Chords: identical rhythms, no crossing, span ≤ an octave (option), compatible articulations, slurs and tuplets → one voice, shared stems | Not impl | CR Textures | M? | |
| CND-021 | Texture Two voices: one voice per player, at most two rhythms, no crossing (option), compatible clefs → upper player stems up, lower stems down | Not impl | CR Textures | M? | |
| CND-022 | Texture Divisi (separate staves) on crossing, several voices in a player, more than two rhythms, incompatible tuplets, too wide a range, lyrics, dense independent markings, staff-specific clef changes | Not impl | CR Textures | M? | |
| CND-023 | Textures chosen in the order Tacet → Solo → Unison → Chords → Two voices → Divisi; for 3–4 players, the fewest staves such that every staff passes a texture | Not impl | CR Textures | M? | |
| CND-024 | Upper player in the upper voice for the whole phrase; rests shared when they coincide; ties and slurs follow their player's voice | Not impl | CR Textures | M? | |
| CND-025 | Smoothing: a phrase shorter than one bar takes its neighbour's texture if it fits; a2 → chords → a2 within a bar becomes chords; labels repeat only at texture changes and system starts | Not impl | CR Textures | M? | |
| CND-026 | Dynamics and hairpins: identical → one, below; different → each by its voice (upper above, lower below) | Not impl | CR Markings | M? | |
| CND-027 | Articulations per note; a2 needs identical articulations | Not impl | CR Markings | M? | |
| CND-028 | Slurs per voice; identical slurs in chord or unison texture drawn once | Not impl | CR Markings | M? | |
| CND-029 | Text and techniques stay with their player; "mute" in one player → divisi or a label "1. mute" | Not impl | CR Markings | M? | |
| CND-030 | Lyrics prevent condensing; ottava per player (different → divisi); cues not condensed | Not impl | CR Markings | M? | |
| CND-031 | Accidentals computed for the shared staff (one accidental state per bar, extra courtesy or cancellation where needed); courtesy rules look at the previous bar of the shared staff | Not impl | CR Accidentals | M? | |
| CND-032 | Each note keeps its own spelling; condensing never respells | Not impl | CR Accidentals | M? | |
| CND-033 | Option "enabled": off for the full score by default; on by the user's choice | Not impl | CR Options | M? | decided (owner): earlier decision. [owner-decision] confirm the default for Jubelle Next (OD-09) |
| CND-034 | Option "families": woodwind, brass | Not impl | CR Options | M? | |
| CND-035 | Option "max chord span": an octave | Not impl | CR Options | M? | |
| CND-036 | Option "allow crossing": no | Not impl | CR Options | M? | |
| CND-037 | Option "phrase rest threshold": 1 beat in all players, or 1 bar in one | Not impl | CR Options | M? | |
| CND-038 | Option "minimum phrase length": 1 bar | Not impl | CR Options | M? | |
| CND-039 | Option "unison label": "a2"/"a3" (or "unis.") | Not impl | CR Options | M? | |
| CND-040 | Option "solo labels": "1."/"2." (or "Solo") | Not impl | CR Options | M? | |
| CND-041 | Option "rests for the silent player": shown in two-voice texture, hidden in solo texture | Not impl | CR Options | M? | |
| CND-042 | Option "staff label style": "Trumpet 1.2" / "Trumpets 1.2" / stacked numbers | Not impl | CR Options | M? | decided (owner): "Tpt. 1.2" style (D-E18) |
| CND-043 | Option "condense when the system is tacet": yes | Not impl | CR Options | M? | |
| CND-044 | Options set per layout and overridable per change | Not impl | CR Options | M? | |
| CND-045 | Player labels at texture changes (a2, 1., 2., "1. 2." in two-voice texture only where not obvious), placed like text with collision avoidance; a2 and divisi labels | Not impl | CR Labels; FB S | M? | |
| CND-046 | Staff labels per system list the players on that staff ("Tpt. 1.2"; "Tpt. 1" and "Tpt. 2" on divisi systems), following long and short naming styles | Not impl | CR Labels | M? | |
| CND-047 | The staff set is fixed per system: a system shows the most staves any part of it needs | Not impl | CR Layout | M? | |
| CND-048 | Bounded re-layout passes (default 3), then the last result is frozen; layout never loops | Not impl | CR Layout | M? | |
| CND-049 | Ties, slurs and hairpins crossing between condensed and divisi systems drawn as continuations | Not impl | CR Layout | M? | fixes BUG-034 |
| CND-050 | Page filling uses real system heights; a group tacet across a whole system becomes one condensed staff with the rest | Not impl | CR Layout | M? | |
| CND-051 | Selection: clicking a note on a condensed staff selects the real note; an a2 note selects both players' notes, Tab cycles between them | Not impl | CR Editing | M? | |
| CND-052 | Edits always change the real music; editing an a2 note asks once per session whether to change both players or only the clicked one (default both) | Not impl | CR Editing | M? | |
| CND-053 | Note input: upper voice → upper player, lower voice → lower player, a solo phrase → the soloist | Not impl | CR Editing | M? | |
| CND-054 | Commands, all undoable and none touching the music: Show players separately (from here); Condense here; Reset to automatic | Not impl | CR Editing | M? | |
| CND-055 | View › Show condensing toggles the view without changing the setting | Not impl | CR Editing | M? | |
| CND-056 | Manual condensing changes anchored to musical time, never bar numbers | Not impl | CR Editing | M? | fixes BUG-033 |
| CND-057 | Playback unaffected; MusicXML and MIDI export the players' music; PDF, print and video export the layout as shown | Not impl | CR Parts | M? | |
| CND-058 | Condensed staves take part in collision avoidance like ordinary staves; condensing labels avoid text | Not impl | FB AA | M? | |
| CND-069 | "Condensed score" command among the score-and-parts tools | Not impl | FB T | M? | |
| CND-059 | Test obligation: no note lost (same time, pitch, duration and spelling reachable from the condensed presentation) | Planned | CR Tests | M? | |
| CND-060 | Test obligation: reversibility (on → off → on identical; music unchanged by toggling) | Planned | CR Tests | M? | |
| CND-061 | Test obligation: golden classification cases (pairs, 3–4 players, smoothing, per-voice markings, shared-staff accidentals) | Planned | CR Tests | M? | |
| CND-062 | Test obligation: layout convergence (bounded passes, deterministic) | Planned | CR Tests | M? | |
| CND-063 | Test obligation: random edit sequences give the same result incrementally as from scratch | Planned | CR Tests | M? | |
| CND-064 | Test obligation: settings and changes survive save and reload, and bars inserted or deleted before them | Planned | CR Tests | M? | |
| CND-065 | Test obligation: visual review set for the owner (big band, wind ensemble, classical orchestra, film score) | Planned | CR Tests | M? | |
| CND-066 | Later: string divisi | Planned | CR Later; CR Groups | M? | designed for, not first version |
| CND-067 | Later: condensing different instruments (e.g. Flute 3 / Piccolo) | Planned | CR Later | M? | |
| CND-068 | Later: three or more voices on one staff | Planned | CR Later | M? | |

### Commercial infrastructure (COM)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| COM-037 | macOS signing with Jubelle's own Developer ID (unsigned or ad-hoc until then) | Planned | FB AD | M? | [owner-decision] cost (DN-09) |
| COM-038 | Credentials (e.g. a video-upload connection) stored in the OS secure store: Windows Credential Manager, macOS Keychain | Planned | FB AD | M? | |
| COM-039 | No release is published until the Windows build passes verification and the owner approves | Rule | FB U; BR §12 | M? | |
| COM-040 | Budget awareness: lean CI; ask before heavy CI use | Rule | FB V | M? | [confirm] |
| COM-041 | Owner setup steps: signing key, crash-report repository, Google OAuth client, arranging source file | Planned | FB U | M? | [owner-decision] (DN-11 for the source file) |
| COM-042 | No bypassing proprietary licensing (MuseSounds, Noteflight); no copying of copyrighted engraving texts | Rule | FB U | M? | |
| COM-043 | A non-technical hands-on checklist for the owner with each feature-complete build; a status audit of every requirement; verification reported in separate steps (code, local tests, builds, owner test); a requirement is done only when the owner confirms it | Rule | FB U; FB V | M? | |
| COM-044 | Builds consolidated into comprehensive builds; no unnecessary builds | Rule | FB U | M? | |
| COM-045 | Honesty rules: no invented owner decisions; tests never weakened; requirements never removed or downgraded; no duplicate implementation of existing functionality | Rule | FB U; BR §5 | M? | |

---

## Category 4: Known bugs and fixes
Symptoms are as reported (black-box). Details, builds, known causes and the Jubelle Next requirement that prevents each are in `BACKLOG_CURRENT_JUBELLE.md` (entry BL-nnn). The "Feature" column names the bug and the feature IDs it affects.

### Bugs (BUG)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| BUG-001 | Swing playback "not right", "worse than it is in MuseScore" (19 Nov release). Affects PLY-001, PLY-016, PLY-024, PLY-036, PLY-082 | Defective | OM 17:31; OM 17:36; FB C; FB N; BR §5 | M? | BL-001. [confirm] exact symptom |
| BUG-002 | Music symbols on the staff "all squished" (19 Nov release). Affects ENG-001, ENG-016, ENG-102 | Defective | OM 17:31; OM 17:36; FB B; FB N; BR §5 | M? | BL-002. [confirm] which fonts, screen and/or PDF |
| BUG-003 | Jazz band template formatting broken. Affects APP-016, APP-119 to APP-121, APP-127 | Defective | OM 17:31; FB A; FB N; BR §5 | M? | BL-003. [confirm] build, symptom |
| BUG-004 | Report a Bug "is also bugged". Affects APP-001, APP-023 | Defective | OM 17:43; FB N; BR §5 | M? | BL-005. [confirm] symptom |
| BUG-005 | 19 Nov release reportedly shipped FDK AAC components without the accompanying licence notice. Affects FIL-001, FIL-013, COM-011 | Defective | BR §6 | M? | BL-006. Legacy remediation is separate (DN-12, LR-13) |
| BUG-006 | Playback and audio-export improvements needed (umbrella; specifics now BUG-019, BUG-023 to BUG-028, BUG-029 to BUG-031, BUG-038). Affects PLY-002 | Defective | BR §5; FB J | M? | BL-018 |
| BUG-007 | Template corrections (umbrella: BUG-003 plus the checks in APP-127). Affects APP-015, APP-127 | Defective | BR §5; FB A | M? | BL-034. [confirm] other templates |
| BUG-008 | Symbol-related issues beyond BUG-002. Affects ENG-016 | Unknown | BR §5 | M? | BL-039. [confirm] none recovered beyond BUG-002 and the swing-marking size (BUG-014) |
| BUG-009 | Issues in the owner's "Reported Issues Backlog (1 Dec 2026)", which the screened brief does not list as read | Unknown | BR §5; inputs/SCREENING.md | M? | BL-040. [confirm] screen that document |
| BUG-010 | Issues from hands-on testing of builds CP1, RB1–RB3, RC1 (documents allowlisted but not yet screened) | Unknown | FB AD (Documents read) | M? | BL-040. [confirm] |
| BUG-011 | Swing presets bunched together at real tempos (10–25 ms apart per offbeat; 212 / 246 / 262 / 277 ms at 160 bpm) and only timing changed. Affects PLY-083 | Defective | FB R; FB Y | M? | BL-007 |
| BUG-012 | "Basie" made offbeats softer, the opposite of big-band phrasing. Affects PLY-036 | Defective | FB Y | M? | BL-008 |
| BUG-013 | A plain "Swing" text in the score silently overrode the feel chosen in the dialog. Affects PLY-084, PLY-080 | Defective | FB Y | M? | BL-009 |
| BUG-014 | Swing marking drawn too small. Affects PLY-085, PLY-037 | Defective | FB Y | M? | BL-010 |
| BUG-015 | Swing dialog too big. Affects PLY-086 | Defective | FB Y | M? | BL-011 |
| BUG-016 | MP4 video shows a black background with a cursor instead of printed-looking pages. Affects PLY-101, PLY-102 | Defective | FB J; FB R | M? | BL-012 |
| BUG-017 | MP4 video starts with a black title screen. Affects PLY-103 | Defective | FB J; FB R | M? | BL-013 |
| BUG-018 | MP4 video ended with a "Made with…" screen. Affects PLY-104 | Fixed | FB J; FB R | M? | BL-014 (regression guard) |
| BUG-019 | "MP4 audio sounds strange"; the video's sound used the MP3 bit-rate setting. Affects PLY-109 | Defective | FB J; FB R | M? | BL-015 [confirm] cause |
| BUG-020 | MP4 / export settings text clipped; pane does not scroll or resize. Affects FIL-040 | Defective | FB J; FB R | M? | BL-016 |
| BUG-021 | Export dialog mixes up bit depth and bit rate; settings shown for formats they don't apply to. Affects FIL-041 | Defective | FB R | M? | BL-017 |
| BUG-022 | Exported files not checked to have the chosen bit depth and sample rate. Affects FIL-042 | Defective | FB R; FB AD | M? | BL-017 |
| BUG-023 | Velocity-driven instruments sound darker in export than in the base program. Affects FIL-043 | Defective | FB J | M? | BL-018 [confirm] observed or preventive |
| BUG-024 | Safety limiter crackles. Affects FIL-044 | Defective | FB J | M? | BL-018 [confirm] |
| BUG-025 | 16-bit exports not dithered / not repeatably. Affects FIL-045 | Defective | FB J | M? | BL-018 [confirm] |
| BUG-026 | Exports can clip. Affects FIL-046 | Defective | FB J | M? | BL-018 [confirm] |
| BUG-027 | Repeated exports of the same score differ. Affects FIL-047 | Defective | FB J | M? | BL-018 [confirm] |
| BUG-028 | Limiter latency must not put audio and video out of step. Affects PLY-114 | Unknown | FB J | M? | BL-018 [confirm] |
| BUG-029 | Falls sounded artificial in an earlier build (reworked). Affects PLY-038, PLY-064, PLY-065 | Fixed? | FB C; FB X | M? | BL-019 [confirm] owner re-test |
| BUG-030 | Glides wider than ±2 semitones can jump in pitch on VST3 instruments. Affects PLY-092 | Defective | FB C; FB R | M? | BL-022 |
| BUG-031 | Video page-sequence audio joins lack short crossfades. Affects PLY-108 | Defective | FB J; FB R | M? | BL-023 |
| BUG-032 | On a 39-staff score one edit costs about 15–20% more than in the base program. Affects APP-031 | Defective | FB M | M? | BL-025 |
| BUG-033 | Condensed copy: manual changes anchored by bar number shift when bars are inserted. Affects CND-001, CND-056 | Defective | CR Current | M? | BL-026 |
| BUG-034 | Condensed copy: ties and slurs across a change between shared and divisi systems are dropped. Affects CND-001, CND-049 | Defective | CR Current | M? | BL-026 |
| BUG-035 | Linked passages showed technical text on screen. Affects ARR-066 | Fixed? | FB Y | M? | BL-027 [confirm] |
| BUG-036 | Visible base-program wording; inconsistent dialogs; light theme not reviewed. Affects APP-134 to APP-136 | Defective | FB H; FB Y | M? | BL-028 |
| BUG-037 | MuseSounds engine refuses to start outside its own host. Affects PLY-100 | Limited | FB D; FB Y | M? | BL-021. Accepted by the owner |
| BUG-038 | Built-in sounds can't give realistic big band (saxes especially). Affects PLY-020, PLY-094, PLY-021 | Limited | FB D; FB AC | M? | BL-020 |

---

## Category 5: New for a professional commercial application
Items new to Jubelle Next: the independent engine and application the owner's 1 Dec brief requires, commercial infrastructure, and the professional baseline. Items marked `(added: professional baseline)` need owner acceptance (OD-01).

### Music notation and editing (NOT)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| NOT-082 | Independent score data model (score, players and instruments, staves, voices, events at musical positions, notation items) designed first, as everything depends on it | New | BR §1; BR §7 | M? | |
| NOT-083 | Independent editing operations with undo and redo for every operation | New | BR §7 | M? | |
| NOT-057 | Unlimited undo history; optionally kept after saving | New | — | M? | (added: professional baseline) [owner-decision] |
| NOT-052 | Contemporary notation: feathered beams, aleatoric boxes, graphic notation | New | BR §3 | M? | (added: professional baseline) [confirm] base program has part of this |
| NOT-084 | Polymetre: different time signatures per staff; local time signatures | New | — | M? | (added: professional baseline) |
| NOT-085 | Harp pedal diagrams, percussion sticking, shape-note noteheads | New | — | M? | (added: professional baseline) [confirm] partly inherited |
| NOT-086 | Step-time entry from an on-screen keyboard or fretboard | New | — | M? | (added: professional baseline) |

### Engraving and layout (ENG)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ENG-041 | Independent engraving, layout and rendering engine | New | BR §1; BR §7 | M? | |
| ENG-111 | SMuFL conformance: glyphs by SMuFL name, font metadata (anchors, bounding boxes, engraving defaults) used for placement | New | BR §3; CLEANROOM §1 | M? | LR-06 |
| ENG-112 | Engraving regression tests against reference images, per font and per template | New | FB X | M? | (added: professional baseline) |
| ENG-114 | Default music font for Jubelle Next | New | DEC DN-07; FB B | M? | [owner-decision] (Bravura provisional; current Jubelle uses Leland) |
| ENG-024 | Optical note spacing with adjustable spacing ratio | New | REQ Engraving | M? | (added: professional baseline) |
| ENG-025 | Vertical justification of staves and systems on the page | New | — | M? | (added: professional baseline) |
| ENG-031 | System dividers | New | — | M? | (added: professional baseline) |
| ENG-036 | Several movements ("flows") in one project, each with its own title and numbering | New | CR Textures | M? | (added: professional baseline) |
| ENG-038 | Print preview; printing to system printers, with booklet and two-sided options | New | BR §3 | M? | (added: professional baseline) |
| ENG-113 | Vector PDF with embedded (subset) fonts and document metadata; archival PDF option | New | BR §3 | M? | (added: professional baseline) |
| ENG-115 | Import a title page from a file designed elsewhere: a PDF (first page, or a page the user chooses), PNG, JPEG or SVG; it **replaces** the generated title page of the full score | New | OR-TP 1, 2 | M08 (storage M03; UI M13, M15) | (OD-942) **owner-requested**; [owner-decision] formats at first, Q-TP-1 (recommended: all four; PDF waits for an approved library if none is approved in time); any PDF, SVG or image library compatible with proprietary distribution, decided at the licensing review `[owner]` (COM-013) |
| ENG-116 | Parts: each part may show the score's imported page, its own imported file, or keep its generated title page (instrument and doublings, ENG-099); the full score and each part are separate (ENG-073) | New | OR-TP 2 | M08 | (OD-942) [owner-decision] Q-TP-2 (recommended: full score ticked, parts unticked with Select all) |
| ENG-117 | The imported page replaces the generated one everywhere the page appears: screen, printing and print preview, PDF export, PNG and SVG page export, the file thumbnail; Jubelle draws no header, footer or page number on it; the music pages follow unchanged | New | OR-TP 2 | M08 | (OD-942) [confirm] page numbering and two-sided layout (SPEC-081) |
| ENG-118 | Vector stays vector: PDF and SVG content goes into PDF export and printing as vector drawing with its own fonts, never rasterised; PNG and JPEG keep their original bytes and full resolution | New | OR-TP 2 | M08 (display-list item M05) | (OD-942) needs an "embedded page" item in SPEC-050/051 |
| ENG-119 | Page size or orientation different from the layout's paper: Fit (whole page, centred), Fill (covers the page, crops, says so) or Centre at original size; never stretched or distorted; a plain warning naming both sizes whenever they differ; the choice is stored and re-applied when the paper size changes | New | OR-TP 2 | M08 | (OD-942) [owner-decision] default Q-TP-3 (recommended: Fit) |
| ENG-120 | The generated title page and its data (title, subtitle, composer, arranger, lyricist, copyright, frames, alignment) are kept while hidden, and still follow metadata edits; "Remove imported title page" restores the original exactly; importing, replacing and removing are each one undo step | New | OR-TP 2 | M08 | (OD-942) |
| ENG-121 | A layout with no separate title page (title printed above the first system): the imported page becomes a new page 1, and what happens to the heading above the music | New | OR-TP 2 | M08 | (OD-942) [owner-decision] Q-TP-4 (recommended: music starts on the next page; heading hidden, kept and restorable; option "Also keep the title above the music") |
| ENG-122 | The imported page never carries scripts or active content: only the static drawing of the chosen page is used; scripts, actions, links, forms, annotations, attached files, media and external references are ignored, never run, never fetched (offline) and never written into an export | New | OR-TP 2; PD | M08 (reading rules M03) | (OD-942) SPEC-010-R-132 |

### Playback and audio (PLY)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| PLY-143 | Independent playback and audio engine | New | BR §1; BR §7 | M? | (A-PLAY-001) SPEC-060, SPEC-070 |
| PLY-021 | Jubelle Next's own default sound set covering every template instrument (the base program's set is not reused) | New | FB AC; BR §1 | M? | [owner-decision] which library (DN-06, OD-07) |
| PLY-145 | VST3 hosting on macOS as well as Windows | New | BR §1; BR §3 | M? | |
| PLY-146 | Plug-in isolation: a crashing plug-in cannot crash Jubelle or lose the score | New | PD | M? | (added: professional baseline) |
| PLY-022 | Expression maps: playing techniques and articulations mapped to library key switches or controllers | New | FB AC; OR-A; OR-T | M09, M11 | (OD-933) **owner-requested** (OD-933, OD-934): no longer a professional-baseline item awaiting OD-01; realised as instrument profiles (PLY-148); covers PLY-098; detailed by PLY-147 to PLY-177 |
| PLY-023 | Humanisation (timing and velocity variation), off by default | New | FB Y | M? | (added: professional baseline). FB Y asks for a tight ensemble with no random timing |
| PLY-028 | Effects per channel and master: reverb, EQ, compression | New | — | M? | (added: professional baseline) [confirm] partly inherited; (OD-937) sidechain inputs are routing edges (PLY-179) |
| PLY-029 | Real-time and step-time MIDI recording | New | BR §3 | M? | (added: professional baseline) |
| PLY-030 | Audio device, buffer size and sample-rate settings; WASAPI and Core Audio; ASIO | New | — | M? | (added: professional baseline) [owner-decision] ASIO (DN-05); (A-PLAY-001) SPEC-070 §5.10 (engine) |
| PLY-032 | Tuning systems and temperaments | New | — | M? | (added: professional baseline) |
| PLY-033 | Playback of ornaments, trills, tremolos, arpeggios and grace notes | New | — | M? | (added: professional baseline) [confirm] inherited; (A-PLAY-001) grace notes SPEC-060; the rest SPEC-062 |
| PLY-035 | Faster-than-real-time offline rendering, including plug-ins | New | — | M? | (added: professional baseline); (A-PLAY-001) SPEC-070 §5.11 (plug-ins: SPEC-075) |
| PLY-144 | MIDI 2.0 input and output where feasible | New | CLEANROOM §1 | M? | (added: professional baseline) |
| PLY-018 | Audio synchronisation: a score aligned to an audio track | New | BR §3 | M? | "where feasible"; [owner-decision] scope |
| PLY-147 | Write the articulation and the instrument performs it: written articulations translated automatically into library key switches and playback instructions through a chosen instrument profile; no custom scripts, hidden staves, grace notes or manual key-switch programming | New | OR-A (message; PR workflow); OR-T T-2 | M09, M11 | (OD-933) owner-requested; SPEC-064 |
| PLY-148 | Instrument profiles: data-driven, one per patch and library version, versioned, no sample or executable content; a further library needs a profile, never an engine change | New | OR-A PR 3, PR 8, OM 3, OM 5, OM 6; OR-T T-1 | M09 | (OD-933) SPEC-064 §5.4 |
| PLY-149 | Profile matching: suggest verified matches, ask when ambiguous, offer manual setup; never assume two patches share keys or that every technique has a sample | New | OR-A PR workflow; OR-T T-1 | M11 | (OD-933) SPEC-064-R-78 |
| PLY-150 | Performance intent at each sounding attack from staff, voice, instrument changes, slurs, technique spans and markings; a fall is selected before its attack; no retrigger on tie continuations; end-of-note triggers | New | OR-A PR 1 | M09 | (OD-933) SPEC-062, SPEC-064 §5.2 |
| PLY-151 | Control events exist only in the playback plan, never in the score, notation exports or ordinary MIDI; deterministic order of same-time events; lead times never move the beat | New | OR-A PR 2, PR 6 | M09 | (OD-933) SPEC-064 §5.3 |
| PLY-152 | Combination resolution (matching combination → attack technique → active span → patch default); compatible modifiers applied separately; never two mutually exclusive switches; unresolved conflicts shown; per-note playback overrides without changing the printed mark | New | OR-A PR 4 | M09 | (OD-933) ~~[owner-decision] model addition ED-02~~ (OD-936) decided: approved in principle, SPEC-001-R-233 (v0.6) |
| PLY-153 | Independent velocity, dynamics and expression: switch velocity separate from the note; configured dynamics, CC1, CC11, volume and pan paths kept; no musical velocities reserved globally; velocity-layer trade-off shown and chosen by the user; no second synthetic accent or shortening | New | OR-A PR 5, OM 4; OR-T T-3 | M09 | (OD-933) ~~[owner-decision] default Q-64-04~~ (OD-936) decided: velocity stays the dynamics path, velocity-selected techniques unmapped unless the user maps them (SPEC-064-R-41) |
| PLY-154 | MIDI CC routing and custom response curves per profile and per instrument | New | OR-T T-4 | M09 (UI M14) | (OD-933) SPEC-064 §5.6 |
| PLY-155 | Switch state tracked per slot; automatic return after temporary techniques; state rebuilt on seek, loop, repeat, restart, patch reload and offline export; pre-roll for the first attack; stop and route change release held switches | New | OR-A PR 6, OM 5 | M09, M10 | (OD-933) SPEC-064 §5.10 |
| PLY-156 | Simultaneous parts: incompatible techniques sharing one switch state detected (including a sustained note under a new attack); independent channels or instances used where configured; documented fallback; never steal a sounding voice; different MIDI channels not assumed to isolate a shared patch | New | OR-A PR 7 | M09 | (OD-933) ~~[owner-decision] fallback Q-64-03~~ (OD-936) decided: keep the sounding note's state (SPEC-064-R-66; SPEC-001-R-229) |
| PLY-157 | Multi-timbral instruments: several score instruments on one plug-in instance (slots and routes) | New | OR-T T-8 | M11 | (OD-933) ~~[owner-decision] model addition ED-04~~ (OD-936) decided: SPEC-001-R-224 to R-230 (v0.6); SPEC-010-R-123 |
| PLY-158 | Multiple audio outputs per plug-in routed to mixer channels; stems per channel | New | OR-T T-8 | M10, M11 | (OD-933) ~~[owner-decision] model addition ED-08~~ (OD-936) decided: SPEC-001-R-224, R-227 (v0.6) |
| PLY-159 | Per-instrument playback transposition (sound only; never notation, switch notes or drum notes) | New | OR-T T-5 | M09 | (OD-933) model addition ED-12; (OD-936) SPEC-001-R-231 (v0.6) |
| PLY-160 | Sample attack compensation (perceived onset on the beat) and plug-in latency compensation | New | OR-T T-6 | M09, M10, M11 | (OD-933) SPEC-064 §5.8 |
| PLY-161 | Intelligent note lengths and transitions: legato by overlap or switch as the patch declares; repeated notes; no double shortening of short samples | New | OR-T T-7 | M09 | (OD-933) SPEC-064 §5.9 |
| PLY-162 | Library drum maps: score kit components to library sounds, outputs and switches; unmapped components never guessed | New | OR-T T-9 | M09, M11 | (OD-933) SPEC-064 §5.13 |
| PLY-163 | Automation of mixer and plug-in parameters over musical time; plug-in effects in the mixer | New | OR-T T-10 | M10, M14 | (OD-933) ~~[owner-decision] scope (ED-13, Q-64-06)~~ (OD-936) decided: mixer volume, pan and plug-in parameters, UI in M14, data per ED-13 (SPEC-064-R-72) |
| PLY-164 | Mapping editor: audition with the prior state restored, manual numeric entry, MIDI Learn from observable input only, timing controls, reset, duplicate, per-project overrides, user presets | New | OR-A PR 8, OM 5 | M09 (UI M14) | (OD-933) SPEC-064 §5.15 |
| PLY-165 | Explain a note's playback: resolved technique, patch, route, switch number, timing and fallback reason; audition the note | New | OR-A PR 9 | M09 (UI M13, M14) | (OD-933) SPEC-064 §5.16 |
| PLY-166 | Missing or mismatched patches: notation stays editable, no guessed notes, unverified switches on an unavailable route suppressed (never heard as bass notes), useful warning, remapping offered | New | OR-A PR 8, PR 9, PR tests | M11 | (OD-933) SPEC-064-R-79 |
| PLY-167 | Reliable preset and project state restoration: embedded versioned profiles, plug-in instances with their named states, routing and assignments saved with the project; kept intact when the plug-in is not installed | New | OR-A PR 8; OR-T T-11 | M03, M11 | (OD-933) SPEC-064 §5.17; SPEC-010; (OD-936) data SPEC-001-R-223 to R-232 (v0.6), format SPEC-010-R-123 to R-126 (v0.7) |
| PLY-168 | Accurate real-time and offline rendering with plug-ins: the same events live and offline; the plug-in's offline mode where supported | New | OR-T T-12; OR-A PR tests | M10, M11 | (OD-933) SPEC-064 §5.18 |
| PLY-169 | Demanding VST3 plug-ins run as fast as possible: plug-in processing on several cores, Jubelle's own overhead budgeted, efficient CPU and memory use | New | OR-V; OR-T T-13 | M11 | (OD-933) SPEC-064 §5.19; SPEC-075; SPEC-900 |
| PLY-170 | Plug-ins configured automatically so that they work as intended, for example a drum plug-in's drum map, through verified profiles applied on confirmation | New | OR-V; OR-T T-1, T-9 | M11 | (OD-933) SPEC-064-R-76, R-78 |
| PLY-171 | Plug-in crash recovery: restart the host, restore the last state, return every patch to the right technique, resume; isolation per instance | New | OR-T T-14 | M11 | (OD-933) SPEC-064 §5.20; SPEC-075 |
| PLY-172 | Compatibility diagnostics and troubleshooting: per-instrument status, verification summary, conflicts, suppressed events, a technique-by-technique test, plan trace; no plug-in states or audio in reports | New | OR-T T-15 | M11 (UI M14) | (OD-933) SPEC-064 §5.21 |
| PLY-173 | User-created, reusable and shareable instrument profiles: create, copy, revise, export and import | New | OR-T T-16; OR-A PR 8 | M09 (UI M14) | (OD-933) [owner-decision] sharing terms (review L-5); (OD-936) downloads: PLY-178 |
| PLY-174 | Performance MIDI export for the current sound setup (with key switches and controllers), separate from ordinary MIDI export, which never contains them | New | OR-A PR 2 | M09 | (OD-933) ~~[owner-decision] default Q-64-05~~ (OD-936) decided: offered, off by default; SPEC-013 |
| PLY-175 | Priority compatibility and acceptance-test targets: the owner's Kontakt 8, Straight Ahead Jazz Horns, Session Horns Pro, Steven Slate Drums, Shreddage 3 Stratus, SINE Player; compatibility matrix with every cell unverified until tested; compatibility never claimed before verification with the actual instrument | Rule | OR-T; OR-A Validation | M11 | (OD-933) test obligation; SPEC-064 Appendix A |
| PLY-176 | No commercial library hard-coded; every library fact only in profiles, from authorised documentation or owner testing, never assumed | Rule | OR-T; OR-A Validation | M09 | (OD-933) SPEC-064-R-01, R-04 |
| PLY-177 | No profile naming a commercial library, vendor or host shipped with Jubelle until the owner's licensing review | Rule | OR-T (monetisation rights) | M22 | (OD-933) [owner-decision] review L-4; (OD-936) stands (SPEC-064-R-118): profiles are downloadable separately (PLY-178), none naming a commercial library ships in the app |
| PLY-178 | Downloadable instrument profiles (presets): Jubelle ships no third-party plug-ins or content; profiles and profile packages are downloaded separately and loading one configures the score to use the plug-in it describes (instance, slots, routes, embedded profiles, assignments, mixer channels, drum mapping; one undo step); install with validation and provenance, versioning and updates that never overwrite the user's edits, removal that never changes a project; data only (no samples, plug-in states, scripts or executable code); no network contact unless the user starts it | New | OD-936 item 2; OR-V; OR-T T-1, T-16 | M09 (engine), M11 (instances), UI M14, hosting M22 | (OD-936) SPEC-064 §5.26; [owner-decision] source, hosting, publisher, naming and signing (licensing review, Q-64-07) |
| PLY-179 | Mixer feedback prevention: a routing connection that could create a loop is never activated, direct or indirect, through instrument channels, plug-in outputs, aux returns, sends before or after the fader, group buses, the master, direct outputs and sidechains; muted, soloed-out, −∞, switched-off, bypassed and delayed connections count; no internal-feedback mode | New | OR-F scope, 1; AP-F ¶1 | M01/M03 (model rule), M10 (engine), M11 (sidechains, plug-in buses) | (OD-937) owner requirement; SPEC-077 §5.1 to §5.3; SPEC-001-INV-059 |
| PLY-180 | A blocked connection is explained: destinations that would loop shown unavailable with a reason; a refused change shows the loop path in red and the proposed connection separately, one plain sentence and the path as text, Cancel / Choose another destination; mix, audio, routing, Undo history and playback unchanged | New | OR-F 1 to 4; AP-F ¶3 | M12 (theme, messages), M14 (mixer and routing view) | (OD-937) SPEC-077 §5.6 |
| PLY-181 | The same check for every way of changing routing: mixer controls, Properties, shortcuts, command search, mapped MIDI controllers, scripts, routing automation (every destination it can select), paste, templates, preset recall, profile packages, undo, redo and history jumps; imported routing presets checked on import and when applied | New | OR-F 5, 6; AP-F ¶3 | M02/M03 (undo, via the model rule), M10, M14, M19 (scripts) | (OD-937) SPEC-077 §5.7; [owner-decision] "Apply the rest" for presets (Q-77-02) |
| PLY-182 | Saved projects and templates validated on open: a connection that would loop is kept inactive (never deleted), explained in a notice and repairable (another destination, turn on when safe, remove); the project opens normally, not as damaged, with no score data lost | New | OR-F 5; AP-F ¶3 | M03 | (OD-937) SPEC-077 §5.8; SPEC-001-R-240; SPEC-010-R-128; [owner-decision] which connection is turned off first (Q-77-01) |
| PLY-183 | Routing changes validated off the audio thread and published all at once at an audio buffer boundary, with revision check and retry, during playback without stopping it; an unvalidated route is never auditioned | New | OR-F 4; AP-F ¶2 | M10 | (OD-937) SPEC-077 §5.5 |

### File handling (FIL)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| FIL-003 | Native Jubelle Next project format (Jubelle's own design) | New | BR §3; BR §7; DEC D-006 | M? | |
| FIL-026 | File-format versioning; warnings when a newer version's file is opened | New | — | M? | (added: professional baseline) |
| FIL-049 | Integrity check on open; damaged files repaired where possible; never silent data loss | New | PD; REQ Perf | M? | (added: professional baseline) |
| FIL-004 | Open scores made in current Jubelle (base-program format) | New | BR §1; DEC DN-04 | M? | [owner-decision] DN-04 (provisional: MusicXML only); LR-05 |
| FIL-052 | MusicXML 4.0 import and export with round-trip tests | New | BR §3 | M? | (added: professional baseline) |
| FIL-053 | Standard MIDI File import and export (types 0 and 1) with tempo, key and time maps | New | BR §3 | M? | (added: professional baseline) |
| FIL-019 | Opus audio export | New | CLEANROOM §1 | M? | (added: professional baseline) |
| FIL-020 | Batch export of score, all parts and combined parts in one step, into the project folders | New | REQ Proj §3 | M? | (added: professional baseline) |
| FIL-021 | MNX import and export when the standard is mature | New | CLEANROOM §1 | M? | (added: professional baseline) [owner-decision] |
| FIL-023 | Optical music recognition (scanned PDF or images) | New | — | M? | (added: professional baseline) [owner-decision] scope |
| FIL-025 | Version history / snapshots of a score | New | — | M? | (added: professional baseline) |
| FIL-054 | The imported title page is embedded in the score file (original bytes; the score never depends on the original file); stored once by content hash however many layouts use it; its source file name (no folder path) and import date shown and saved | New | OR-TP 2 | M03 (storage), M08 | (OD-942) SPEC-010-R-130; file name only, never a path (SPEC-010-INV-03) |
| FIL-055 | Large, damaged, encrypted or malformed files are refused safely with a plain message, limits checked before full reading, and the score is left unchanged; a damaged imported page in a saved file is reported, the generated title page is shown, and nothing is lost silently | New | OR-TP 2; PD; REQ Perf | M03 (limits, load), M08 | (OD-942) SPEC-010-R-131, R-133 |
| FIL-056 | MusicXML and MIDI export are unaffected by an imported title page: the page is not exported, while title, subtitle, composer, arranger, lyricist and copyright are still exported from the score information (FIL-029); importing MusicXML or MIDI never creates an imported title page | New | OR-TP 2 | M04, M08 | (OD-942) |

### Application experience (APP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| APP-002 | Complete, independent user interface (not a copy of the base program's) | New | BR §1; BR §3; BR §12 | M? | UI framework DN-01 [owner-decision] |
| APP-030 | Works fully offline; online services (updates, crash sending, video upload, activation) optional and degrade gracefully | New | FB U; PD | M? | [owner-decision] interaction with activation (OD-20) |
| APP-020 | Accessibility (keyboard-only operation, scalable text, colour contrast) | New | BR §3; BR §7 | M? | [owner-decision] target level |
| APP-039 | Screen-reader support for menus, dialogs and score navigation | New | BR §3 | M? | (added: professional baseline) |
| APP-040 | High-DPI interface; every dialog checked at 100–200% scaling | New | FB R | M? | |
| APP-027 | Customisation beyond workspaces (toolbars, palettes, panels) | New | BR §7 | M? | |
| APP-033 | Repeatable benchmarks on equivalent documents and operations (opening, saving, note entry, editing, undo/redo, engraving and layout, rendering, playback startup, memory, large orchestral, large big band, many systems and pages) | New | BR §8 | M? | |
| APP-051 | Startup time targets (cold and warm) | New | FB M | M? | (added: professional baseline) |
| APP-036 | Command search (find any command by name) | New | — | M? | (added: professional baseline) |
| APP-041 | Split view and several views of one score | New | — | M? | (added: professional baseline) |
| APP-043 | Localisation-ready interface | New | — | M? | (added: professional baseline) [owner-decision] languages |
| APP-045 | Contextual tooltips and in-app tips | New | FB Z | M? | (added: professional baseline) |
| APP-046 | Sample and tutorial scores | New | FB L | M? | (added: professional baseline) |
| APP-047 | Error messages that say what happened and how to recover | New | FB R | M? | (added: professional baseline) |
| APP-048 | Export and print dialogs remember their last settings | New | — | M? | (added: professional baseline) |

### Workflow profiles (WFP)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| WFP-006 | Profiles independently implemented: configurable behaviour only, no copied interfaces, artwork, wording or code | Rule | BR §3; BR §12; LR-08 | M? | |
| WFP-016 | Profile names | New | DEC DN-10 | M? | [owner-decision] keep "MuseScore-style" etc. or neutral names |
| WFP-010 | Profile chosen at first run and switchable at any time | New | — | M? | (added: professional baseline) |
| WFP-015 | Export, import and share profiles | New | — | M? | (added: professional baseline) |

### Arranging tools (ARR)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| ARR-080 | Harmonisation for other ensembles (sax quartet, brass quintet, concert band) | New | — | M? | (added: professional baseline) [owner-decision] |
| ARR-081 | Arranging rules re-specified from the owner's requirements and public arranging knowledge only; the lesson source used for facts only, never copied | Rule | BBH §1; LR-14; LR-15 | M? | [owner-decision] DN-11 source file |

### Presentation and condensing (CND)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| CND-071 | Export both a full (uncondensed) and a condensed PDF of the same score in one step | New | CR Parts | M? | (added: professional baseline) |

### Commercial infrastructure (COM)
| ID | Feature | Current status | Source | Target | Flags |
|---|---|---|---|---|---|
| COM-002 | Windows installer for Jubelle Next | New | BR §7 | M? | |
| COM-003 | macOS installer (disk image), Apple Silicon and Intel | New | BR §7 | M? | DN-13 minimum OS |
| COM-016 | Code signing (Windows) and notarisation (macOS) | New | BR §7 | M? | [owner-decision] cost (DN-09) |
| COM-005 | Activation and licensing | New | BR §4; BR §7; OM 17:47 | M? | [owner-decision] online/offline (OD-20) |
| COM-006 | Subscription licence | New | BR §7; OM 17:47 | M? | [owner-decision] terms, provider (DN-08) |
| COM-007 | Lifetime licence | New | BR §7; OM 17:47 | M? | [owner-decision] terms |
| COM-017 | Trial mode | New | — | M? | (added: professional baseline) [owner-decision] |
| COM-018 | Offline grace period for licence checks | New | FB U | M? | (added: professional baseline) [owner-decision] |
| COM-019 | Licence deactivation and transfer between machines | New | — | M? | (added: professional baseline) [owner-decision] seats |
| COM-021 | Privacy policy; any telemetry opt-in only | New | LR-12 | M? | [owner-decision] |
| COM-022 | End-user licence agreement | New | LR-12 | M? | [owner-decision] legal review |
| COM-024 | Uninstaller that keeps user scores and settings | New | — | M? | (added: professional baseline) |
| COM-009 | Documentation | New | BR §7 | M? | |
| COM-010 | Onboarding (Jubelle's own, plain language) | New | BR §7; FB H | M? | |
| COM-046 | Online bug-report submission channel | New | FB O | M? | [owner-decision] (OD-17) |
| COM-012 | Jubelle Next and current Jubelle remain separate products during development | Rule | BR §1; BR §2 | M? | |
| COM-013 | Only dependencies with reviewed licences compatible with proprietary distribution; dependency and licence register | Rule | BR §9; BR §12 | M? | |
| COM-014 | A corrected build gets a new release version; earlier releases never replaced or deleted | Rule | BR §6; BR §12 | M? | |
| COM-015 | Provenance record for every component (specification, authoring environment, dependencies, licence, history, tests, references); AI involvement and human contributions documented | Rule | BR §9 | M? | |
| COM-047 | Legal-risk register; no legal conclusions presented as guaranteed | Rule | BR §10 | M? | |
| COM-048 | Similarity scan of new code against GPL notation code | New | LR-03 | M? | |
| COM-049 | Release process fails if any shipped component lacks a recorded licence; notices generated from the register | New | BR §6; BR §9 | M? | prevents BUG-005 |
| COM-050 | No purchases, sign-ups, irreversible or public-release actions without the owner's approval | Rule | BR §10; BR §12 | M? | |
| COM-051 | The 19 Nov release remediation is a separate legacy task, not part of Jubelle Next | Rule | BR §6 | M? | DN-12 |

---

## Traceability
Generated from the Source column of the category tables.

### Feature brief (`inputs/screened/feature-brief.md`)
| Section | Title | Inventory IDs |
|---|---|---|
| A | Templates and page formats | APP-015, APP-016, APP-017, APP-018, APP-096, APP-098, APP-101, APP-102, APP-103, APP-104, APP-105, APP-124, APP-125, APP-126, APP-129, BUG-003, BUG-007, ENG-011, ENG-012, ENG-034, ENG-058, ENG-059, ENG-082 |
| B | Fonts | BUG-002, COM-023, ENG-001, ENG-016, ENG-033, ENG-078, ENG-079, ENG-080, ENG-081, ENG-102, ENG-103, ENG-105, ENG-106, ENG-114 |
| C | Swing and jazz playback | BUG-001, BUG-029, BUG-030, NOT-017, NOT-027, NOT-039, NOT-072, NOT-081, PLY-001, PLY-012, PLY-014, PLY-016, PLY-024, PLY-036, PLY-037, PLY-038, PLY-039, PLY-040, PLY-041, PLY-060, PLY-081, PLY-088, PLY-089, PLY-090, PLY-091, PLY-092, PLY-093, PLY-127 |
| D | Instrument sounds, levels and libraries | APP-019, BUG-037, BUG-038, PLY-007, PLY-020, PLY-052, PLY-053, PLY-054, PLY-094, PLY-098, PLY-099, PLY-100, PLY-121 |
| E | Plug-ins | APP-044, PLY-006, PLY-008, PLY-055, PLY-095, PLY-096, PLY-097, PLY-115, PLY-116, PLY-117, PLY-118 |
| F | Repeats, linked passages, courtesy accidentals | ARR-062, ARR-063, ARR-064, ARR-065, NOT-029, NOT-030, NOT-059, PLY-051, PLY-067 |
| G | Projects | APP-012, APP-058, APP-059, FIL-005, FIL-028, FIL-030, FIL-048 |
| H | Interface, plug-ins page, onboarding | APP-003, APP-004, APP-038, APP-061, APP-062, APP-063, APP-065, APP-134, APP-135, APP-136, APP-137, APP-138, APP-139, APP-142, BUG-036, COM-010, PLY-097, WFP-012 |
| I | Updates and crash reports | COM-001, COM-004, COM-008, COM-025, COM-026, COM-028, COM-032, COM-034 |
| J | Export | BUG-006, BUG-016, BUG-017, BUG-018, BUG-019, BUG-020, BUG-023, BUG-024, BUG-025, BUG-026, BUG-027, BUG-028, BUG-031, FIL-001, FIL-010, FIL-011, FIL-012, FIL-036, FIL-038, FIL-039, FIL-040, FIL-043, FIL-044, FIL-045, FIL-046, FIL-047, PLY-002, PLY-019, PLY-027, PLY-061, PLY-075, PLY-076, PLY-101, PLY-102, PLY-103, PLY-104, PLY-105, PLY-106, PLY-107, PLY-108, PLY-109, PLY-114 |
| K | Professional music preparation | ARR-070, ARR-071, ARR-072, ENG-032, ENG-097, ENG-098, ENG-099, ENG-100, FIL-034, NOT-073, NOT-076 |
| L | Learning Center | APP-022, APP-046, APP-067, APP-130, APP-131, APP-132, PLY-100 |
| M | Performance | APP-031, APP-051, APP-110, APP-146, APP-147, APP-148, APP-149, APP-150, APP-151, BUG-032, FIL-008, FIL-015, FIL-016, FIL-024, PLY-137 |
| N | Owner-reported bugs (1 Dec) | APP-001, BUG-001, BUG-002, BUG-003, BUG-004, ENG-001, PLY-001, PLY-016 |
| O | Report a Bug | APP-023, APP-111, APP-112, APP-113, APP-114, APP-115, COM-046 |
| P | Workflow profiles | APP-010, NOT-002, NOT-004, NOT-007, WFP-001, WFP-002, WFP-003, WFP-004, WFP-005, WFP-007, WFP-008, WFP-009, WFP-011, WFP-012, WFP-013, WFP-014 |
| Q | Other features of the 17 Nov build | APP-009, APP-050, APP-064, APP-085, APP-087, APP-088, ENG-049, ENG-074, ENG-075, FIL-033, NOT-049, PLY-009, PLY-057, PLY-070, PLY-071, PLY-072 |
| R | Requirement mapping and Build 1 feedback | APP-004, APP-012, APP-022, APP-029, APP-040, APP-044, APP-047, APP-050, APP-056, APP-063, APP-067, APP-092, APP-106, APP-130, APP-131, APP-132, APP-133, APP-147, APP-152, APP-153, ARR-070, ARR-071, ARR-072, BUG-011, BUG-016, BUG-017, BUG-018, BUG-019, BUG-020, BUG-021, BUG-022, BUG-030, BUG-031, CND-001, COM-004, COM-023, COM-036, ENG-005, ENG-017, ENG-020, ENG-023, ENG-057, ENG-074, ENG-075, ENG-099, ENG-100, FIL-001, FIL-005, FIL-030, FIL-032, FIL-033, FIL-034, FIL-036, FIL-040, FIL-041, FIL-042, NOT-012, NOT-014, NOT-019, NOT-029, NOT-058, NOT-061, NOT-076, PLY-004, PLY-006, PLY-008, PLY-019, PLY-036, PLY-057, PLY-060, PLY-061, PLY-070, PLY-071, PLY-072, PLY-073, PLY-076, PLY-077, PLY-083, PLY-089, PLY-090, PLY-091, PLY-092, PLY-093, PLY-095, PLY-096, PLY-097, PLY-101, PLY-102, PLY-103, PLY-104, PLY-105, PLY-106, PLY-107, PLY-108, PLY-109, PLY-110, PLY-113, PLY-115, PLY-116, PLY-117, PLY-118, PLY-119, PLY-123, PLY-124, PLY-136 |
| S | Engraving and part-preparation standards | APP-049, CND-045, ENG-014, ENG-021, ENG-027, ENG-028, ENG-032, ENG-083, ENG-084, ENG-085, ENG-086, ENG-087, ENG-088, ENG-089, ENG-090, ENG-091, ENG-092, ENG-093, ENG-094, ENG-095, ENG-096, ENG-097, ENG-098, ENG-101, NOT-007, NOT-009, NOT-023, NOT-043, NOT-056, NOT-066, NOT-073, NOT-076 |
| T | Menu and Properties organisation | APP-004, APP-007, APP-021, APP-025, APP-137, APP-138, APP-139, APP-140, APP-141, APP-142, APP-144, APP-145, ARR-064, CND-069, ENG-003, ENG-033, ENG-100, FIL-006, FIL-008, NOT-012, NOT-014, NOT-015, NOT-021, NOT-039, NOT-044, NOT-048, NOT-056, NOT-061, NOT-062, NOT-065, NOT-066, NOT-079, NOT-080, PLY-040, PLY-062, PLY-068, PLY-087, PLY-088, PLY-089, PLY-090, PLY-140, PLY-141 |
| U | Owner's standing rules | APP-030, APP-034, APP-064, APP-109, APP-157, COM-018, COM-029, COM-039, COM-041, COM-042, COM-043, COM-044, COM-045, FIL-038, FIL-039 |
| V | Phase 6 and roadmap decisions | COM-040, COM-043, ENG-022, ENG-074, PLY-057, PLY-059, PLY-131, PLY-132, PLY-134, PLY-135, PLY-136 |
| W | Phase 6 features in detail | APP-009, APP-050, APP-084, APP-090, APP-106, APP-108, APP-154, APP-155, ENG-032, ENG-049, ENG-051, ENG-052, ENG-053, ENG-056, ENG-074, ENG-075, ENG-076, ENG-077, NOT-049, NOT-067, NOT-068, NOT-069, NOT-070, PLY-025, PLY-073, PLY-129, PLY-130, PLY-131, PLY-132, PLY-133, PLY-134, PLY-135 |
| X | Templates, fonts, jazz playback, gain | APP-015, APP-016, APP-058, APP-094, APP-095, APP-096, APP-097, APP-098, APP-099, APP-100, APP-101, APP-102, APP-104, APP-105, APP-116, APP-117, APP-118, APP-119, APP-120, APP-121, APP-122, APP-123, APP-124, APP-125, APP-126, APP-127, APP-128, BUG-029, COM-023, ENG-004, ENG-011, ENG-016, ENG-026, ENG-027, ENG-033, ENG-034, ENG-058, ENG-078, ENG-082, ENG-102, ENG-103, ENG-104, ENG-106, ENG-112, NOT-020, NOT-024, NOT-025, NOT-044, NOT-055, PLY-038, PLY-039, PLY-053, PLY-064, PLY-065, PLY-066, PLY-099, PLY-122 |
| Y | Refinement Phase | APP-059, APP-062, APP-065, APP-093, APP-134, APP-135, ARR-062, ARR-063, ARR-064, ARR-065, ARR-066, BUG-011, BUG-012, BUG-013, BUG-014, BUG-015, BUG-035, BUG-036, BUG-037, CND-005, CND-006, COM-004, COM-008, COM-020, COM-025, COM-026, COM-027, COM-028, COM-029, COM-030, COM-031, COM-032, COM-033, COM-034, COM-035, COM-036, ENG-017, NOT-022, NOT-030, NOT-058, NOT-059, NOT-061, PLY-023, PLY-068, PLY-082, PLY-083, PLY-084, PLY-085, PLY-086, PLY-100, PLY-123, PLY-124, PLY-125, PLY-126, PLY-127, PLY-128 |
| Z | Apply Part Layout, title alignment, articulation playback levels | APP-045, ENG-003, ENG-014, ENG-020, ENG-035, ENG-060, ENG-061, ENG-062, ENG-063, ENG-065, ENG-066, ENG-067, ENG-068, ENG-069, ENG-070, ENG-071, ENG-072, ENG-073, NOT-016, PLY-014, PLY-041, PLY-042, PLY-045, PLY-047, PLY-048, PLY-050, PLY-139 |
| AA | Joint layout system | APP-154, CND-058, ENG-005, ENG-010, ENG-022, ENG-023, ENG-042, ENG-043, ENG-044, ENG-045, ENG-046, ENG-047, ENG-048, ENG-049, ENG-050, ENG-051, ENG-052, ENG-053, ENG-054, ENG-055, ENG-109 |
| AB | Phase 5 playback, Apply Part Layout decisions | ENG-014, ENG-060, ENG-063, ENG-064, ENG-065, ENG-067, ENG-107, NOT-005, NOT-008, PLY-013, PLY-024, PLY-036, PLY-037, PLY-040, PLY-042, PLY-043, PLY-044, PLY-051, PLY-067, PLY-069, PLY-079, PLY-080, PLY-127 |
| AC | Sound libraries | BUG-038, PLY-007, PLY-021, PLY-022, PLY-054, PLY-055, PLY-063, PLY-094, PLY-098, PLY-099, PLY-120, PLY-121, PLY-138 |
| AD | Additional observations | APP-107, APP-143, ARR-070, ARR-071, ARR-072, BUG-010, BUG-022, COM-037, COM-038, FIL-042 |

### Big Band Harmony (`inputs/screened/big-band-harmony-requirements.md`)
| Section | Inventory IDs |
|---|---|
| §1 | ARR-001, ARR-002, ARR-003, ARR-004, ARR-005, ARR-006, ARR-007, ARR-008, ARR-009, ARR-010, ARR-011, ARR-012, ARR-013, ARR-014, ARR-015, ARR-016, ARR-017, ARR-018, ARR-019, ARR-020, ARR-021, ARR-022, ARR-069, ARR-073, ARR-074, ARR-075, ARR-076, ARR-077, ARR-078, ARR-079, ARR-081, NOT-001, NOT-031, NOT-035, NOT-036, NOT-040, NOT-041, NOT-046 |
| §2.1 | ARR-023 |
| §2.2 | ARR-024, NOT-032 |
| §2.3 | ARR-025, ARR-026, ARR-027 |
| §2.4 | ARR-028, ARR-029 |
| §2.5 | ARR-030, ARR-031, ARR-032, ARR-033 |
| §2.6 | ARR-014, ARR-034, ARR-035, ARR-036, ARR-037, NOT-033 |
| §2.7 | ARR-012, ARR-038, ARR-039, ARR-040 |
| §2.8 | ARR-013, ARR-041 |
| §2.9 | ARR-010, ARR-042, ARR-043, ARR-044, ARR-045, ARR-046, ARR-047, ARR-048, ARR-049, ARR-050, ARR-051, NOT-034 |
| §2.10 | ARR-052, ARR-053 |
| §2.11 | ARR-054, ARR-074, NOT-013, NOT-014 |

### Condensing (`inputs/screened/condensing-requirements.md`)
| Section | Inventory IDs |
|---|---|
| Goals | CND-004, CND-005, CND-007, CND-008, CND-009, ENG-017, ENG-018 |
| Current | BUG-033, BUG-034, CND-001, CND-002, CND-003 |
| Groups | CND-010, CND-011, CND-012, CND-013, CND-014, CND-015, CND-066 |
| Textures | CND-016, CND-017, CND-018, CND-019, CND-020, CND-021, CND-022, CND-023, CND-024, CND-025, ENG-036, NOT-006 |
| Markings | CND-026, CND-027, CND-028, CND-029, CND-030, NOT-018, NOT-041, NOT-043 |
| Accidentals | CND-031, CND-032 |
| Options | CND-013, CND-033, CND-034, CND-035, CND-036, CND-037, CND-038, CND-039, CND-040, CND-041, CND-042, CND-043, CND-044 |
| Labels | CND-045, CND-046 |
| Layout | CND-047, CND-048, CND-049, CND-050 |
| Editing | CND-051, CND-052, CND-053, CND-054, CND-055, CND-056, ENG-019 |
| Parts | CND-008, CND-057, CND-071 |
| Tests | CND-059, CND-060, CND-061, CND-062, CND-063, CND-064, CND-065 |
| Later | CND-066, CND-067, CND-068 |

### Owner's 1 Dec brief (sections cited)
| Section | Inventory IDs |
|---|---|
| §1 | APP-002, APP-028, APP-029, COM-012, ENG-002, ENG-017, ENG-041, FIL-004, NOT-082, PLY-003, PLY-020, PLY-021, PLY-143, PLY-145 |
| §2 | COM-012 |
| §3 | APP-002, APP-003, APP-005, APP-006, APP-007, APP-008, APP-010, APP-011, APP-012, APP-014, APP-019, APP-020, APP-021, APP-022, APP-023, APP-039, ENG-002, ENG-003, ENG-004, ENG-006, ENG-007, ENG-008, ENG-009, ENG-010, ENG-011, ENG-013, ENG-015, ENG-016, ENG-017, ENG-038, ENG-111, ENG-113, FIL-003, FIL-005, FIL-006, FIL-007, FIL-008, FIL-009, FIL-010, FIL-011, FIL-012, FIL-014, FIL-015, FIL-016, FIL-017, FIL-018, FIL-052, FIL-053, NOT-002, NOT-003, NOT-004, NOT-005, NOT-006, NOT-007, NOT-008, NOT-009, NOT-010, NOT-011, NOT-012, NOT-013, NOT-015, NOT-016, NOT-017, NOT-018, NOT-019, NOT-020, NOT-021, NOT-022, NOT-023, NOT-024, NOT-025, NOT-026, NOT-027, NOT-028, NOT-052, PLY-003, PLY-004, PLY-005, PLY-006, PLY-007, PLY-008, PLY-009, PLY-010, PLY-011, PLY-012, PLY-015, PLY-017, PLY-018, PLY-019, PLY-029, PLY-145, WFP-001, WFP-002, WFP-003, WFP-004, WFP-005, WFP-006 |
| §4 | APP-015, APP-022, APP-023, APP-031, COM-004, COM-005, ENG-017, ENG-018, ENG-019, FIL-015, FIL-016, NOT-001, NOT-031, NOT-032, NOT-033, NOT-034, NOT-035, PLY-008, WFP-007 |
| §5 | APP-001, APP-016, APP-127, BUG-001, BUG-002, BUG-003, BUG-004, BUG-006, BUG-007, BUG-008, BUG-009, COM-045, ENG-012, PLY-002 |
| §6 | BUG-005, COM-001, COM-011, COM-014, COM-049, COM-051, FIL-001, FIL-013 |
| §7 | APP-013, APP-020, APP-024, APP-025, APP-026, APP-027, COM-002, COM-003, COM-004, COM-005, COM-006, COM-007, COM-008, COM-009, COM-010, COM-016, ENG-041, FIL-003, NOT-028, NOT-082, NOT-083, PLY-143 |
| §8 | APP-031, APP-032, APP-033, FIL-018 |
| §9 | COM-011, COM-013, COM-015, COM-049 |
| §10 | COM-047, COM-050 |
| §12 | APP-002, COM-013, COM-014, COM-039, COM-050, WFP-006 |

---

## Open owner decisions found
Decisions **already recorded** in the inputs are cited on the items (`decided (owner): …`) and are not repeated here. `DN-nn` = already in `DECISIONS.md` Part 1.

| ID | Decision needed | Items | Source |
|---|---|---|---|
| OD-01 | Which `(added: professional baseline)` items (74) the owner accepts into scope | all items so marked | this inventory |
| OD-02 | Audio-export defaults: the 17 Nov choice (24-bit, 48 kHz, MP3 capped at 48 kHz) or the 18 Nov choice (44.1 kHz, WAV 32-bit float, FLAC 16-bit, MP3 128 kbps); and what the list "16, 24, 48, 96" meant | FIL-036, FIL-041 | FB J; FB R |
| OD-03 | Which further ensembles need templates | APP-129 | FB A |
| OD-04 | Should Jubelle Next's bundled Big Band template follow the layout of *I Just Might* (and what is that chart's instrument list after removing Alto Sax 3 and Hand Clap, compared with the 5-sax T1 order)? | APP-016, APP-126 | OM 17:31; OM 17:41; FB A; FB X |
| OD-05 | Swing: no ratios or Basie values are settled. Approve the approach (research another professional application's published controls, literature, measured tests, A/B listening) and later the values; approve or reject the role-aware Basie proposal | PLY-024, PLY-036, PLY-123 to PLY-128 | REQ Swing; FB R; FB Y; FB AB |
| OD-06 | Overlapping articulation passages on one instrument: the later-starting one wins, per articulation (asked, not confirmed) | PLY-041, PLY-045 | FB Z |
| OD-07 | Default sound set for Jubelle Next, bundling (GeneralUser GS; sfizz built in) and LGPL synthesisers (DN-06) | PLY-021, PLY-120, PLY-121 | FB AC; FB D |
| OD-08 | Default music font (DN-07) and which fonts to bundle after licence review (MuseJazz, Finale Maestro/Broadway, Gootville, MScore/Emmentaler, Petaluma, Leland, Bravura…); the F1 wish list | ENG-106, ENG-105, ENG-114 | FB B; FB X |
| OD-09 | Live condensing default for the full score: the recorded "off, on by the user's choice" still right for Jubelle Next? | CND-033, ENG-017 | CR Options |
| OD-10 | Menu structure for Jubelle Next: keep "no separate Arrange menu"; placement of Apply Part Layout | APP-139, APP-140 | FB T; FB Z |
| OD-11 | Opening scores from current Jubelle / the base program's format (DN-04) | FIL-004, FIL-032, FIL-033 | DECISIONS |
| OD-12 | Compressed audio formats and encoders in Jubelle Next (MP3, AAC, OGG, Opus; platform encoders D-17, LR-10); video encoder | FIL-012, FIL-013, PLY-113 | BR §6; FB R |
| OD-13 | Big Band Harmony: do the optional extras come later; order of later candidates (Drop 3, spread five-part brass, upper-structure triads, quartal, clusters); confirm the "no altered 5th under a melody on the 5th or 13th" rule as built | ARR-074 to ARR-079, ARR-038 | BBH §1; BBH §2.7 |
| OD-14 | Keep YouTube publishing in Jubelle Next (an online service under an offline product) | FIL-038, FIL-039 | FB J |
| OD-15 | Workflow-profile names (DN-10) and when custom user profiles arrive | WFP-003 to WFP-005, WFP-016, WFP-008 | FB P |
| OD-16 | Whether Jubelle Next explains unsupported third-party sound engines (MuseSounds) as current Jubelle does | PLY-100 | FB D |
| OD-17 | Report a Bug: online submission channel (current reports are local ZIPs); and the symptom of BUG-004 | APP-115, COM-046, BUG-004 | FB O; OM 17:43 |
| OD-18 | Apply articulation passage overrides in MIDI export, and when | PLY-139 | FB Z |
| OD-19 | CI spending limits for the new repositories | COM-040 | FB V |
| OD-20 | Activation online or offline, trial, seats, offline grace period, reconciled with "works offline" | COM-005, COM-017 to COM-019, APP-030 | BR §7; FB U |
| OD-21 | Payment and licence provider (DN-08), subscription and lifetime terms, EULA, privacy policy | COM-006, COM-007, COM-021, COM-022 | BR §7 |
| OD-22 | Code-signing certificates and Apple Developer ID (DN-09) | COM-016, COM-037 | FB AD |
| OD-23 | UI framework (DN-01) | APP-002 | DECISIONS |
| OD-24 | ASIO on Windows (DN-05) | PLY-030 | DECISIONS |
| OD-25 | Minimum OS versions (DN-13) | COM-003 | DECISIONS |
| OD-26 | Accessibility target level; interface languages | APP-020, APP-043 | BR §3 |
| OD-27 | Scope of audio synchronisation, OMR and MNX | PLY-018, FIL-023, FIL-021 | BR §3 |
| OD-28 | Undo history kept after saving | NOT-057 | — |
| OD-29 | Plug-in format priority after VST3 (CLAP, Audio Units, LV2) | PLY-115 to PLY-117 | FB E |
| OD-30 | The arranging source file (DN-11) | ARR-081, COM-041 | BBH; FB U |
| OD-31 | Harmonisation for ensembles other than big band | ARR-080 | — |
| OD-32 | A scripting plug-in interface in Jubelle Next (current Jubelle has scripting plug-ins) | APP-044 | FB E |

### Items to confirm (not owner choices)
- Screen the allowlisted documents the brief did not read: "Reported Issues Backlog (1 Dec 2026)", Phase 5 Status, Phases 2–4 Report, G2 Report, CP1/RB1/RB2/RB3 checklists, RC1 Results, Web Version Feasibility, Development Roadmap (BUG-009, BUG-010).
- Confirm by black-box observation every `Inherited?` item in category 1.
- Build status of the updater, crash reporting, articulation passage overrides, chord identifier and macOS build (COM-004, COM-008, PLY-014, NOT-014, APP-029).
- Whether the RC2 audio-export findings (BUG-023 to BUG-028) were observed defects or preventive requirements.
