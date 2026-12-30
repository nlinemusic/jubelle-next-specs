# Jubelle Next: Feature Inventory

Status: **Draft 0 (incomplete), session A1, 1 Dec 2026.** Not yet reviewed. Not owner-approved.

## Read this first: what this draft is based on

Session A1 was commissioned to screen the owner's allowlisted project documents and build this inventory from them. **The session had no tool that can read the owner's claude.ai project documents**, so none of the allowlisted documents were read. In particular, the authoritative requirements of 14 Nov 2026 were not read and are not yet in `inputs/user/`.

This draft is therefore built only from:

| Key | Source |
|---|---|
| `BR §n` | `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` (owner, 1 Dec 2026), section n |
| `OM hh:mm` | `inputs/user/2026-12-01 Owner messages (verbatim).md` (owner, 1 Dec 2026), message time |
| `TITLE` | The **title only** of an allowlisted project document, as listed in `inputs/SCREENING.md`. The title suggests the topic exists; nothing about its content is known. |
| `PD` | The owner's project description of the claude.ai project (offline use, reliability, crash preservation, realistic playback), as shown to the session. |
| `A1` | The session A1 commission (`sessions/2026-12-01-A1-screening-and-inventory.prompt.md`), which names requirement topics (project organisation, timeline, linked passages, courtesy accidentals, chord identification, swing, articulation playback) without stating them. |
| `PB` | Added: professional baseline. General, black-box knowledge of what professional notation software offers. Not an owner requirement until approved. |

Consequences:
- Categories 1 and 2 (current Jubelle) contain only what the owner's own 1 Dec words, or a document title, show. The real current feature set is much larger and **must be populated by a screening pass that can read the project documents**.
- Owner-required topics whose current status is unknown are filed in category 3 with status `Not yet screened`. IDs are stable; an item's category may change after screening without changing its ID.
- `[confirm]` marks every item whose requirement could not be fully recovered. Because the 14 Nov requirements and the established Big Band arranging preferences were not read, many items carry it.
- `[owner-decision]` marks an open choice for the owner.

Status vocabulary: `Exists (owner report)`, `Exists, defective (owner report)`, `Exists? (title only)`, `Not yet screened`, `Not in current Jubelle (owner brief)`, `Unknown`.

## Summary

| Area | Cat 1 Available | Cat 2 Partial / needs improvement | Cat 3 Previously planned | Cat 4 Known bugs | Cat 5 New (professional baseline) | Total |
|---|---|---|---|---|---|---|
| Music notation and editing (NOT) | 1 | 0 | 34 | 0 | 22 | 57 |
| Engraving and layout (ENG) | 0 | 1 | 21 | 0 | 16 | 38 |
| Playback and audio (PLY) | 0 | 2 | 18 | 0 | 15 | 35 |
| File handling (FIL) | 1 | 1 | 16 | 0 | 11 | 29 |
| Application experience (APP) | 0 | 1 | 33 | 0 | 17 | 51 |
| Workflow profiles (WFP) | 1 | 0 | 6 | 0 | 4 | 11 |
| Commercial infrastructure (COM) | 1 | 0 | 14 | 0 | 9 | 24 |
| Known bugs (BUG) | 0 | 0 | 0 | 10 | 0 | 10 |
| **Total** | **4** | **5** | **142** | **10** | **94** | **255** |

Counts are by primary category. Category 4 items are cross-referenced from the category 2 items they affect and are detailed in `BACKLOG_CURRENT_JUBELLE.md`.

---

## Category 1: Features already available in current Jubelle

Only items evidenced by the permitted inputs. To be expanded by screening.

### Music notation and editing
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| NOT-001 | Big Band Harmony and orchestration: harmonise a melody with chord symbols for big band sections | Exists? (title only: "implemented, 18 Nov 2026") | TITLE: Big Band Harmony and Orchestration System (implemented, 18 Nov 2026); BR §4 | [confirm] |

### File handling
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| FIL-001 | Audio export, including a compressed format (AAC) in the 19 Nov 2026 release | Exists (owner report: release included AAC encoder components; "affected audio export functionality") | BR §6 | [confirm] which formats |

### Workflow profiles
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| WFP-001 | Selectable workflow profiles | Exists? (title only: Release Candidate 2) | TITLE: Release Candidate 2: Report a Bug, Workflow Profiles, Audio Export (18 Nov 2026) | [confirm] which profiles exist |

### Commercial infrastructure
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| COM-001 | Windows installer (MSI) with versioned releases (e.g. pre-release v4.7.7.261118230, 19 Nov 2026) | Exists (owner report) | BR §6; OM 17:36 | |

---

## Category 2: Partially implemented or needing improvement

### Engraving and layout
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| ENG-001 | Music-symbol font display on the staff: symbols drawn at correct size and proportion | Exists, defective: "all the symbols on the staff are all squished" (19 Nov build). See BUG-002 | OM 17:31, 17:36 | |

### Playback and audio
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| PLY-001 | Swing playback | Exists, defective: "not right", worse than MuseScore (19 Nov build). See BUG-001 | OM 17:31, 17:36; BR §5 | |
| PLY-002 | Playback and audio-export quality improvements | Exists, needs improvement; specifics not recovered. See BUG-006 | BR §5; TITLE: Release Candidate 2 | [confirm] |

### File handling
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| FIL-002 | Jazz band / Big Band score template | Exists, defective: "the formatting was [broken]". See BUG-003 | OM 17:31; BR §5 | |

### Application experience
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| APP-001 | Report a Bug (in-app) | Exists, defective: "the bug report thing is also bugged". See BUG-004 | OM 17:43; BR §5; TITLE: Release Candidate 2 | [confirm] symptoms |

---

## Category 3: Previously planned features (and owner-required features not yet screened)

### Music notation and editing
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| NOT-002 | Note entry (keyboard, mouse, MIDI keyboard) | Not yet screened | BR §3 | [confirm] entry methods required |
| NOT-003 | Note editing: pitch, duration, respell, insert, delete | Not yet screened | BR §3 | |
| NOT-004 | Rhythms and rests of all standard durations, dotted and double-dotted | Not yet screened | BR §3 | |
| NOT-005 | Ties | Not yet screened | BR §3 | |
| NOT-006 | Tuplets, including nested | Not yet screened | BR §3 | |
| NOT-007 | Beams, with automatic grouping by time signature and manual override | Not yet screened | BR §3 | |
| NOT-008 | Articulations | Not yet screened | BR §3 | |
| NOT-009 | Clefs, including mid-measure clef changes | Not yet screened | BR §3 | |
| NOT-010 | Key signatures, including changes and open/atonal key | Not yet screened | BR §3 | |
| NOT-011 | Time signatures, including changes, compound and additive | Not yet screened | BR §3 | |
| NOT-012 | Transposition of selection and of score; concert/transposed pitch display | Not yet screened | BR §3 | |
| NOT-013 | Chord symbols | Not yet screened | BR §3 | |
| NOT-014 | Chord identification (naming chords from written notes) | Not yet screened | A1 | [confirm] |
| NOT-015 | Lyrics, including multiple verses, melismas and hyphenation | Not yet screened | BR §3 | |
| NOT-016 | Text: staff text, system text, tempo text, rehearsal marks, title/credits | Not yet screened | BR §3 | |
| NOT-017 | Dynamics and hairpins | Not yet screened | BR §3 | |
| NOT-018 | Expression markings | Not yet screened | BR §3 | |
| NOT-019 | Instrument changes within a staff | Not yet screened | BR §3 | |
| NOT-020 | Transposing instruments | Not yet screened | BR §3 | |
| NOT-021 | Multiple voices per staff | Not yet screened | BR §3 | |
| NOT-022 | Repeats, endings (voltas), navigation marks (D.C., D.S., Coda, Fine) and score structure | Not yet screened | BR §3 | |
| NOT-023 | Multi-measure rests | Not yet screened | BR §3 | |
| NOT-024 | Drum notation and percussion (drum set mapping, unpitched staves) | Not yet screened | BR §3 | |
| NOT-025 | Guitar notation, tablature and chord diagrams | Not yet screened | BR §3 | |
| NOT-026 | Orchestral, jazz and contemporary notation | Not yet screened | BR §3 | |
| NOT-027 | Custom notation symbols and palettes | Not yet screened | BR §3 | |
| NOT-028 | Selection, copy, paste, undo and redo | Not yet screened | BR §3, §7 | |
| NOT-029 | Courtesy accidentals (rules and options) | Not yet screened | A1 | [confirm] |
| NOT-030 | Linked passages (repeated material kept linked) | Not yet screened | A1 | [confirm] |
| NOT-031 | Big Band Harmony: non-AI harmonisation from melody and chord symbols, using independently developed arranging rules | See NOT-001 | BR §4 | [confirm] full rule set |
| NOT-032 | Big Band Harmony: close voicings | Unknown | BR §4 | [confirm] exact voicing rules |
| NOT-033 | Big Band Harmony: trumpet ranges respected | Unknown | BR §4 | [confirm] range values |
| NOT-034 | Big Band Harmony: saxophone voicings | Unknown | BR §4 | [confirm] voicing rules |
| NOT-035 | Big Band Harmony: the owner's existing arranging preferences preserved | Unknown | BR §4 | [confirm] preferences not recovered |

Note: NOT-031 to NOT-035 are listed separately from NOT-001 so that each established Big Band requirement is checked individually.

### Engraving and layout
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| ENG-002 | Professional automatic engraving | Not yet screened | BR §1, §3 | |
| ENG-003 | Page and system layout (breaks, systems per page, margins) | Not yet screened | BR §3 | |
| ENG-004 | Staff spacing | Not yet screened | BR §3 | |
| ENG-005 | Collision avoidance | Not yet screened | BR §3 | |
| ENG-006 | Beam placement | Not yet screened | BR §3 | |
| ENG-007 | Slur and tie placement | Not yet screened | BR §3 | |
| ENG-008 | Articulation placement | Not yet screened | BR §3 | |
| ENG-009 | Text and symbol positioning | Not yet screened | BR §3 | |
| ENG-010 | Manual layout adjustments (drag/offset, overrides that persist) | Not yet screened | BR §3 | |
| ENG-011 | Page templates and custom paper sizes | Not yet screened | BR §3 | |
| ENG-012 | 11 × 17 in landscape page format (required for the Big Band template) | Unknown | BR §5; OM (Big Band statement) | |
| ENG-013 | Part extraction and linked parts | Not yet screened | BR §3 | |
| ENG-014 | Apply part layout (copy a layout to other parts) | Unknown | TITLE: Apply Part Layout (proposal) | [confirm] |
| ENG-015 | Professional PDF and print output | Not yet screened | BR §3 | |
| ENG-016 | Music fonts and SMuFL support | Not yet screened | BR §3 | [confirm] fonts required |
| ENG-017 | Live condensing (several instruments on shared staves in the full score, automatically) | Not in current Jubelle (planned) | BR §1, §3, §4; TITLE: Condensing Specification (18 Nov 2026) | [confirm] approved condensing rules |
| ENG-018 | Condensing controls (per group/passage) | Unknown | BR §4 | [confirm] |
| ENG-019 | Condensing can be disabled entirely | Unknown | BR §4 | |
| ENG-020 | Title page alignment | Unknown | TITLE: Title Page Alignment (proposal) | [confirm] |
| ENG-021 | Engraving to published engraving standards (audit findings addressed) | Unknown | TITLE: Engraving Standards Audit (17 Nov 2026) | [confirm] |
| ENG-022 | Joint layout (score and parts layout designed together) | Unknown | TITLE: G3 Joint Layout Design (for approval) | [confirm] meaning |

### Playback and audio
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| PLY-003 | Playback engine | Not yet screened | BR §1, §3 | |
| PLY-004 | Mixer: volume, pan, mute, solo per instrument | Not yet screened | BR §3 | |
| PLY-005 | Instrument sound selection and controls | Not yet screened | BR §3 | |
| PLY-006 | SoundFont support | Not yet screened | BR §3 | |
| PLY-007 | Other supported sound libraries, where feasible | Unknown | BR §3; TITLE: Playback Libraries Evaluation (P2, 15 Nov 2026) | [confirm] libraries; [owner-decision] |
| PLY-008 | VST3 plugin hosting (instruments and effects) | Not in current Jubelle (planned) | BR §1, §3, §4 | |
| PLY-009 | MIDI input (note entry and playback devices) | Not yet screened | BR §3 | |
| PLY-010 | MIDI output to external devices | Not yet screened | BR §3 | |
| PLY-011 | Tempo playback (including tempo changes, ritardando, fermatas) | Not yet screened | BR §3 | |
| PLY-012 | Dynamics playback | Not yet screened | BR §3 | |
| PLY-013 | Articulation playback | Not yet screened | BR §3; A1 | |
| PLY-014 | Articulation playback passage overrides (per-passage control of how articulations play) | Unknown | TITLE: Articulation Playback Passage Overrides (design); A1 | [confirm] |
| PLY-015 | Expression playback | Not yet screened | BR §3 | |
| PLY-016 | Swing playback that is musically correct and at least as good as MuseScore's | See PLY-001 | OM 17:31; BR §5 | [confirm] swing ratios/styles required |
| PLY-017 | Repeats and navigation played back correctly | Not yet screened | BR §3 (implied by structure + playback) | |
| PLY-018 | Audio synchronisation (score with an audio track) where feasible | Unknown | BR §3 | |
| PLY-019 | Video export where feasible | Unknown | BR §3 | [owner-decision] scope |
| PLY-020 | Realistic instrument playback | Not yet screened | BR §1 (complete playback and audio system) | [confirm] |

### File handling
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| FIL-003 | Native Jubelle Next project format | Not in current Jubelle (new) | BR §3, §7 | [owner-decision] format design |
| FIL-004 | Open scores from current Jubelle | Unknown | BR §1 (complete replacement) | [owner-decision] [confirm] |
| FIL-005 | MusicXML import | Not yet screened | BR §3 | |
| FIL-006 | MusicXML export | Not yet screened | BR §3 | |
| FIL-007 | MIDI import | Not yet screened | BR §3 | |
| FIL-008 | MIDI export | Not yet screened | BR §3 | |
| FIL-009 | PDF export | Not yet screened | BR §3 | |
| FIL-010 | WAV export | Not yet screened | BR §3 | |
| FIL-011 | FLAC export | Not yet screened | BR §3 | |
| FIL-012 | MP3 export, where licensing permits | Not yet screened | BR §3 | [owner-decision] licensing |
| FIL-013 | Compressed audio export with a properly licensed encoder (replacing AAC as shipped 19 Nov) | See FIL-001 | BR §6 | [owner-decision] format/encoder |
| FIL-014 | Reliable save | Not yet screened | BR §3 | |
| FIL-015 | Autosave | Not yet screened | BR §3, §4, §7 | |
| FIL-016 | Crash recovery (scores preserved on crash) | Not yet screened | BR §3, §4, §7 | |
| FIL-017 | Backup copies of saved scores | Not yet screened | BR §3 | |
| FIL-018 | Compatibility testing with real-world scores (representative corpus) | Not applicable (process) | BR §3, §8 | |

### Application experience
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| APP-002 | Complete independent user interface (not a copy of the MuseScore interface) | Not in current Jubelle (new) | BR §1, §3, §12 | |
| APP-003 | Menus | Not yet screened | BR §3 | |
| APP-004 | Menu and properties reorganisation | Unknown | TITLE: Menu and Properties Reorganisation (proposal, 17 Nov 2026) | [confirm] |
| APP-005 | Toolbars | Not yet screened | BR §3 | |
| APP-006 | Palettes | Not yet screened | BR §3 | |
| APP-007 | Inspector / properties controls | Not yet screened | BR §3 | |
| APP-008 | Score canvas and navigation (zoom, scroll, page/continuous views) | Not yet screened | BR §3 | |
| APP-009 | Timeline (overview of the score structure) | Not yet screened | A1 | [confirm] |
| APP-010 | Keyboard shortcuts | Not yet screened | BR §3 | |
| APP-011 | Customisable workspaces | Not yet screened | BR §3 | |
| APP-012 | Project management / project organisation (grouping a score with its parts, audio and assets) | Not yet screened | BR §3; A1 | [confirm] |
| APP-013 | Window and document management (several scores open) | Not yet screened | BR §7 | |
| APP-014 | Templates (score templates offered at new-score creation) | Not yet screened | BR §3, §4 | |
| APP-015 | Professional score templates | Unknown | BR §4; TITLE: Additional Requirements Assessment: Templates, Fonts, Playback, Engine | [confirm] template list |
| APP-016 | Big Band template: 5 saxophones, 4 trumpets, 4 trombones including bass trombone, rhythm section, 11 × 17 landscape | Exists in some form (jazz band template, defective; see FIL-002) | BR §5; OM (Big Band statement) | [confirm] sax and rhythm-section instruments |
| APP-017 | Template built from the owner's score "I Just Might", working from a copy so the original score is never altered | Unknown | OM 17:31 | [confirm] instrument list |
| APP-018 | In that template, alto sax 3 and hand clap removed | Unknown | OM 17:41 | [confirm] |
| APP-019 | Preferences and settings | Not yet screened | BR §3 | |
| APP-020 | Accessibility | Not yet screened | BR §3, §7 | [confirm] target level |
| APP-021 | Help system | Not yet screened | BR §3 | |
| APP-022 | Polished Learning Center | Unknown | BR §3, §4 | [confirm] contents |
| APP-023 | Report a Bug with screenshot support | See APP-001 | BR §3, §4 | |
| APP-024 | Playback controls (transport) | Not yet screened | BR §7 | |
| APP-025 | Import and export interface | Not yet screened | BR §7 | |
| APP-026 | Note entry and editing interface | Not yet screened | BR §7 | |
| APP-027 | Customisation (beyond workspaces) | Not yet screened | BR §7 | |
| APP-028 | Windows support | Exists for current Jubelle (COM-001) | BR §1 | |
| APP-029 | macOS support | Unknown | BR §1 | |
| APP-030 | Works offline | Unknown | PD | [confirm] interaction with activation (COM-005) |
| APP-031 | Performance: faster than current Jubelle for open, save, note entry, editing, undo/redo, layout, rendering, playback start, memory | Not applicable (target) | BR §4, §8 | |
| APP-032 | Performance on large orchestral and large Big Band scores, and scores with many systems and pages | Not applicable (target) | BR §8 | |
| APP-033 | Repeatable benchmarks comparing equivalent documents and operations | Not applicable (process) | BR §8 | |
| APP-034 | Web version | Unknown | TITLE: Web Version Feasibility Assessment (17 Nov 2026) | [owner-decision] [confirm] |

### Workflow profiles
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| WFP-002 | Jubelle default workflow profile | See WFP-001 | BR §3 | |
| WFP-003 | MuseScore Studio-style workflow profile (independently designed) | See WFP-001 | BR §3 | |
| WFP-004 | Finale-style workflow profile (independently designed) | See WFP-001 | BR §3 | |
| WFP-005 | Noteflight-style workflow profile (independently designed) | See WFP-001 | BR §3 | |
| WFP-006 | Profiles are customisation profiles, not copied interfaces or code | Not applicable (constraint) | BR §3, §12 | |
| WFP-007 | Customisable workflow profiles (user can adjust a profile) | Unknown | BR §4 | [confirm] scope |

### Commercial infrastructure
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| COM-002 | Windows installer for Jubelle Next | Not in current Jubelle (new product) | BR §7 | |
| COM-003 | macOS installer | Unknown | BR §7 | |
| COM-004 | Professional updater | Unknown | BR §4, §7 | |
| COM-005 | Activation and licensing | Not in current Jubelle | BR §4, §7 | [owner-decision] online/offline activation |
| COM-006 | Subscription licence | Not in current Jubelle | BR §7; OM 17:47 | [owner-decision] terms |
| COM-007 | Lifetime licence | Not in current Jubelle | BR §7; OM 17:47 | [owner-decision] terms |
| COM-008 | Crash reporting and diagnostics | Unknown | BR §7 | [owner-decision] privacy/consent |
| COM-009 | Documentation | Unknown | BR §7 | |
| COM-010 | Onboarding | Unknown | BR §7 | |
| COM-011 | Third-party licence notices shipped with every release | Missing in 19 Nov release (BUG-005) | BR §6, §9 | |
| COM-012 | Jubelle Next kept a separate product from current Jubelle during development | Not applicable (constraint) | BR §1, §2 | |
| COM-013 | Dependencies only with reviewed licences compatible with proprietary distribution | Not applicable (constraint) | BR §9, §12 | |
| COM-014 | New release version for any corrected build; earlier releases never replaced | Not applicable (constraint) | BR §6, §12 | |
| COM-015 | Provenance record for every component | Not applicable (process) | BR §9 | |

---

## Category 4: Known bugs and fixes

Details, sources, builds and non-recurrence requirements are in `BACKLOG_CURRENT_JUBELLE.md`.

| ID | Bug | Affects | Build seen | Source | Flags |
|---|---|---|---|---|---|
| BUG-001 | Swing playback is wrong, worse than MuseScore | PLY-001, PLY-016 | 19 Nov 2026 pre-release v4.7.7.261118230 | OM 17:31, 17:36 | [confirm] exact symptom |
| BUG-002 | Music symbols on the staff are squished | ENG-001, ENG-016 | 19 Nov 2026 pre-release | OM 17:31, 17:36 | |
| BUG-003 | Jazz band template formatting is broken | FIL-002, APP-016 | Unknown (owner used it before 1 Dec) | OM 17:31 | [confirm] build, symptom |
| BUG-004 | Report a Bug is bugged | APP-001, APP-023 | Unknown | OM 17:43; BR §5 | [confirm] symptom, build |
| BUG-005 | Release shipped AAC encoder components without the accompanying licence notice | FIL-001, COM-011 | 19 Nov 2026 release (Windows MSI) | BR §6 | Legacy remediation handled separately |
| BUG-006 | Playback and audio-export improvements needed | PLY-002 | Unknown | BR §5 | [confirm] specifics |
| BUG-007 | Template corrections needed (beyond BUG-003) | APP-014, APP-015 | Unknown | BR §5 | [confirm] which templates |
| BUG-008 | Symbol-related issues beyond BUG-002 | ENG-016 | Unknown | BR §5 | [confirm] |
| BUG-009 | Other outstanding bugs and usability issues | Various | Unknown | BR §5; TITLE: Reported Issues Backlog (1 Dec 2026) | [confirm] not recovered |
| BUG-010 | Issues raised in owner hands-on testing of builds CP1, RB1–RB3, Complete Build 1, RC1, RC2 | Various | 14–18 Nov 2026 builds | TITLE: CP1/RB1/RB2/RB3/Complete Build 1/RC1 results; Build 1 Feedback Assessment | [confirm] not recovered |

---

## Category 5: New features required for a professional commercial notation application

All items in this category are (added: professional baseline) and need owner acceptance.

### Music notation and editing
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| NOT-036 | Grace notes (acciaccatura, appoggiatura, before and after) | Unknown | PB | |
| NOT-037 | Ornaments (trills with accidentals, mordents, turns) and trill lines | Unknown | PB | |
| NOT-038 | Tremolos (single- and two-note) | Unknown | PB | |
| NOT-039 | Glissandi, slides, falls, doits, scoops, bends, shakes (jazz articulations) | Unknown | PB | |
| NOT-040 | Fermatas and caesuras/breath marks | Unknown | PB | |
| NOT-041 | Octave lines (8va, 8vb, 15ma) and pedal markings | Unknown | PB | |
| NOT-042 | Cross-staff notation and cross-staff beaming | Unknown | PB | |
| NOT-043 | Cue notes and cue passages | Unknown | PB | |
| NOT-044 | Slash notation, rhythmic slashes and repeat bars (1-, 2-, 4-bar) | Unknown | PB | |
| NOT-045 | Figured bass and Roman-numeral analysis | Unknown | PB | |
| NOT-046 | Fingering, string numbers and bowing marks | Unknown | PB | |
| NOT-047 | Pickup (anacrusis) and irregular measures | Unknown | PB | |
| NOT-048 | Explode and reduce (split chords across staves, combine staves) | Unknown | PB | |
| NOT-049 | Find, filter and select by element type or property | Unknown | PB | |
| NOT-050 | Add, remove and reorder instruments; staff visibility | Unknown | PB | |
| NOT-051 | Microtonal accidentals | Unknown | PB | |
| NOT-052 | Feathered beams, aleatoric boxes and other contemporary notation | Unknown | PB | |
| NOT-053 | Custom staff types (line count, notehead sets, percussion maps) | Unknown | PB | |
| NOT-054 | Arpeggios and arpeggio lines | Unknown | PB | |
| NOT-055 | Chord-symbol playback and slash chords, with selectable chord-symbol styles | Unknown | PB | |
| NOT-056 | Enharmonic respelling and automatic spelling | Unknown | PB | |
| NOT-057 | Unlimited undo history that survives save | Unknown | PB | |

### Engraving and layout
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| ENG-023 | House style: save, load and share engraving settings | Unknown | PB | |
| ENG-024 | Optical spacing of notes, with adjustable spacing ratio | Unknown | PB | |
| ENG-025 | Vertical justification of staves and systems | Unknown | PB | |
| ENG-026 | Brackets, braces and barline grouping | Unknown | PB | |
| ENG-027 | Instrument names (full on first system, short afterwards) | Unknown | PB | |
| ENG-028 | Bar numbers (frequency, position, enclosure) | Unknown | PB | |
| ENG-029 | Headers, footers, page numbers, copyright | Unknown | PB | |
| ENG-030 | Hide empty staves in systems | Unknown | PB | |
| ENG-031 | System dividers | Unknown | PB | |
| ENG-032 | Lyric spacing and alignment | Unknown | PB | |
| ENG-033 | Chord-symbol fonts and jazz-style handwritten fonts | Unknown | PB | [confirm] owner font requirements |
| ENG-034 | Text fonts and styles editable per text type | Unknown | PB | |
| ENG-035 | Part-specific layout and formatting independent of the score | Unknown | PB | |
| ENG-036 | Multi-movement / multi-flow scores with separate titles | Unknown | PB | |
| ENG-037 | Export graphics (SVG, PNG) of a selection or page | Unknown | PB | |
| ENG-038 | Print preview and print to system printers with booklet options | Unknown | PB | |

### Playback and audio
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| PLY-021 | Built-in default sound set covering all template instruments | Unknown | PB | |
| PLY-022 | Expression maps / playing-technique mapping to sound-library switches | Unknown | PB | |
| PLY-023 | Humanisation (timing and velocity variation) | Unknown | PB | |
| PLY-024 | Swing styles and ratios per passage (straight, light, medium, hard, triplet feel) | Unknown | PB | |
| PLY-025 | Metronome click and count-in | Unknown | PB | |
| PLY-026 | Loop playback of a selection | Unknown | PB | |
| PLY-027 | Playback cursor follows score | Unknown | PB | |
| PLY-028 | Audio effects: reverb and EQ per channel and master | Unknown | PB | |
| PLY-029 | Real-time and step-time MIDI recording | Unknown | PB | |
| PLY-030 | Audio device selection, buffer size and sample-rate settings | Unknown | PB | |
| PLY-031 | Export individual instrument stems | Unknown | PB | |
| PLY-032 | Tuning systems / temperaments | Unknown | PB | |
| PLY-033 | Playback of ornaments, tremolos, glissandi and jazz articulations | Unknown | PB | |
| PLY-034 | Chord-symbol and rhythm-section playback | Unknown | PB | |
| PLY-035 | Rendering-quality offline export (faster-than-real-time, with plugins) | Unknown | PB | |

### File handling
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| FIL-019 | Ogg/Opus audio export | Unknown | PB; CLEANROOM.md §1 lists the formats | |
| FIL-020 | Batch export of score and all parts | Unknown | PB | |
| FIL-021 | MNX import/export when the standard is mature | Unknown | PB | [owner-decision] |
| FIL-022 | Compressed and uncompressed MusicXML | Unknown | PB | |
| FIL-023 | Import of scanned PDF / images (OMR) | Unknown | PB | [owner-decision] scope |
| FIL-024 | Atomic save that never leaves a damaged file | Unknown | PB | |
| FIL-025 | Version history / snapshots of a score | Unknown | PB | |
| FIL-026 | File format versioning with forward-compatibility warnings | Unknown | PB | |
| FIL-027 | Recent files and file browser | Unknown | PB | |
| FIL-028 | Import report listing anything not imported | Unknown | PB | |
| FIL-029 | Score properties / metadata (title, composer, arranger, copyright) | Unknown | PB | |

### Application experience
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| APP-035 | New-score wizard (instruments, key, time, tempo, pickup, title) | Unknown | PB | |
| APP-036 | Command palette / search for any command | Unknown | PB | |
| APP-037 | Customisable shortcut editor with import/export | Unknown | PB | |
| APP-038 | Light and dark themes; high-contrast mode | Unknown | PB | |
| APP-039 | Screen-reader support for score navigation | Unknown | PB | |
| APP-040 | Scalable interface for high-DPI displays | Unknown | PB | |
| APP-041 | Split view of score and parts; multiple views of one score | Unknown | PB | |
| APP-042 | Status bar showing selection, position and pitch | Unknown | PB | |
| APP-043 | Localisation-ready interface | Unknown | PB | [owner-decision] languages |
| APP-044 | Plugin / scripting extension interface | Unknown | PB | [owner-decision] |
| APP-045 | Contextual tooltips and in-app tips | Unknown | PB | |
| APP-046 | Sample scores and tutorial scores | Unknown | PB | |
| APP-047 | Error messages that explain what happened and how to recover | Unknown | PB | |
| APP-048 | Print and export dialogs remember last settings | Unknown | PB | |
| APP-049 | Instrument library with ranges (amateur/professional) and out-of-range colouring | Unknown | PB | |
| APP-050 | Proof-reading checks (ranges, incomplete measures, collisions) | Unknown | PB | |
| APP-051 | Startup performance targets (cold start time) | Unknown | PB | |

### Workflow profiles
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| WFP-008 | User-created profiles saved, exported and shared | Unknown | PB | |
| WFP-009 | Profile covers shortcuts, note-entry method, toolbars, palettes and defaults | Unknown | PB | [confirm] scope |
| WFP-010 | Profile chosen at first run and switchable at any time | Unknown | PB | |
| WFP-011 | Reset a profile to its defaults | Unknown | PB | |

### Commercial infrastructure
| ID | Feature | Current Jubelle status | Source | Flags |
|---|---|---|---|---|
| COM-016 | Code signing of Windows installers and macOS notarisation | Unknown | PB | [owner-decision] cost |
| COM-017 | Trial mode | Unknown | PB | [owner-decision] |
| COM-018 | Offline grace period for licence checks | Unknown | PB | [owner-decision] |
| COM-019 | Licence deactivation/transfer between machines | Unknown | PB | [owner-decision] seat count |
| COM-020 | Update channels (stable, pre-release) with release notes | Unknown | PB | |
| COM-021 | Privacy policy and opt-in telemetry | Unknown | PB | [owner-decision] |
| COM-022 | End-user licence agreement | Unknown | PB | [owner-decision] legal review |
| COM-023 | About box with version and third-party notices | Unknown | PB | |
| COM-024 | Uninstaller that preserves user scores and settings | Unknown | PB | |
