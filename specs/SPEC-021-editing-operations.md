# SPEC-021: Editing operations and note input

| Field | Value |
|---|---|
| ID | SPEC-021 |
| Title | Editing operations and note input |
| Status | **Draft** |
| Version | 0.1 |
| Date | 1 Dec 2026 |
| Authoring session | `sessions/2026-12-01-A-SPEC-020-editing-operations.prompt.md`, fresh specification agent |
| Reviewers | none yet (an agent review is required before "Reviewed (agent)") |
| Inventory items covered | NOT-002, NOT-003, NOT-004, NOT-005, NOT-006, NOT-007 (beam commands), NOT-009 to NOT-013, NOT-015 to NOT-019, NOT-021, NOT-024, NOT-025, NOT-028, NOT-030, NOT-036, NOT-037, NOT-038, NOT-040, NOT-041, NOT-044, NOT-047, NOT-048, NOT-049 and NOT-067 to NOT-070 (selection engine only), NOT-056, NOT-062, NOT-065, NOT-066, NOT-079, NOT-080, NOT-083, NOT-084 (local meters, editing side), NOT-086 (engine side), ARR-059 to ARR-067 (engine side), APP-026 (engine side), PLY-009 (MIDI note input, engine side), WFP-004, WFP-005, WFP-009 (note-input preferences only). Traced in Appendix A. |
| Depends on | SPEC-001 v0.1 (score data model). Interfaces assumed with SPEC-010 (native format: clipboard serialisation) and SPEC-020 (undo, journal, recovery) are stated in §5.8 and marked `[confirm]`. |

## 0. Summary for the owner (plain language)

This document says **exactly what every editing command does to the music**: how notes are entered and changed, what happens to the following music when a note gets longer or is deleted, how copy and paste behave, what a time-signature change does to the bars after it, how transposition chooses spellings, how lyrics and chord symbols are typed, and how your **linked passages** follow each other.

The main choices, and why:
1. **Every command is one complete, undoable step**, and it is worked out without the screen, so it can be tested automatically thousands of times. A command either succeeds completely or changes nothing and tells you why in plain words.
2. **Bars keep their length.** By default, typing or lengthening a note overwrites what follows (as in most notation programs); an **Insert** mode pushes later music along instead. Nothing ever silently falls off the end of the score.
3. **One rhythm-writing engine** decides how a duration is written (split at barlines and beats, tied, rests grouped to show the beat), following the conventions in Elaine Gould's *Behind Bars*. Paste across barlines, time-signature changes, Insert mode and "Regroup rhythms" all use it, so they all write rhythms the same way.
4. **A note that you still see as "the same note" keeps its identity** when you change its pitch or length. Slurs, lyrics, articulations, linked passages and your own layout adjustments stay attached to it.
5. **Spelling is musical.** Typed letters follow the key; MIDI input is spelled from the key and the surrounding notes; transposition keeps intervals exact; respelling acts on what you see (written or concert pitch).
6. **Linked passages** follow your categories (rhythm, durations, articulations, dynamics, slurs and other markings). Each change is copied **in the same undo step**. Notes you changed by hand in a follower are remembered as "your own" and never overwritten until you Re-sync. Where the program cannot follow a change safely (for example, a tuplet that doesn't fit the follower), it **refuses with a message** instead of guessing.

Questions for you are in §24.

---

## 1. Scope and non-goals

### 1.1 Scope
This specification defines, independently of any user interface:
- the **command model**: how a user action becomes one SPEC-001 transaction, the processing pipeline, identity preservation, errors;
- the **selection model** (single, list, range; selection filter; selection after an edit);
- **note input** semantics: the input state, step-time entry (overwrite and insert), re-pitch, MIDI step-time, real-time recording (later milestone), durations, rests, accidentals, intervals, chords, voices, ties, tuplets, grace notes, percussion and tablature entry;
- the **rhythm notation engine** that writes a duration stream as notes, rests and ties under a meter;
- editing existing music: changing durations, deleting, time-shifting, voices (exchange, move), regrouping rhythms, beam commands;
- **copy, cut and paste**, including partial bars, several staves and filtered paste;
- **bar and meter operations**: insert, append, delete, split, join, irregular bars, time-signature changes with re-barring, key and clef changes, removing empty trailing bars, unrolling repeats;
- **transposition** (chromatic, diatonic, by key, by octave), **enharmonic respelling** and automatic spelling;
- **explode and implode**, **slash notation**;
- **chord-symbol entry** (grammar, navigation) and **realisation**;
- **lyric entry** (syllables, hyphens, extenders, verses, elisions, copy lyrics);
- **text, dynamics, tempo and rehearsal-mark entry**;
- **lines and spanners** (creation, extension, deletion) and attachment commands;
- **linked staves** (standard notation plus tablature);
- **linked passages**: creation, propagation by category, "your own" differences, Re-sync, Unlink, bar edits;
- instrument changes and the minimum score-setup operations the edit layer must provide;
- how each command decomposes into SPEC-001 primitives (§21);
- performance targets and test obligations.

### 1.2 Non-goals (and where they go)
| Not defined here | Belongs to |
|---|---|
| Undo/redo stack policy, merging of consecutive typing into one step, the journal, autosave, recovery | SPEC-020 (this spec states the interface it assumes, §5.8) |
| File format, including the on-disk form of clipboard fragments | SPEC-010 (interface assumed, §10.7) |
| Keyboard shortcuts, menus, palettes, Properties panel, mouse gestures, the visual note-input cursor, the on-score linked-passage bracket | SPEC-092 to SPEC-096, SPEC-141 `[confirm numbering]` |
| Drag editing of positions on the page (layout offsets) | SPEC-091 (canvas) and SPEC-03x (layout overrides are SPEC-001 §5.13.6 data) |
| Editing on condensed staves (which real note a click means; the a2 question; voice-to-player routing) | SPEC-083 (this spec only assumes clicks resolve to real model IDs, CR "Editing") |
| Find and Select criteria dialog and saved filters | SPEC-023 / SPEC-096 `[confirm numbering]`; the selection engine it drives is here (§6) |
| Big Band Harmony generation, chord identification algorithm | SPEC-14x (they *apply* their results through §5 commands) |
| Playback meaning of anything (swing, articulations, fermatas, grace-note timing) | SPEC-06x |
| Beam, stem, accidental and rest-position *display* | SPEC-03x (derived; only overrides are edited here) |
| MusicXML and MIDI import | SPEC-011, SPEC-012 (they may reuse the rhythm notation engine, §8) |

**Numbering note:** following the coordinator's correction (1 Dec), this is SPEC-021 to match `ROADMAP.md`. Undo, transactions, the journal and recovery are SPEC-020; the native format is SPEC-010. `ROADMAP.md` lists SPEC-023 (selection, clipboard, Find and Select) and SPEC-141 (linked passages) separately; by commission, the selection model, copy and paste, and the *editing behaviour* of linked passages are specified here, and those later specs should build on this one (their UI, dialogs and panels) rather than redefine it `[confirm]`. (The session prompt file keeps its original name, `…-A-SPEC-020-editing-operations.prompt.md`.)

---

## 2. Inputs used

**Owner requirements (permitted inputs):**
- `inputs/user/2026-11-14 Requirements (authoritative).md` [REQ]: "Defined Linked Musical Passages" (whole section); "Automatic courtesy accidentals" ("Automatically update courtesy accidentals when notes are edited"); "Composition Timeline" ("Markers must remain correctly positioned when measures are inserted, deleted, or rearranged"); "Built-in chord identification"; Performance ("Faster … editing"; "Reduce unnecessary engraving recalculations").
- `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` [BR]: §1, §3 ("Note entry and editing", "Selection, copying, pasting, undo, and redo", "Workflow profiles"), §7 ("Editing operations"; "Note entry and editing interface"), §8 (benchmarks for note entry, editing, undo).
- `inputs/user/2026-12-01 Owner messages (verbatim).md` [OM].
- `inputs/screened/feature-brief.md` [FB], sections F, P, Q, T, U, W, Y, AF, AG (cited by letter).
- `inputs/screened/condensing-requirements.md` [CR], section "Editing".
- `inputs/screened/big-band-harmony-requirements.md` [BBH] §1, §2.10 (spelling).
- `FEATURE_INVENTORY.md` [INV] (draft 1).
- `specs/SPEC-001-score-data-model.md` v0.1 [M] (cited by requirement ID).
- `architecture/ARCHITECTURE.md` [ARCH] §5.2, §5.3, §6; `architecture/BENCHMARKS-AND-TESTING.md` [BT] (B-NOTE, B-EDIT-1..3, property tests); `ROADMAP.md` M02, M13.

**Public literature (facts and conventions restated in our own words):**
- Elaine Gould, *Behind Bars: The Definitive Guide to Music Notation* (Faber Music, 2011) [Gould]: conventions for writing durations so that the beat and the half-bar are visible; rest grouping; ties; tuplets; grace notes; enharmonic spelling; lyrics (syllabification, hyphens, extenders, melismas, elisions); chord symbols; transposing parts; slash notation.
- Kurt Stone, *Music Notation in the Twentieth Century* (Norton, 1980) [Stone]: cross-check of rhythm-grouping and spelling conventions.
- Gardner Read, *Music Notation: A Manual of Modern Practice* (2nd ed., 1969) [Read]: cross-check.
- Fred Lerdahl and Ray Jackendoff, *A Generative Theory of Tonal Music* (MIT Press, 1983) [GTTM]: the metrical hierarchy (strong and weak beats at nested levels), used for the rhythm notation engine (§8).
- David Temperley, *The Cognition of Basic Musical Structures* (MIT Press, 2001) [Temperley]: the "line of fifths" model of pitch spelling, used for MIDI-input spelling (§12.6).
- David Meredith, "The ps13 Pitch Spelling Algorithm", *Journal of New Music Research* 35(2), 2006 [Meredith]; Elaine Chew and Yun-Ching Chen, "Real-Time Pitch Spelling Using the Spiral Array", *Computer Music Journal* 29(2), 2005 [Chew–Chen]: background on context-window pitch spelling (cited for the approach; no code used).
- Mark Levine, *The Jazz Theory Book* (Sher Music, 1995) [Levine]: chord-tone content of chord-symbol qualities and the usual omission of the natural eleventh on major and dominant chords (§14.5).
- W3C Music Notation Community Group, *MusicXML 4.0*: lyric syllabic types (single, begin, middle, end), harmony kinds; used for vocabulary and interchange compatibility only.
- W3C *SMuFL* 1.4: glyph names, where a specific symbol is meant.
- MIDI Association, *MIDI 1.0 Detailed Specification*: note-on/note-off and velocity semantics for MIDI note input.
- Gamma, Helm, Johnson, Vlissides, *Design Patterns* (1994): the command pattern (§5).

**Black-box statements** about other notation programs are general, user-level observations of how common notation programs behave, labelled "(black-box)". No source code of any notation program and no description of any program's internal structures was used. Where the owner asked for a "familiar workflow" (FB U, P), the behaviour is described in our own words as a configurable preference, not as a copy of any program.

---

## 3. Design principles (the reasoning behind the design)

**E1. Commands are pure functions; the transaction is the only way to change music.** [ARCH §5.2; M R-168 to R-173.] A command reads one immutable snapshot plus its parameters (the selection, the input state, user options) and produces a list of SPEC-001 primitives, a new selection and a new input state. It never touches the document directly. This makes every command testable without a UI and makes undo exact (SPEC-001-R-172).

**E2. One user action, one transaction, one undo step.** [M R-173; FB AF "each edit is copied in the same undo step"; ARCH-R-14.] Follow-on work (rest tidying, deletion policies, linked-passage propagation, string assignment repair) is added to the *same* transaction.

**E3. Fixed bar lengths by default; time-shifting only on request.** Most edits in common notation programs (black-box) keep every bar's length: a longer note overwrites what follows; deleting a note leaves a rest. This is safe for ensemble music, where the other staves would otherwise go out of alignment. Insert mode and "delete time" are explicit (§7.3, §9.3).

**E4. Write rhythms by the meter.** [Gould: durations are written so that the beat structure stays readable; GTTM metrical hierarchy.] A single rhythm notation engine (§8) turns sounding durations into notated values, ties and rests. Every command that has to *re-write* rhythms uses it; commands that only *change* one value write exactly what the user asked for.

**E5. Preserve identity for what the user perceives as the same object.** [M R-156, R-157, P3.] A note whose pitch or duration changes keeps its ID; an event split by a barline keeps its ID in its first fragment. Anchors (slurs, lyrics, linked-passage correspondence, own-edit marks, layout overrides, proofread dismissals) therefore survive edits.

**E6. Never guess silently; refuse with a reason.** [FB AG "refused with a message, never guessed"; FB U "Do not invent my decisions"; ARCH P9.] When a command cannot do what was asked (a tuplet would cross a barline; paste would split a tuplet; a link cannot follow), it fails as a whole, with a plain-language message naming the place, or it asks before it starts. Where a command must infer something (e.g. a pitch for a new note in a linked follower), the result is visibly flagged.

**E7. Concert pitch is the truth; the user edits what they see.** [M R-056, R-055.] Pitch input, respelling and transposition read and write the pitch *as displayed* (written or concert, depending on the layout) and convert exactly through the instrument's spelled interval.

**E8. Edits are layout-independent unless they say otherwise.** [M R-114.] Every command declares itself *music*, *layout* (stored only in the active layout) or *style*. An edit in a part changes the shared music.

**E9. Profiles change bindings and preferences, not semantics.** [FB P; WFP-009.] Workflow profiles bind keys to the commands defined here and choose among the *input preferences* listed in §7.12. A profile can never introduce a different meaning of "delete" or "paste".

**E10. Fast enough to feel instant.** [BR §8; BT B-NOTE.] Commands do work proportional to the region they touch, never to the score size (§22).

---

## 4. Concepts and definitions

| Term | Definition |
|---|---|
| **Command** | A named, parameterised editing operation (e.g. `note.enterPitch`, `paste`, `bars.insert`). It has a stable command ID used by the command registry (ARCH §6), profiles, scripting and Report a Bug. |
| **Proposal** | The output of a command's core: primitives + new selection + new input state + messages. A proposal becomes a transaction when the pipeline (§5.2) completes. |
| **Edit class** | `music` (changes shared music), `layout` (changes one layout's data), `style`, `metadata`, `view` (no document change: selection, caret, input state). |
| **Selection** | Application view state describing what the next command acts on (§6). Kinds: none, single, list, range. |
| **Caret** | The note-input position: (flow, staff, voice, Position) plus input state (§7.1). Exists only while note input is active. |
| **Voice stream** | The contents of one voice of one staff over a time span, flattened into an ordered list of *segments* (§8.1). The input to the rhythm notation engine. |
| **Segment** | A span [onset, onset + length) of a voice stream with a payload: a sounding chord (notes with pitches and attachments), a rest, a space, or an **atomic block** (a tuplet or two-note tremolo that must not be divided). |
| **Rhythm notation engine** | The function `notate(stream, bar map, meter map, options)` → voice items, defined in §8. |
| **Overwrite** | Time-preserving editing: content written at a time replaces what was there in the same voice; nothing moves. |
| **Insert (time-shifting)** | Content written at a time pushes later content of the same voice(s) later, up to the **ripple boundary** (§9.3). |
| **Ripple boundary** | The point at which time-shifting stops: the end of the flow, or the end of the first sufficient rest (§9.3). |
| **Fragment** | A self-contained copy of part of a score made by Copy or Cut (M R-164), with a shape (range or list) and provenance (§10). |
| **Destination** | Where a paste lands: (flow, first staff, start Position, voice mapping). |
| **Implicit rest** | A rest created by a command as a side effect (filling the gap after a shortened note, the remains of a deleted note). Distinguished from an **explicit rest** entered by the user in the same command (§8.5). |
| **Displayed pitch** | The pitch as the active layout shows it: concert pitch in a concert-pitch layout; written pitch (with spelling override, octave lines applied) otherwise (M R-055, R-086, R-111). |
| **Linked-passage group, leader, follower, correspondence, own-edit mark** | As SPEC-001-R-131. |
| **Sync category** | One of `rhythm` (note positions and rhythms), `durations`, `articulations`, `dynamics` (dynamics and expression markings), `markings` (slurs, ties and other markings) [REQ Linked]. |
| **Propagation** | Computing and adding the follower primitives that follow a leader change (§19.4). |

---

## 5. Command architecture

### 5.1 Command contract
**SPEC-021-R-001** Every editing command MUST be registered with: a stable command ID; a plain-language name used as the undo-step label (e.g. "Add staccato", "Paste", "Change time signature") [M R-171; ARCH-R-14]; its edit class (E8); its parameters with defaults; and an **enabled predicate** over (snapshot, selection, input state) that is cheap (≤ 50 µs, §22) so menus and toolbars can grey out unavailable commands.

**SPEC-021-R-002** A command's core MUST be a deterministic function of (snapshot, selection, input state, parameters, user preferences). It MUST NOT read the clock, random sources, the layout's positions, or the writer's working state. The same inputs MUST give byte-identical proposals, including allocated IDs (M R-201 item 5). *Exception:* real-time MIDI recording (§7.11) receives timestamps as parameters.

**SPEC-021-R-003** A command that produces no document change (e.g. "Add staccato" to notes that all already have one) MUST NOT create a transaction or an undo step; it MAY update the selection or show a status message.

**SPEC-021-R-004** Commands MUST act on the **music**, never on the presentation: when the user acts on an element shown in a condensed staff, a cue, or a mirror (tablature) staff, the application resolves it to the real model object first (CR "Editing"; M R-020, R-089). Cue notes are not editable as notes; selecting one and pressing an editing key MUST report "Cue notes follow their source; edit them in [source instrument]" and do nothing.

### 5.2 Processing pipeline
**SPEC-021-R-005** Every music-class command MUST be processed in this order, inside one SPEC-001 transaction (M R-170, R-173):

1. **Core**: the command's own primitives (sections 7 to 20).
2. **Rhythm tidy** (§8.5): consolidation of implicit rests and removal of empty secondary voices in the voices the core touched.
3. **Reference repair**: the SPEC-001 deletion policies (M R-161, R-162) for every deleted object, plus the edit-level repairs in this spec (ties whose ends no longer meet, §7.8; string assignments made invalid, §18; written spelling overrides made invalid, M R-055; lyric extenders and spanner ends, §17.4).
4. **Linked-passage propagation** (§19.4), for every link group whose leader passage intersects the regions touched by steps 1 to 3.
5. **Repair of the propagated primitives** (steps 2 and 3 again, limited to follower regions). Propagation does not cascade: a follower change never triggers a further propagation (§19.4, SPEC-021-INV-07).
6. **Validation** (M R-180). On failure, the whole transaction is discarded and the error reported (M R-179); the document, selection and input state are unchanged.
7. **Commit**, producing the change set (M R-171, R-176) with the command's label.

*Reasoning:* a fixed order makes results reproducible and lets each stage be tested alone. Propagation runs after repair so followers see a consistent leader.

**SPEC-021-R-006** Layout-class commands (breaks, element offsets, staff visibility per layout, keep-my-position locks) MUST skip steps 2, 4 and 5, and MUST write only to the active layout's data (M R-114, R-121).

### 5.3 Identity preservation
**SPEC-021-R-007** Commands MUST preserve object IDs according to these rules (E5):

| Situation | Rule |
|---|---|
| Pitch, spelling, notehead, tie, accidental override or any property of a note changes | the note keeps its ID (`Set`) |
| An event's notated value, dots, beam mode, stem, visibility changes | the event keeps its ID |
| An event is **split** into fragments (at a barline, a beat, an insertion point) | the **first** fragment keeps the ID and the event-level attachments that belong to the attack (articulations, ornaments, lyrics, dynamics hosted on it, arpeggio, grace groups *before*); the **last** fragment receives grace groups *after*, the notes' outgoing ties (`tie forward` moves to the corresponding note of the last fragment) and the ends of spanners that ended on the original; fragments are joined by ties (notes) or simply adjacent (rests) |
| Several tied events are **merged** into one (Regroup rhythms, Join bars) | the first keeps its ID and attachments; attachments of the others that are not attack-related (fermata on the last, spanner ends) move to the merged event; attack-related attachments on non-first events are **dropped and reported** (they had no meaning under a tie) |
| A note moves to another voice or staff (move to voice, explode, implode) | a note moved as a whole keeps its ID when it is the only note leaving its chord and the destination receives exactly one copy; otherwise copies get fresh IDs |
| A bar is re-barred (meter change, §11.6) | existing bar IDs are reused in order for the new bars, new IDs allocated for extra bars, surplus bars deleted after their anchors are moved (§11.6.4) |
| Paste, duplicate, explode copies, realise | fresh IDs (M R-164) |

**SPEC-021-R-008** Every time-anchored item whose musical time is unchanged by a command MUST keep its (bar ID, offset) or, if its bar is re-barred, be re-anchored to the Position with the same flow time (M R-038, R-039). *Reasoning:* the owner's timeline, condensing and linked-passage anchors must stay with the music [REQ Timeline; CR "Editing"].

### 5.4 Edit targets in transposed and concert views
**SPEC-021-R-009** Any command that takes a pitch from the user (typed letter, MIDI key, interval, fret, respelling) MUST interpret it as a **displayed pitch** of the staff in the active layout and convert it to concert pitch exactly with the instrument's spelled interval (M R-004, R-056), and with active octave lines removed (M R-086). The result's written spelling MUST equal what the user entered: if the derived written spelling would differ (e.g. because the layout's enharmonic policy prefers another spelling of the written key), the command MUST store a written spelling override (M R-055).

**SPEC-021-R-010** Commands that report pitches in messages MUST use the displayed pitch and say which ("written C5 (sounds B♭4)").

### 5.5 Messages and errors
**SPEC-021-R-011** A command failure MUST produce a SPEC-001 error code (M R-179) plus an **editing reason code** from the table below, a location (bar number and beat as displayed, staff name) and a plain-language message with a suggestion. No IDs or technical text may appear (M R-158; FB Y).

| Reason code | When | Example message |
|---|---|---|
| `X-TUPLET-CROSSES-BAR` | a re-barring, paste or insert would make a tuplet cross a barline (M R-043) | "The triplet in bar 12 would cross the new barline. Change or remove the triplet first, or choose 'Fill the end of the bar with rests'." |
| `X-SPLITS-ATOMIC` | an edit would cut through a tuplet or a two-note tremolo | "This would cut the quintuplet in bar 8 in two." |
| `X-NOT-NOTATABLE` | a duration cannot be written with the allowed values and dots | "That length can't be written as one note; enter it as tied notes." |
| `X-NO-TARGET` | nothing to act on (no next note to tie to, no chord to add to) | "There is no next note at the same pitch to tie to." |
| `X-STAFF-KIND` | content not allowed on the destination staff (M INV-020) | "Drum notes can't be pasted onto the Trumpet staff; 12 notes were left out." (partial: see R-012) |
| `X-INACTIVE-INSTRUMENT` | content would go to an instrument that is not active (M INV-006) | "Bar 30: the player is holding the Flute here. Add an instrument change first." |
| `X-STRUCTURE` | a bar operation would break repeat, volta or jump structure (M INV-035 to INV-037) | "Joining bars 16–17 would remove the start of the 2nd ending." |
| `X-LINK-REFUSED` | a linked follower can't follow (§19.6) | "Trumpet 3 can't follow this change: its bar 5 has a tuplet where Trumpet 1 doesn't. The change was not made. Unlink Trumpet 3 or change it first." |
| `X-RANGE-LIMIT` | a pitch outside C−1…G9 (M INV-025) or alteration beyond ±3 | "That note would be below the lowest possible pitch." |
| `X-VOICE-LIMIT` | voice number above the usable maximum (M R-046, Q-03) | "This staff already uses 4 voices." |

**SPEC-021-R-012** Commands that act on many targets (paste, transpose, add articulation to a selection) MAY complete **partially** only where this spec says so explicitly (e.g. paste of drum notes onto a pitched staff, R-12x in §10). Partial completion MUST be reported with counts and the first five locations, and the report MUST be available afterwards from the undo step's details `[confirm]` (SPEC-020 history entry details).

### 5.6 Selection and input state after a command
**SPEC-021-R-013** Each command MUST define its resulting selection and caret. Default rule: after an edit, select the edited or created musical object(s); after a delete, select the rest(s) or the position left behind; after paste, select the pasted range. When undo or redo restores a document state, the selection that was current before (undo) or after (redo) the command MUST be restored, provided its IDs exist `[confirm]` (SPEC-020 stores the before/after selection with each history step).

### 5.7 Commands on parts and layouts
**SPEC-021-R-014** All music-class commands MUST be available in every layout (full score, part, custom layout) and MUST change the shared music (M R-114). A command that would change music *outside* the active layout's players (e.g. inserting bars, which affects every staff, M R-028) MUST be allowed, and its message MUST say so the first time per session ("Bars were inserted in the full score and every part").

### 5.8 Interfaces assumed with SPEC-020 and SPEC-010 `[confirm]`
**SPEC-021-R-015** This specification assumes from SPEC-020:
- (a) SPEC-020 owns the history: it receives each committed change set with its label and the selection before and after (R-013);
- (b) SPEC-020 MAY **coalesce** consecutive transactions into one history step only for command families that this spec marks *coalescible*: typing characters into one text item or lyric syllable, nudging one element repeatedly with arrow keys within 1 s, and consecutive changes to one Properties field; note entry is **not** coalescible (each entered note or rest is one undo step, as in common notation programs, black-box);
- (c) a **scratch transaction** facility for previews (drag, Big Band Harmony preview, linked-passage creation preview) that is never journalled and never enters history (ARCH §6 canvas "live preview against a scratch transaction");
- (d) every committed transaction is journalled before the next command is processed, with no command-level involvement.

**SPEC-021-R-016** This specification assumes from SPEC-010 a serialised **fragment** form (the native document schema restricted to a fragment plus its provenance header, §10.7) for the clipboard, so that copy and paste between documents and between application instances is exact.

---

## 6. Selection model
*Inventory: NOT-028, NOT-049, NOT-067 to NOT-070 (engine), APP-042 (status data).*

### 6.1 Kinds of selection
**SPEC-021-R-017** A selection MUST be exactly one of (M R-166):
- **none**;
- **single**: one element ID (a note, an event, an attachment, a spanner, a bar, a frame item, a timeline marker…);
- **list**: an ordered set of element IDs of any kinds (Ctrl/Cmd-click in common programs, black-box), with an **anchor element** (the last one added);
- **range**: (flow, start Position, end Position, ordered set of staff IDs, filter). Start and end are **event boundaries** in the union of the selected staves' voices; a range whose start and end are bar starts is a **bar range**, and a bar range covering every staff of the flow is a **system range**.

*Reasoning:* the three kinds match how musicians think: "this", "these", and "this stretch of music in these instruments". A range is defined by time, not by element lists, so it stays meaningful after edits that create or delete elements inside it.

**SPEC-021-R-018** A range's elements MUST be enumerated (M R-166) in time order, then staff order, then voice, then pitch (low to high), and MUST include: events and notes whose onset lies in [start, end); grace groups attached to those events; attachments hosted on them; staff-position attachments at positions in [start, end) on the selected staves; system-position attachments in [start, end) **only if** the range includes the top staff of the layout's system-item staves (M R-112) `[confirm]`; spanners whose start lies in the range (and, for "fully contained" queries, whose end lies in the range too).

**SPEC-021-R-019** Range enumeration MUST NOT include: cue content (derived), mirror staves (their source is used instead), layout-only frame items, timeline markers, or playback passages, unless the filter asks for them explicitly.

### 6.2 Selection filter
**SPEC-021-R-020** A range MUST carry a **filter** with: a set of voices (1–8; default all), and a set of element categories (default all): notes and rests; grace notes; articulations and ornaments; dynamics and hairpins; slurs; ties (as a property of notes: excluding ties means copy/paste and delete leave ties alone); other lines; staff text and expressions; system text, tempo and rehearsal marks; chord symbols and fretboard diagrams; lyrics; fingering and string numbers; breaks and layout spacers (layout data); playback passages; linked-passage markers. [FB W "a selection filter (which voices and element types a range includes)".]

**SPEC-021-R-021** The filter MUST be a property of the selection session (application view state, kept per document window across selections until changed) and MUST be honoured by copy, cut, delete, paste-from-this-selection, transpose (only notes and chord symbols are affected anyway), and the Find and Select engine.

### 6.3 Building and extending selections
**SPEC-021-R-022** The engine MUST provide these selection operations as pure functions (snapshot, selection) → selection, so profiles and UI can bind them:
- select single element; add to / remove from list; toggle;
- extend range to an element or position (Shift-click, black-box); extend by one event, one beat, one bar, to the start or end of the bar, system, flow (time extension) and by one staff up or down (staff extension);
- select bar(s) of a staff; select all in staff; select the whole flow; select all;
- **select similar**: all elements of the same kind (and subkind: e.g. "staccato", "mf", "slur") in the whole score, in the same staff, or within the current range [FB W, black-box baseline];
- convert range → list (all filtered elements) and list → range (the smallest range covering the list's events on their staves);
- **Find and Select** engine: given criteria (element kind, instrument, staff, voice, pitch range written or sounding, duration range, articulation or marking kind, bar range or current selection) combined by AND, return the matching elements as a list selection, a count without selecting, and the combination modes add, replace, subtract, intersect [FB W; NOT-067, NOT-068]. The dialog, saved filters and right-click entries are UI (SPEC-023/SPEC-096).

**SPEC-021-R-023** Range boundaries MUST snap to event boundaries: extending a range by "one event" moves the end to the next event end in the union of selected voices that pass the filter; a range never starts or ends inside an event or an atomic block (tuplet or tremolo container) unless the range lies entirely inside that block. *Reasoning:* a range that cut a note in two would make copy and delete ambiguous.

### 6.4 Selection after edits
**SPEC-021-R-024** After every committed transaction (including undo and redo), the current selection MUST be **remapped** against the new snapshot: deleted IDs are removed from single and list selections; a single selection whose element was deleted becomes the element that replaced it at the same time (e.g. the rest left behind) or none; a range keeps its bar IDs and offsets (clipped to surviving bars; if all its bars are gone, it becomes none). A remapped list that becomes empty becomes none.

### 6.5 Status data
**SPEC-021-R-025** For any selection the engine MUST provide a description for the status bar (APP-042): kind and count ("3 notes, 1 rest"), and for a single note its displayed pitch, duration, voice, bar and beat ("Trumpet 1 · written E5 (sounds D5) · quarter · voice 1 · bar 12, beat 3"). This text is plain language, without IDs.

---

## 7. Note input
*Inventory: NOT-002, NOT-003, NOT-004, NOT-005, NOT-006, NOT-021, NOT-024, NOT-025, NOT-036, NOT-086, APP-026, PLY-009; WFP-004, WFP-005, WFP-009 (preferences).*

### 7.1 Input state
**SPEC-021-R-026** Note input MUST be modelled as a headless **input state machine** in the edit layer (ARCH §6 "input state machine in `edit`"). The input state MUST contain:
- `active` (on/off) and `mode`: `step-overwrite` (default), `step-insert`, `repitch`, `realtime` (later milestone);
- the **caret**: flow, staff, voice (1–8), Position;
- the **current duration**: notated value and dots (0–4) (M R-035);
- the **tuplet context**: a stack of open tuplets the caret is inside, with the remaining space in each;
- `graceMode`: off, or (before|after, acciaccatura|appoggiatura, notated value);
- `chordMode` flags: whether the next pitch adds to the last-entered chord (set by the "add to chord" command variant);
- pending modifiers for the **next** entered event: accidental (when the profile's accidental target is "next note", §7.12), tie (tie the next note to the previous), dot change, articulation set, `rest` flag;
- open spanners being built by entry: slur in progress, hairpin in progress, octave line in progress (each a spanner ID whose end follows the caret);
- the **octave reference**: the displayed pitch of the last entered or selected note on this staff (for letter-name octave choice, §7.4);
- for lyrics, chord symbols and text: the sub-mode and the item being typed (§14, §15, §16).

**SPEC-021-R-027** Starting note input MUST place the caret at: the selected event's onset (single or list selection: its first event), the start of a range, or, with no selection, the first bar shown in the current view on the first staff `[confirm]` (UI supplies "first visible bar"). The voice is the selected event's voice, else voice 1. The current duration is the selected event's notated value, else the last duration used in this document, else a quarter.

**SPEC-021-R-028** Caret movement commands MUST be: next/previous event (in the caret's voice), next/previous bar, next/previous staff (keeping the time, moving to the event that contains the caret's time in the target voice), and voice change (§7.7). Moving the caret MUST NOT change the document.

### 7.2 Step-time entry (overwrite)
**SPEC-021-R-029** In `step-overwrite` mode, entering a pitch (or rest) with current duration D at caret time t in voice v MUST:
1. if t is inside a tuplet context, apply §7.9 rules;
2. compute the span [t, t + D') where D' = D scaled by the enclosing tuplet ratios;
3. **overwrite** that span in voice v: events (or parts of events) of voice v that lie in the span are removed; an event that starts before t and overlaps the span is **shortened** to end at t (its remainder dropped); an event that starts inside the span and ends after it has its **tail kept** as rests (the sounding note does not survive partially overwritten: its remainder becomes an implicit rest, because a note's identity is its attack) `[confirm]`;
4. if t + D' crosses one or more barlines, split the new event at each barline into tied fragments written by the rhythm notation engine (§8) — a rest is split without ties — and continue overwriting in the following bars;
5. if the span would reach beyond the end of the flow, the entered value is **shortened** to end at the end of the flow and the user is told ("Shortened to fit the last bar; add bars to continue") `[confirm]` (alternative: append bars automatically, Q-21-02);
6. if voice v does not exist in the bar, create it: the parts of the bar outside the span become **rests** (preference `secondaryVoiceFill = rests | spaces`, default rests, Gould: when two voices share a staff each voice normally shows its rests while the other plays);
7. advance the caret to t + D' (the next event boundary after the new event);
8. set the octave reference to the entered pitch.

*Reasoning:* overwrite keeps every bar full and every staff aligned (E3); this is also how common notation programs behave by default (black-box).

**SPEC-021-R-030** Entering a value that overwrites **part of an atomic block** (a tuplet or a two-note tremolo that starts before t or ends after t + D') MUST fail with `X-SPLITS-ATOMIC`, unless the block lies entirely inside the span (then the whole block is replaced).

**SPEC-021-R-031** Entering a pitch on a **bar rest** treats the bar rest as a sequence of rests filling the bar (written by §8), then overwrites as above.

### 7.3 Step-time entry (insert)
**SPEC-021-R-032** In `step-insert` mode, entering an event of duration D' at caret time t in voice v MUST **insert** it: the content of voice v from t to the ripple boundary (§9.3) is shifted later by D'; the shifted content is re-barred by the rhythm notation engine (§8), atomic blocks moved whole (`X-TUPLET-CROSSES-BAR` if a moved tuplet would cross a barline); content pushed past the ripple boundary MUST NOT be lost: if the boundary is the end of the flow, bars are **appended** to the flow (in all staves, bar rests elsewhere) to hold it. Other voices and other staves are not shifted unless the preference `insertScope = voice | staff (all voices) | selected staves` says so (default `voice`, `[confirm]`, Q-21-03).

### 7.4 Pitch entry by letter name
**SPEC-021-R-033** Entering a letter (A–G) MUST produce the displayed pitch with that letter and:
- **alteration**: the key signature's alteration for that letter at the caret position on this staff (displayed key: written key on transposed staves, M R-111); then a pending accidental (§7.5) replaces it. The preference `letterUsesBarAccidentals` (default **off**, `[confirm]`) makes the alteration follow an accidental already written on the same letter and octave earlier in the bar instead;
- **octave**: the octave that puts the new pitch **closest** (fewest diatonic steps) to the octave reference; at equal distance (a fourth up versus a fifth down cannot tie; a tritone-like diatonic tie occurs only between a fourth and a fifth of different directions when counting steps — the step count is decisive: up to 3 steps up or down) the rule is: choose the direction with ≤ 3 diatonic steps; if both are 3 steps away… impossible by construction (7 letters), so the rule is total. With no reference (first note of a staff), use the octave of the staff's middle line region: the octave placing the note nearest the staff's middle line under the current clef.

*Reasoning:* choosing by diatonic step distance (a fourth or less) matches the way musicians hear a letter name as "the nearest one", and is total and deterministic.

**SPEC-021-R-034** Commands MUST exist to move the **last entered or selected** note(s) up or down an octave, and an input preference `octaveModifierOnEntry` (a held modifier key adds an octave up or down on entry, profile-bound) MAY be offered.

### 7.5 Accidentals and pitch adjustment
**SPEC-021-R-035** Accidental commands (double flat, flat, natural, sharp, double sharp; quarter-tone accidentals where the staff allows, NOT-051) MUST set the displayed alteration of the target note(s) while keeping their **letter** and octave. The target is, by preference `accidentalTarget` (§7.12): `next` (pending for the next entered note; Jubelle default `[confirm]`) or `last` (the last entered/selected note; the Finale-style profile, FB P "accidentals apply to the selected note").

**SPEC-021-R-036** "Pitch up/down a semitone" MUST change the semitone pitch by ±1 and choose the new spelling by the **spelling rule for chromatic steps**: moving up, prefer (1) the diatonic letter of the key if the result is diatonic in the key, else (2) a sharp spelling of the same letter if the note's current letter had no flat, else (3) natural of the current letter (removing a flat); moving down, the mirror (flats). When the result would need a double accidental, use the neighbouring letter. *Reasoning:* chromatic lines are conventionally spelled with sharps ascending and flats descending [Gould, spelling of chromatic passages; BBH §2.10 "descending chromatic lines in flats"].

**SPEC-021-R-037** "Pitch up/down diatonically" MUST move the note one letter up or down and take that letter's key-signature alteration (displayed key).

**SPEC-021-R-038** Changing pitch of a note MUST keep its ID, ties (when the tied partner is re-pitched too; see §7.8), articulations and attachments. A pitch change on the first note of a **tie chain** MUST apply to every note in that chain (the chain is one sound).

### 7.6 Intervals and chords
**SPEC-021-R-039** "Add interval above/below" with a diatonic number n (2nd to 9th, unison and octave included; FB P "1–8 add intervals above, Shift+2–9 below") MUST add to the target chord a note n−1 diatonic steps above (or below) the chord's **top** (or **bottom**) note, with the key-signature alteration of the new letter (displayed key). A variant with an explicit **quality** (major, minor, perfect, augmented, diminished) MUST produce the exactly spelled interval (M R-004).

**SPEC-021-R-040** "Add pitch to chord" (letter with the add-to-chord variant, or a MIDI note held with the chord) MUST add the pitch to the last entered event **without advancing** the caret; octave chosen nearest to the chord's *last added* note.

**SPEC-021-R-041** Adding a note whose spelled pitch is already in the chord MUST do nothing and report it (M INV-018). Adding a note with the same semitone pitch but a different spelling (e.g. F♯ and G♭) MUST be allowed (unisons of different spellings are legitimate in close voicings).

**SPEC-021-R-042** Entering a pitch onto an existing chord in `step-overwrite` mode replaces the whole chord (R-029). Deleting a note from a chord is §9.2.

### 7.7 Voices
**SPEC-021-R-043** Switching the caret to voice v (1–8; usable maximum per Q-03 of SPEC-001, at least 4) MUST NOT change the document. The first entry in voice v of a bar creates the voice per R-029 step 6. Secondary voices MUST get default stem directions (odd voices up, even down) as derived display (SPEC-03x); entry does not store a stem override.

**SPEC-021-R-044** Entry in voice ≥ 2 MUST NOT change voice 1.

### 7.8 Ties
**SPEC-021-R-045** "Tie" with a note or chord selected (or the last-entered event in input mode) MUST:
- for each selected note, find the **tie target**: a note with equal semitone pitch (M INV-026) in the event of the **same voice** that starts exactly where the note's event ends (crossing a barline as needed); if none, in **another voice of the same staff** at that time (M R-057 allows cross-voice ties); set `tie forward` (M R-054);
- in input mode, if no target exists, **enter** a new event with the current duration at the caret containing the same pitches and tie to it (common behaviour, black-box: "tie" extends the note);
- if no note of the selection has a target and not in input mode, fail with `X-NO-TARGET`.

**SPEC-021-R-046** Pending tie (R-026): the next entered note(s) are tied from the matching pitches of the previous event.

**SPEC-021-R-047** "Laissez vibrer" MUST set `tie forward = laissez-vibrer` on the selected notes.

**SPEC-021-R-048** "Tie into ending" MUST, for selected notes at the start of a volta other than the first, set `tie-from-elsewhere` (M R-054) when a note of the same pitch ends at the end of the bar before the first volta of the group. This answers SPEC-001 Q-15 provisionally `[confirm]`: the source note keeps its normal tie into the first ending; the later endings' notes carry the incoming flag; playback treats the flagged note as a continuation when reached from that bar (SPEC-06x).

**SPEC-021-R-049** After any command, a tie whose source and target no longer satisfy M INV-026/INV-027 (pitch changed on one side, events no longer adjacent) MUST be **removed** in the reference-repair stage (R-005 step 3), except that re-pitching a note re-pitches its whole tie chain (R-038), so ordinary re-pitching never breaks ties.

### 7.9 Tuplets
**SPEC-021-R-050** "Create tuplet a:n" (a actual in the time of n normal; presets 3:2, 5:4, 6:4, 7:4, 2:3, 4:3, and custom) applied to an event of duration D (or at the caret with the current duration D in input mode) MUST:
1. require the event to lie within one bar and not be part of another atomic block except as a nested member (nesting is allowed to SPEC-001-R-042's limit);
2. set the tuplet's **unit** = D / n; fail with `X-NOT-NOTATABLE` if D / n is not a notated value with ≤ 1 dot `[confirm]`;
3. replace the event with a tuplet container whose content is: the original event's content (chord or rest) with notated value = unit, followed by rests filling the remaining (a − 1) units (written as rests of value unit, consolidated by §8 within the tuplet);
4. in input mode, push the tuplet onto the tuplet context with the caret at its first member and the current duration set to the unit.

**SPEC-021-R-051** Inside a tuplet context, an entered value whose scaled length exceeds the space left in the innermost tuplet MUST be **shortened to fit** and the user told; the caret then leaves the tuplet (context popped) when its space is used up. *Reasoning:* the alternative (splitting the value across the tuplet boundary) produces a value that means different lengths on each side, which musicians do not write.

**SPEC-021-R-052** "Remove tuplet" MUST replace the tuplet with the rhythm-notation-engine rendering of a single segment of its logical duration: a **rest** if the tuplet holds only rests, else the **first sounding chord** of the tuplet held for the whole duration `[confirm]` (alternative: always a rest), keeping that chord's IDs.

**SPEC-021-R-053** Changing the ratio or unit of an existing tuplet whose content still fits the new `actual × unit` MUST keep its content and IDs; otherwise fail with `X-NOT-NOTATABLE` with a suggestion to remove and recreate.

### 7.10 Grace notes
**SPEC-021-R-054** "Add grace note (acciaccatura | appoggiatura, value, before | after)" MUST add a chord with the given pitch(es) to the selected event's grace group of that side (creating the group, M R-052); in input mode with `graceMode` on, each entered pitch adds a grace chord to the *before* group of the event at the caret (in order) without advancing time; leaving grace mode returns to normal entry. A grace note entered at the end of a bar with no following event attaches *after* the last event (M R-052).

**SPEC-021-R-055** Deleting the principal event of a grace group (turning it into a rest) MUST move a *before* group to the next chord in the same voice if the deletion leaves a rest at the same onset `[confirm]`, else delete the group and report. *Reasoning:* rests do not take grace notes in conventional notation; silently deleting grace notes would lose the user's music.

### 7.11 MIDI and other input devices
**SPEC-021-R-056** **MIDI step-time**: a MIDI note-on (MIDI 1.0 note number, velocity ignored for notation; M R-054 velocity override is not set) MUST be treated as a pitch entry with spelling by §12.6. Notes whose note-ons arrive while at least one earlier key is still held MUST form **one chord** (entered when the last key is released), so chords can be played naturally. A configurable **chord window** (default 0: hold-based) MAY be offered.

**SPEC-021-R-057** In `repitch` mode and with MIDI, the same chord rule applies.

**SPEC-021-R-058** **On-screen keyboard and fretboard** (NOT-086) MUST call the same pitch-entry commands (fretboard: string and fret, §18.2).

**SPEC-021-R-059** **Real-time recording** (later milestone, PLY-009) SHOULD be specified fully in a later revision; this revision fixes its contract: input = timestamped note-on/off events, the tempo map (or a click), a quantisation grid (smallest value and allowed tuplets), a split point or voice-assignment rule for keyboard staves; output = one transaction per take, produced by quantising onsets and offsets to the grid, merging overlapping notes into chords or voices (notes overlapping in time with different onsets go to voice 2), and writing the result through the rhythm notation engine (§8). Overwrite semantics apply to the recorded span.

### 7.12 Input preferences (bound by workflow profiles)
**SPEC-021-R-060** The following **input preferences** MUST exist, be stored in user settings per profile (FB P "note-input preferences"; WFP-009), and be the only way profiles change input behaviour (E9):

| Preference | Values | Jubelle default `[confirm]` | Profile notes (black-box approximations, FB P) |
|---|---|---|---|
| `accidentalTarget` | next, last | next | Finale-style: last |
| `durationKeyFirst` | duration chosen before pitch (yes) | yes | all |
| `spaceEntersRest` | Space enters a rest of the current duration | off | Noteflight-style: on |
| `letterUsesBarAccidentals` | on, off | off | — |
| `secondaryVoiceFill` | rests, spaces | rests | — |
| `insertScope` | voice, staff, selected staves | voice | — |
| `autoAdvanceAfterChordAdd` | on, off | off | — |
| `restEntryKeepsCaret` | on, off | off | — |
| `midiChordWindowMs` | 0 (hold-based) to 200 | 0 | — |
| `playNoteOnEntry` | on, off | on | — |
| `tieExtendsInInput` | on, off (R-045) | on | — |
| `appendBarsAtEnd` | ask, always, never (R-029 step 5) | never (shorten and tell) | — |

### 7.13 Rests, percussion and repitch
**SPEC-021-R-061** Entering a **rest** follows R-029 with a rest payload; rests entered this way are *explicit* (§8.5).

**SPEC-021-R-062** **Repitch mode** MUST keep every rhythm and change only pitches: each entered pitch (or chord) replaces the pitches of the next **sounding** event at or after the caret in the caret's voice (rests are skipped; tie chains count as one event and are re-pitched whole), keeping event IDs, durations and attachments, and keeps notes' IDs where the count of notes is unchanged (pitch `Set`), otherwise replaces notes. The caret then moves to the next sounding event.

**SPEC-021-R-063** **Percussion entry** on a staff of an instrument with a drum kit: entry shortcuts are the components' entry letters (M R-025); an entered component goes to the component's **default voice** (M R-025) unless the user has chosen a voice explicitly in this input session; several components entered with the add-to-chord variant form one chord (distinct (component, variant), M INV-018). Pitched entry commands are disabled on percussion staves.

