# Screened feature brief: current Jubelle (black-box) and the owner's decisions

**Screened by:** the coordinator (ENV-C), 1 Dec 2026. The fresh screening agent (session A1) had no access to the project-document tool, so the coordinator did the screening, under the rules in `inputs/SCREENING.md`: user-visible behaviour, requirements, owner decisions and observed status only. No paths, code names or implementation mechanisms. The coordinator is contaminated (it read MuseScore source), so this brief was checked against the rules a second time, and fresh agents review it (LR-04).

**Status words:**
- *implemented (owner untested)*: built into a test build, but the owner has not confirmed it;
- *partial*;
- *not implemented*;
- *limited*: limited by a third party.

Sources are abbreviated as follows:

| Abbreviation | Document |
|---|---|
| OR | Outstanding Requirements, 17 Nov |
| DA | Decisions Adopted, 15 Nov |
| RC2 | Release Candidate 2, 18 Nov |
| CB1 | Complete Build 1 checklist, 17 Nov |
| REQ | Requirements (authoritative), 14 Nov; verbatim in `inputs/user/` |

Further abbreviations are listed in later sections.

---

## A. Templates and page formats
- **Big Band template:** 11×17 landscape; saxes, trumpets, and trombones with bass trombone; piano, guitar, bass, drums; designed for 17 instruments; to be judged on real music. The owner considers it finished only when it is professionally engraved, readable and practical. *Implemented (owner untested)* [OR §1].
  - The owner reported on 1 Dec that "the template for jazz band" had broken formatting (see section N).
  - Owner (1 Dec brief): 5 saxophones, 4 trumpets, 4 trombones including bass trombone, rhythm section, landscape 11×17.
- **Refined templates:** the general template set refined: house styles, page sizes, instrument order, spacing, text styles [OR §1].
- **18 new templates:** 11 Solo + Piano, Piano Trio, String Trio, Big Band + Vocal, Little Big Band, Jazz Octet, Studio Orchestra, Blank [OR §1].
- **Page sizes by ensemble (owner decision T6) [DA]:**
  - Letter: general, choral, solo, lead sheet, Jazz Combo, popular;
  - 9×12: chamber and string orchestra;
  - 11×17 portrait: bands and orchestras;
  - 11×17 landscape: the big-band family.
- **Instrumentation of the new templates [DA]:**
  - Big Band + Vocal: vocal above the rhythm section;
  - Little Big Band: alto, tenor, bari, 2 trumpets, trombone, rhythm;
  - Jazz Octet: alto, tenor, trumpet, trombone, rhythm;
  - Studio Orchestra: big band plus violins I and II, violas, cellos; 11×17 portrait.
- **Page classes:** US or A sizes, by user preference [OR §1].
- **Save as Template**, and user-defined template categories [OR §1].
- **Blank custom score** ("choose instruments") gets the general house style, unless the user has their own default style [DA].
- **Open owner questions:** which further ensembles still need templates [OR §1, `[owner-decision]`].
- **1 Dec:** the owner asked for a jazz band template based on their own score (*I Just Might*) with Alto Sax 3 and Hand Clap removed. Delivered as a user template for current Jubelle. This shows that the owner's preferred big-band layout is that of their own charts [owner messages, 1 Dec].

## B. Fonts
- Leland is the default music font; a MuseJazz option ("Jazz handwritten look" vs "Standard engraved look"); fonts can be changed without rebuilding scores [OR §2].
- Bundled extra fonts: Sebastian, Eugene, Leipzig (all SIL OFL), after a coverage test. The font chooser shows samples; an About › Fonts page shows the font licences [OR §2].
- Finale fonts can't be bundled under their licence. The user can download them from MakeMusic and Jubelle uses them if installed [OR §2].
- The owner's earlier wish list (F1): Finale Jazz, Finale Ash, Finale Engraver, Sebastian, Leipzig (if coverage passes); optionally Finale Legacy and Eugene, each only if it passes the compatibility test [DA].
- **Bug (1 Dec):** on the staff, the music symbols appear "all squished" in the 19 Nov release [owner messages].

## C. Swing and jazz playback
- A swing engine with research-based feels, plus a **Basie swing** with band roles (drums, horns, rhythm section) — *implemented (owner untested)*. Per REQ, the swing specification is **not** locked to a 2.5:1–3:1 ratio, and swing research should look at another professional application's swing controls first [OR §3, REQ].
- **Automatic swing marking:** text, equation, or custom [OR §3].
- **Falls and doits** in real time, by instrument, tempo and register; they fade, with no snap back. In an earlier build they sounded artificial and were reworked [OR §3].
- **Other jazz articulations:** bend, lift/rip, smear, flip, valve trill [OR §3].
- **Jazz turn** as big bands play it: a quick turn into the note, timed to the swing, adjustable (speed, width, start) [OR §3, DA P3].
  - A jazz-turn palette item, findable by "jazz" and "jazz turn" — *partial*.
  - Properties should show the score default next to the note's own value — not done.
  - When the music font has no jazz-turn glyph, the symbol is drawn from a fallback font [OR §3].
- **Articulation playback settings** at four levels: the whole score, an instrument, a passage, and the Properties panel [OR §3].
- **Dynamics** ppp–fff by decibels and instrument family; VST3 instruments follow the same steps [OR §3].
- **Glissando start position:** "slide starts at" 0–90% with a curve for continuous glissandos — *partial*. Missing:
  - a per-glissando start in Properties (percentage or musical position) and a timing bar;
  - the same for chromatic and white-key glissandos;
  - a per-instrument VST3 bend range (glides wider than ±2 semitones can jump);
  - tests with swing and with articulations on the target note [OR §3].
- **Bug (1 Dec):** "in playback when swing is active, is not right, and the behavior is actually worse than it is in MuseScore", in the 19 Nov release [owner messages].

## D. Instrument sounds, levels and libraries
- **Even built-in levels:** perceived loudness at three pitches, acoustic roles, ensemble trim, safety limiter [OR §4].
  - Owner decision P1: about −20 dBFS per instrument (defined test), a per-instrument gain table, dynamics kept, limiter only near 0 dBFS; ensemble trim approved [DA].
- **Library evaluation:** recommend free libraries; don't bundle any that can't be redistributed (sfizz with VSCO 2 CE, VCSL, Virtual Playing Orchestra, GeneralUser GS evaluated). Bundling is an open owner decision [OR §4, DA P2].
- **VST3 presets** per instrument, saved with the score [OR §4].
- **Not implemented** [OR §4]:
  - key switches for articulations in VST3 libraries (staccato, falls, mutes);
  - per-instrument level trims for VST3 instruments.
- **Realistic playback overall:** *partial*. Realistic big band (saxes especially) needs commercial or physical-modelling libraries through VST3 [OR §4].
- **MuseSounds:** *limited* — the engine refuses to start outside its own host. Accepted by the owner (they will not contact the vendor). Required: a plain user explanation in Preferences › Sound and in the Learning Center [OR §4].

## E. Plug-ins
- VST3 instruments and effects: *implemented (owner untested)*, Windows. Still needed [OR §5]:
  - error messages for plug-ins that can't load;
  - rescan;
  - per-plug-in enable and disable on the Plugins page.
- SoundFonts (SF2, SF3): implemented. SFZ: through an SFZ player plug-in. Scripting plug-ins: implemented [OR §5].
- VST2: *limited* (no longer licensed). Audio Units (macOS): not implemented. CLAP: candidate after VST3. LV2: low priority [OR §5].

## F. Repeats, linked passages, courtesy accidentals
- **Repeat controls:** a dialog plus a "Repeat playback" section in Properties [OR §6, REQ §5].
- **Linked passages** (REQ): the engine was **verified by the owner**. The interface is *implemented (owner untested)*: plain markers; right-click Re-sync and Unlink; a Properties section; hand-edit dots. Owner decision D5: an on-score bracket, right-click "Link to…", a Properties section, "your own" markers [OR §6, DA].
- **Courtesy-accidental interface:** presets, a live example per rule, an on/off switch [OR §6, REQ].

## G. Projects
- **Project pictures:** one card picture per project plus an optional Pictures folder (owner decision P4) [OR §7, DA].
- **Bring existing files into Projects:** a "not in Projects" bar. Import **copies** the file; the original is never moved or changed (D3) [OR §7, DA].
- **MusicXML and Noteflight import:** *implemented (owner untested)*. It needs testing with the owner's real Noteflight exports. Importing the same file twice must not duplicate it; an import report is shown [OR §7, CB1].
- Full project organisation: see REQ (main project folder, categories, project folders, export subfolders, safe rename and move).

## H. Interface, plug-ins page, onboarding
- **Plugins page** (renamed from "Extensions"): install from file; open the plug-ins folder; enable, disable, remove. Audio plug-ins are to be listed on the same page [OR §8].
- The getting-started and first-launch onboarding of the base program were **removed** [OR §8].
- **Jubelle redesign** (owner-approved mockups, 15 Nov), applied to the whole interface; Jubelle startup screen [OR §8, DA D4].
- **Menu reorganisation**, approved 17 Nov but not implemented [OR §8]:
  - keep nine menus (no Arrange menu); arranging commands in Tools submenus;
  - icons beside menu titles and important commands, labels kept;
  - contextual Properties with local value, score default and "Use default";
  - every existing command kept, checked by an automatic test.
- **The name "Jubelle" everywhere:** installer, Start menu, shortcuts, Programs list, install folder, title bar, About, dialogs, macOS app and disk image [OR §8].
- **Interface refinements still missing** [OR §8]:
  - a consistency pass over every dialog;
  - no visible base-program wording outside legal, file-format and compatibility notices;
  - the light theme reviewed.

## I. Updates and crash reports
- **Updater:** the product's own releases only; signed checksums (Ed25519) checked before installing; automatic checks off by default; MSI upgrade; the previous installer kept (D6) [OR §9, DA].
- **Crash reports:** local, cleaned of personal data, sent only by the user. Submission through the browser to a private repository; no stored token; nothing sent without the user's review (D7) [OR §9, DA].

## J. Export
- **MP4 video** [OR §10]:
  - static printed-looking pages on white paper, filling the frame, no cursor by default — *partial*: it currently shows a black background with a cursor;
  - no black title screen (lead-in on the first page instead) — not implemented;
  - no ending screen ("Made with" clip removed) — done.
- **Page sequence** (individual pages, ranges, exclusions, custom order, repeats) — *partial*:
  - the logic is done;
  - missing: a page-sequence builder with thumbnails, a plain-language summary and a preview;
  - the sound follows skipped and repeated pages, but the joins need short crossfades [OR §10, CB1].
- **Problems seen** [OR §10]:
  - "MP4 audio sounds strange": to investigate; the video's sound used the MP3 bit-rate setting;
  - the MP4 settings text is clipped: needs a scrolling, resizable pane, checked at 100–200% scaling.
- **Audio export settings, conflicting decisions** `[confirm]`:
  - 17 Nov: bit depth 16/24 (default 24); sample rate 48/96 (default 48); compressed bit rate separate; MP3 capped at 48 kHz [OR §10];
  - 18 Nov: defaults changed to match the base program (44.1 kHz, WAV 32-bit float, FLAC 16-bit, MP3 128 kbps; 32/44.1/48/96 kHz offered) [RC2 §3].
- **Audio export quality findings (RC2), as observable requirements:**
  - velocity-driven instruments must not sound darker than in the base program;
  - the safety limiter must not crackle (look-ahead, smooth release, never above −1 dBFS, quiet music untouched);
  - 16-bit exports must be dithered (repeatable);
  - exports must never clip;
  - repeated exports of the same score must be identical;
  - limiter latency of a few milliseconds, with audio and video kept in step.
- **Drum-component stem export:** File › Export drum stems…, with suggested groups and presets (REQ §6) — *implemented (owner untested)* [CB1].
- **YouTube publishing:** Publish › Publish to YouTube… — *implemented (owner untested)*:
  - the user creates their own Google Cloud OAuth client; upload permission only; "Connected" status;
  - private test upload; Disconnect revokes access;
  - not verified by the owner [CB1].

## K. Professional music preparation (AFM categories, MPA practice) — all *partial* [OR §11]
- **Arranging:** voicing checks in Proofread (section spacing and crossings, lead doubled in the wrong octave).
- **Orchestrating:** a warning about instrument-change (doubling) time; a who-is-playing overview.
- **Preparing parts:** tacet indications; part title pages with doubling; one "Prepare parts" step for every part.
- **Copying:** cue and ossia sizes, lyric spacing, courtesy clefs and keys at page turns.
- **Library work:** librarian export (numbered part file names, instrumentation list, folder index).

## L. Learning Center
- Guides, tutorials, shortcuts; search (e.g. "tempo") [OR §12, CB1].
- Instrument ranges and transposition: *partial*. Planned: collapsible families, ensemble presets taken from the templates (Big Band, Concert Band, Orchestra, Jazz Combo…), and the user's own selection [OR §12].
- Explanation of why an installed MuseSounds engine doesn't play [OR §4].

## M. Performance
- **Editing** at least as responsive as the base program. On a 39-staff score one edit cost about 15–20% more; on normal scores no measurable difference [OR §13, CB1].
- **Opening, PDF, MIDI and saving times vs the base program** (owner's machine, CB1):

  | Score | Open + PDF | Open + MIDI | Open + save |
  |---|---|---|---|
  | Large orchestra (39 staves, 285 bars) | 7.7 → 7.1 s | 39.0 → 37.3 s | 8.0 → 8.1 s |
  | Big band (18 staves, 40 bars) | 1.3 → 1.4 s | — | — |
- **Saving never corrupts the last good version:** implemented [OR §13].
- **Performance initiative (owner, 17 Nov)** [OR §13]:
  - priority is fast, responsive work after startup; a longer launch is acceptable;
  - profile first: opening, editing, note entry and selection, scrolling and zoom, layout, rendering, part switching, large scores, playback start, plug-in loading, audio export, memory, CPU, GPU, disk, save, autosave, recovery, undo and redo;
  - test scores: small, medium big band, large big band or orchestral, articulation- and dynamics-heavy, several plug-ins with playback;
  - then: startup preparation in the background with visible status (not loading every plug-in or library);
  - hybrid audio: real time where interaction needs it, cached rendering only where safe, invalidated automatically on any change;
  - adaptive profiles (Automatic, High Performance, Balanced, Low Resource) that change real settings;
  - editing always ahead of background work;
  - no loss of accuracy, stability or compatibility for benchmark gains.

## N. Owner-reported bugs (1 Dec 2026, against the 19 Nov release)
1. Swing playback wrong; worse than the base program.
2. Music symbols on the staff "squished".
3. Jazz band template formatting broken.
4. Report a Bug "is also bugged" (no further detail yet) `[confirm]`.

## O. Report a Bug (as in the 19 Nov release, from RC2)
- Help › Report a bug…:
  - fields;
  - up to 5 screenshots (PNG/JPEG, max 10 MB each);
  - optionally the score (off by default; the last saved version, read only when ticked);
  - a preview and a "What is included" text;
  - creates a ZIP and can show it in its folder;
  - captures only Jubelle's own window.
- **Privacy:** removes the home folder, user name, paths, file names and score titles, e-mail, tokens and secrets (passwords, API keys, authorization headers, private keys, common token formats). The user's own text keeps its words. Report saved locally; no online submission yet.
- **Diagnostics included:** application, system, hardware, engine, workflow profile, last crash.

## P. Workflow profiles (from RC2)
- **View › Workflow profile**, switched live. Profiles: Jubelle, MuseScore-style, Finale-style, Noteflight-style. Each changes shortcuts, menu arrangement, toolbar order and note-input preferences. No command is ever lost (anything unplaced goes to a menu that takes it). User changes are kept per profile, with "Restore this profile's defaults…".
- **MuseScore-style:** the base program's menu layout (no Playback menu) and default shortcuts.
- **Finale-style:**
  - 1–8 add intervals above, Shift+2–9 below;
  - durations on the keypad / Alt+2–7 / Ctrl+Alt+Shift+n;
  - L flips, H hides, / breaks beams, accidentals apply to the selected note;
  - Utilities, Document, MIDI/Audio, Tools menus;
  - toolbar durations from whole to 64th.
- **Noteflight-style:** Space = rest, P = play, Z = respell, ":" = tenuto; Score, Staff, Measure, Notes, Text menus.
- **Limits:** the profiles are approximations; custom user profiles come later.

## Q. Other features available in the 17 Nov build (CB1 checklist)
- **Find and Select…:** e.g. every staccato eighth in one instrument.
- **Proofread score:** click a finding to jump to it; mark one as intentional.
- **Magnetic layout and collision avoidance** for dynamics and text placed close together.
- **Timeline:**
  - right-click › Add marker here…, rename, Play from here;
  - a pink playhead follows playback;
  - a Recorded tempo lane.
- **Record tempo…** (Playback menu):
  - tap with the space bar, a MIDI key or the sustain pedal; playback then follows the rubato;
  - Follow me on/off; correct points in a list;
  - one Undo removes the whole recording.
- **Page turns…** (Format menu), for parts with long rests:
  - Preview, then Apply to this part; the user's own page breaks are kept;
  - "Remove Jubelle's turns".
- **Compatibility:** a score with recorded tempo, markers and page turns opens and plays the same in the base program, which just doesn't show Jubelle's lanes.
- **Coexistence:** installs alongside the base program with its own folders and settings.

## R. More from the requirement mapping and Build 1 feedback
Sources: RPM = Requirements to Phase Mapping (updated 17 Nov); B1F = Build 1 Feedback Assessment (17 Nov).
- **Owner requests of 14 Nov** (each a separate feature): Chord Identifier; Apply Part Layout; articulation playback for passages; articulation playback in the Properties panel; title-page alignment (approved, then "keep as is", which passed the owner's hands-on test); five Phase 6 additions; live tempo recording by **tapping only** [RPM].
- **Score proofreading checks** [RPM G5/G7]: range, leaps, spelling, bars, dynamics, rehearsal marks, names, voices, collisions, rhythm grouping, placement, part preparation.
- **Live tempo recording** [RPM G6]: a Tap button; any key, a MIDI key or the sustain pedal; follow me; smoothing; one undo; remove; correct single points. A Recorded tempo lane in the Timeline lets the user view, change and remove points.
- **Page-turn optimisation** [RPM G8]: analysis, preview, apply to one part or all parts; the user's own breaks are kept; the turns can be removed.
- **Drum-component stems** [RPM G9]: components, groups, presets; WAV, FLAC, MP3, OGG.
- **Video export:**
  - native, with a bundled encoder; page ranges and order with the sound following; no "Made with…" ending [RPM G9];
  - the owner's corrections, in full [B1F §1]:
    - static pages that look printed (as in a PDF);
    - each page fills the frame on white paper;
    - no title screen: the lead-in is the first page itself, silent for the lead-in time;
    - no cursor or other interface elements; "Show playback cursor" is an option, off by default;
    - no ending screen; pages change only at page turns;
    - page choice: single pages, ranges, excluded pages, custom order, repeats;
    - a **page-sequence builder**: a strip of page thumbnails to tick, an ordered list to drag, "Add again" to repeat a page, "Remove" to exclude one, a sentence describing the sequence and its total length, and a text shortcut such as "2-3, 1, 3";
    - a **Preview** that plays the first seconds of each entry;
    - sound joins with a short (~20 ms) crossfade;
    - video audio quality has its own setting, not borrowed from MP3;
    - automatic WAV-against-MP4 comparison: timing, pitch, sample rate, channels, peak, clipping, loudness, joins.
- **Learning Center** [RPM G10]: 25 guides, 3 tutorials, an instrument ranges and transposition reference, shortcuts.
- **Instrument ranges** [B1F §5]:
  - families as collapsible sections: woodwinds, brass, strings, pitched percussion, keyboards, guitar and bass, voices, other;
  - ensemble presets read from the templates, in score order;
  - tick instruments in or out and save your own selection;
  - written and sounding columns;
  - professional and comfortable ranges.
- **Export dialog** [B1F §2–3]:
  - the settings pane scrolls, explanations wrap and are never cut, the dialog can be resized; checked at 100%, 150% and 200% scaling;
  - "Bit depth" (WAV, FLAC) and "Bit rate" (MP3, OGG, AAC) are labelled separately, and each is shown only for the formats it applies to;
  - an automatic check that exported files have the chosen settings;
  - the owner's bit-rate list ("16, 24, 48, 96") was queried as probably meaning bit depth and sample rate `[confirm]`.
- **AFM / MPA music-preparation practice**, mapped to features [B1F §4]:
  - Arranging: templates by ensemble, linked passages, Chord Identifier, swing and jazz articulations, Record tempo; voicing checks to add.
  - Orchestrating: professional and comfortable instrument ranges in proofreading and the Learning Center; transposition shown; written and concert pitch; doubling-aware instrument changes (e.g. Alto Sax ↔ Flute) checked for warning time; a "who is playing" overview per passage in the Timeline.
  - Preparing parts: Apply Part Layout, page turns, multi-measure-rest, cue and dynamic-at-entry checks, part page sizes, tacet indications, part title pages with instrument and doubling, a one-step "Prepare parts".
  - Copying: engraving rules, collision avoidance, magnetic rows, proofreading; cue and ossia sizes; lyric spacing; a2 and divisi labels.
  - Library work: the Projects library (categories, tags, Backups, PDF Exports with Full Score / Individual Parts / Combined Parts); librarian export with numbered part file names (e.g. "03 Tenor Sax 1.pdf"), an instrumentation list, and a set list / folder index.
- **Glissando playback** [B1F §9]:
  - "Slide starts at" (0–90% of the first note) and a "Speed" curve, at score, instrument or passage level;
  - the glide arrives at the next note's onset; ascending and descending; never changes the written notes;
  - to add: a per-glissando start (percentage or musical position, e.g. "beat 4"), stored on that glissando, with score and passage settings as defaults;
  - an on-screen timing bar (never printed);
  - checked with whole, dotted, tied and tuplet notes;
  - stepped (chromatic or white-key) glissandos for piano and harp hold the first note, then step in the remaining time;
  - no pitch jumps: a per-instrument plug-in bend range, and wide glides split into steps when a plug-in can't bend that far;
  - aims at swung onsets; works with accents and falls on the target note.
- **Plug-in compatibility** [B1F §7]:
  - VST3 instruments and effects (mixer channels), SoundFonts (SF2/SF3), SFZ via a VST3 player, scripting plug-ins;
  - not possible: VST2; missing: Audio Units (macOS), CLAP (open, MIT), LV2 (low priority);
  - planned: one page listing audio plug-ins and scripting plug-ins; Rescan; per-plug-in enable and disable; a clear message when a plug-in can't load (the file, the reason, what to try);
  - "No format will be called compatible until it is built and tested."
- **Performance plan** [B1F §8]:
  - collision avoidance and rules only on the systems an edit touches; aim: no slower than the base program on any score;
  - profile opening, saving, part switching and undo/redo on the large orchestral and big band scores;
  - frame times while scrolling and zooming;
  - peak memory, and leaks across opening and closing;
  - playback: time to first sound, preparation after an edit, CPU with large ensembles, plug-in loading, drop-outs under load.
- **Swing styles** [RPM]: Light, Medium, Basie and Heavy must be audibly different. The current implementation's measured offbeat delays at 160 bpm are 212 / 246 / 262 / 277 ms.
- **Basie swing** [RPM], research-based, as the owner received it (observations, not yet approved as a specification):
  - drums follow a tempo-dependent ratio (3:1 slow, about 2:1 at 200 bpm, short note never under 100 ms);
  - horns keep offbeats with the drums and sit 12–25 ms behind on the beat;
  - the rhythm section sits behind when slow, together at 120–180 bpm, ahead when fast;
  - guitar quarters short (55%);
  - Basie horn phrasing, in playback only.

  **The owner later reported swing playback as worse than the base program**, so these values are *not* to be taken as the requirement `[confirm]`.
- **Courtesy accidentals** [RPM]: presets Off / Standard / Thorough; a live example under each rule; a menu toggle.
- **Updater and crash reporting** [RPM]: verified signed releases; private, sanitised, consent-based crash reports.
- **Compatibility with the base program** [RPM]: Jubelle-only data (recorded tempo, markers, page-turn breaks) degrades gracefully. Scores made from refined templates are ordinary files.
- **Branding** [RPM]: Jubelle's name, installer artwork, About, startup screen. Third-party licences and attributions kept.
- **Condensing** [RPM]: a condensed **copy** of a score exists and works (owner hands-on). Live condensing in the full score is the **final gate**, after explicit owner approval. Details: rhythms, divisi, automatic decisions, labels, overrides, on/off.
- **Engraving presets:** done. **Custom spacing and positioning** controls are kept. Collision avoidance and rules for beams, ties, slurs, articulations and dynamics: built [RPM].
- **Projects library and New Score:** done. Imports files from the base program, MusicXML and Noteflight [RPM].
- **Order set by the owner on 17 Nov, still relevant to scope:**
  - Menu and Properties reorganisation;
  - Big Band Harmony and Orchestration System (after the owner supplies the source file and approves a proposal);
  - performance throughout;
  - Windows **and** macOS builds;
  - live condensing last.

## S. Engraving and part-preparation standards (ESA = Engraving Standards Audit, 17 Nov)
The owner's requirement (17 Nov): use professional music-preparation standards for engraving rules, automatic checks and proofreading. The standards are AFM copying categories, the MPA's *Standard Music Notation Practice* and established copyists' practice, restated in our own words.

- **Notes and rhythm:**
  - spacing proportional to duration; no accidental or dot collisions;
  - show beat 3 of 4/4 (don't hide beats); beaming by beat and metre;
  - stem directions by staff position; voices up and down; two-voice rests kept clear;
  - courtesy accidentals after a bar with an accidental, and across octaves and staves of the same instrument;
  - simplest enharmonic spelling; range warnings (professional and comfortable); unintended voice crossing; every bar full in voice 1.
- **Markings:**
  - instrumental dynamics below the staff, vocal dynamics above;
  - dynamics, hairpins and text aligned on one line through a phrase ("magnetic rows");
  - no collisions (lower-priority markings move);
  - a dynamic at the first entry and after long rests;
  - hairpins start or end at a dynamic; no repeated identical dynamic;
  - articulations on the notehead side, inside or outside slurs by rule;
  - tempo marking at the start; tempo and rehearsal marks above the system.
- **Score and parts:**
  - title and composer/arranger on the first page;
  - bar numbers (every system, or every bar in parts by choice);
  - rehearsal marks every 8–16 bars, in order, never repeated;
  - numbered parts for players with the same name; short instrument names on later systems;
  - multimeasure rests in parts, broken at rehearsal marks, double bars, and key, time and tempo changes;
  - cues after long rests; page turns only where the player has time;
  - the same system breaks across a section's parts (Apply Part Layout);
  - parts 9×12 or Letter, scores 11×17 for large ensembles.
- **Still open:**
  - tacet and "tacet al fine";
  - courtesy clefs and keys at page turns in parts;
  - divisi and a2 labels (condensing);
  - lyric hyphen and extender spacing;
  - ossia and cue sizes against a house-style table;
  - the owner's visual review of printed parts.

## T. Menu and Properties organisation (MPR = proposal, 17 Nov; approved 17 Nov with nine menus, Tools submenus, icons with labels kept, contextual Properties)
**Note for Jubelle Next:** the owner's 1 Dec brief forbids copying the base program's interface. What carries over are the **principles** the owner approved:
- a compact set of top-level menus, none nearly empty;
- submenus for long groups;
- playback settings grouped together;
- arranging and score-and-parts tools grouped;
- no duplicate entries;
- icons beside labels, never replacing them;
- every command reachable;
- an automatic test that no command disappears.

Owner-approved specifics:
- no separate Arrange menu (arranging commands in submenus) `[confirm for Jubelle Next]`;
- icons on menu titles;
- Help gives access to the Learning Center.

**Commands to place:**
- Import scores;
- Export (PDF, audio, video, MusicXML, MIDI), Drum stems, Parts for the library;
- Find and Select;
- Playback setup, Swing, Articulation playback (score and instrument, and for the selection), Repeats, Record tempo, Sound sources status, Reload sounds;
- Style, Page settings, Engraving presets, Look (jazz handwritten / standard engraved), Courtesy accidentals on/off, Align and distribute, Stretch, Measures per system, Reset;
- Linked passages, Chord identifier, Explode, Implode, Realise chord symbols, Fill with slashes, Rhythmic slashes, Transpose;
- Proofread, Apply Part Layout, Page turns, Prepare parts, Resequence rehearsal marks, Remove empty trailing measures, Condensed score;
- Voices, Measures, Enharmonic spelling, Regroup rhythms, Unroll repeats, Copy lyrics;
- Manage plug-ins;
- Learning Center, Check for updates, About, Accessibility.

**Contextual Properties:** show only what belongs to the selected item. Where a score or instrument default exists, show both, e.g. "Slide starts at 70 % · score default 0 % · [Use default]".

| Selection | Properties show |
|---|---|
| Glissando | playback start (% or musical position), curve and speed, timing bar |
| Jazz turn | speed, width (half or whole steps), start (on or before the beat), with defaults |
| Falls, doits, scoops, plops, lifts, smears, bends | start, range, length, curve |
| Other articulations | length and loudness |
| Repeat barline, volta, jump, marker | play this repeat or not |
| Linked-passage marker | what it follows or leads, what is copied, Re-sync, Unlink |
| Recorded tempo point | tempo, remove |
| Timeline marker | name, play from here, delete |
| Page-turn break placed by the tool | "keep as my own break", remove |
| Dynamic | what it plays as (dB relative to mf for this instrument family; read-only) |
| Swing marking | the feel it plays; link to Swing settings |

Score-wide settings stay central, not in Properties.

## U. The owner's standing rules (Handoff, 17 Nov; still relevant to Jubelle Next)
The owner is a composer and arranger: **the user and tester, not a programmer**. These rules apply:
- **Offline:** the product must work offline.
- **Plain language:** explain things in plain language, and never ask the owner to edit code or run development commands.
- **Verification is reported in separate steps:** code written → local tests → builds → the owner's hands-on test. "Do not mark features complete merely because code has been written." A requirement is done only after the owner confirms it.
- **Honesty:**
  - "Do not invent my decisions."
  - Never weaken tests.
  - Never remove or downgrade requirements.
  - "Do not create a duplicate implementation if any of the underlying functionality already exists" (within the new product).
- **Builds:** consolidate into comprehensive builds; no unnecessary builds.
- **Licensing:**
  - no bypassing proprietary licensing (MuseSounds, Noteflight);
  - no copying of copyrighted engraving texts;
  - LGPL components with notices (superseded for Jubelle Next by the conservative register).
- **YouTube upload:** upload permission only; the connection is verified only after a private test upload by the owner.
- **Signing keys:** "never expose it in the repository, logs, or a Claude conversation."
- **Releases:** "Do not publish a release until the Windows build has passed verification and I have approved it."
- **Web version:** research only.
- **Familiarity (legacy rule):** keep the familiar workflow of the base program. For Jubelle Next this becomes the **workflow profiles**; copying the interface itself is forbidden.
- **Coexistence (legacy rule):** installs and runs alongside other notation programs without touching their files.
- **Open owner setup steps** (legacy): signing key; crash-report repository; Google OAuth client; the arranging source file.

## V. Phase 6 decisions (P6D = Phase 6 Decisions, 14 Nov) and roadmap decisions (DRD, 14 Nov)
- **Feature order the owner approved for the "Phase 6" set:** Timeline foundation → Advanced Selection and Filtering → Proofreading core checks → Live Tempo Recording → Automatic Page-Turn Optimization → Intelligent Magnetic Layout.
- **Magnetic Layout** is designed **jointly** with collision avoidance and rule-based engraving overrides: one set of layout rules, no conflicting logic [P6D].
- **Live Tempo Recording: tapping only** [P6D].
  - **Input:** a keyboard key, a mouse click, optionally MIDI (a note or pedal).
  - **No** camera conducting, hand or motion tracking, or gesture recognition.
  - **Workflow:**
    1. start playback or recording mode;
    2. tap along;
    3. the taps become tempo changes, forming an editable tempo curve;
    4. adjust points and transitions;
    5. replay;
    6. re-record a selected section without affecting the rest.
  - Supports natural fluctuations, ritardando, accelerando and rubato.
  - **Steps:** record then play back → editable curve (timeline lane) → re-record a section → tap-driven "follow me" playback (later; reliability first) → MIDI tap input.
- **Recorded tempo storage requirements** [P6D]:
  - hidden in print and PDF;
  - survives save and reopen;
  - re-editable without corrupting the score;
  - written notes unchanged;
  - (legacy) other programs play it the same.
- **Budget awareness** [DRD]: the owner limits CI and build spending ("no builds or Actions minutes without authorisation" in the legacy phase). For Jubelle Next, CI minutes on a private repository cost money beyond the free allowance, so keep CI lean and ask before heavy CI use `[confirm]`.
- **Testing checklist** [DRD]: a non-technical hands-on checklist for the owner is kept up to date and delivered with each feature-complete build. A successful build alone doesn't mean feature-complete; a status audit of every requirement is done.

## W. Phase 6 features in detail (P6P = Phase 6 Plan, expanded, scope approved 14 Nov)
- **Advanced selection: Find and Select** [P6P A2]:
  - **Criteria:** element type, instrument (by name), staff, voice, pitch range (e.g. "above F5", written or sounding pitch for transposing instruments), duration range (e.g. "shorter than an eighth"), articulation or marking type (e.g. "every staccato in Trumpet 1"), measure range or the current selection.
  - Several criteria can be combined; a live match count shows before selecting; filters can be saved (in user settings, not in the score); quick entries in the right-click Select menu.
  - Also, as a black-box baseline from a common notation program: "select similar" (whole score, same staff, in range), select by the same type, staff, measure, beat or system, and select notes by pitch, notehead, type, duration, string, beat, measure, staff or voice, with add, replace or subtract, within the selection.
  - A selection filter (which voices and element types a range includes).
- **Proofreading** [P6P A4]:
  - Findings have severities (Error, Warning, Suggestion), categories and locations; click to jump; Dismiss; **Mark as intentional**, which is saved with the score.
  - Never changes notes or notation. Runs on request, not continuously, with adjustable thresholds.
  - **Checks:** range (amateur and professional); large leaps per instrument family; accidentals (cautionary needed; doubly augmented spellings); empty bars and incomplete voices; dynamics (first note without one; repeated without change); rehearsal marks (gaps, duplicates, missing in a part); instrument labels (missing or duplicated short names); voice crossings; collisions (a later step).
  - Findings can appear as timeline markers.
  - **Tests:** one score per check with known problems, and a clean score with **zero** findings.
- **Page-turn optimisation** [P6P A3]:
  - Per part, find the page boundaries that are turns (after each odd page in two-sided layout, or after every page).
  - Score candidate places by: rest and multimeasure-rest length before and after; phrase ends (rests, breaths, double bars, rehearsal marks); note density and difficulty; page fullness.
  - Fit bars to pages so the turns land on the best candidates, without changing the music.
  - A **review dialog** shows suggested turns per part with reasons and a preview; apply part by part or to all, with one undo. Manual page breaks are kept as fixed.
  - When there is no good turn, give an honest warning.
- **Magnetic layout** [P6P A1]. Each of these is switchable and off by default at first:
  - dynamics and hairpins in a phrase share one baseline ("magnetic rows");
  - tempo, rehearsal and system text stack consistently;
  - consistent lyric line spacing across systems;
  - articulations inside or outside slurs by rule;
  - a **"keep my position" lock** that survives layout resets;
  - elements already clear of collisions don't move;
  - laying out twice changes nothing (stable).
- **Live tempo recording** [P6P A5]:
  - choose a passage or the whole score;
  - a count-in; tap on the beat unit the user chooses (quarter, half or whole bar);
  - smoothing between taps keeps real rubato and ignores jitter, with adjustable strength;
  - a point per tap in the timeline tempo lane;
  - select a stretch and choose its transition (steady, gradual, curve shape);
  - undo and redo; re-record bars N–M with smooth joins at the edges;
  - the user's printed tempo markings are untouched, and the recorded points are recognisable, so re-recording replaces only them;
  - repeats: one tempo per written bar first; repeat-aware later;
  - recorded tempo also drives tempo-dependent swing (test them together);
  - follow-me playback later (needs delay calibration on real hardware);
  - MIDI tap with delay calibration.
- **Timeline:** extends a structural overview of the score (time signatures, tempo, rehearsal marks, keys, bar lines) with a bar ruler, playhead, zoom and resize, rehearsal-mark markers, custom markers and navigation. Custom markers and recorded sections share one "position in the score" store that survives measure edits.

## X. Templates, fonts, jazz playback, gain (ARA = Additional Requirements Assessment, 15 Nov; decisions T1–T4 by the owner 00:42–00:53)
- **The owner's required template list:**
  - Big Band / Jazz Band;
  - Jazz Combo;
  - Concert Band;
  - Full Orchestra;
  - String Orchestra;
  - Chamber Ensembles;
  - Solo Instrument with Piano;
  - Piano;
  - SATB Choir;
  - Blank Custom Score.
- **Current Jubelle's template set** (black-box: 59 templates):
  - **General:** treble clef, bass clef, grand staff.
  - **Choral:** SATB; SATB + organ; SATB + piano; closed score; closed score + organ; closed score + piano; voice + piano; barbershop (men, women); liturgical unmetrical (+ organ).
  - **Chamber:** string quartet, wind quartet, wind quintet, sax quartet, brass quartet, brass quintet; piano trio, string trio.
  - **Solo:** guitar, guitar + tab, guitar tab, piano.
  - **Jazz:** lead sheet, Big Band, jazz combo, Big Band + Vocal, Little Big Band, Jazz Octet.
  - **Popular:** rock band, bluegrass band.
  - **Band and percussion:** concert band, small concert band, brass band, marching band, small marching band, battery percussion, large and small pit percussion, European concert band.
  - **Orchestral:** classical orchestra, symphony orchestra, string orchestra, Studio Orchestra.
  - **11 Solo + Piano:** violin, viola, cello, flute, oboe, B♭ clarinet, alto sax, tenor sax, B♭ trumpet, horn in F, trombone. The solo staff is slightly smaller above the grand staff; the solo part is full size.
  - **Blank** (general house style, no instruments).

  For Jubelle Next the set must be **re-authored independently** (instrument lists and conventions are facts; the files are not to be copied).
- **House styles, one per ensemble type:** orchestral; concert and brass band; big band; small jazz and lead sheet; choral; chamber; solo and keyboard; guitar and tablature; marching and percussion; popular.
  - **Each sets:** page size, orientation and margins; staff size; distances within an instrument, within a section, between sections and between systems; first-system indent; long names first, short after; brackets, braces and barlines across sections; text styles; music and text fonts; spacing and minimum bar width; multimeasure rests; part defaults.
  - **Each template is checked for:** conventional order, transpositions and clefs, names, grouping, grand staves (piano, organ, harp), and fit on the page.
- **Page classes:** each template records a US page class. A-size users get the nearest equivalent (Letter → A4, 9×12 → B4, 11×17 → A3). All other sizes remain available.
- **Big Band design (owner T1):**
  - 11×17 landscape.
  - **Order:** Alto 1, Alto 2, Tenor 1, Tenor 2, Bari; Trumpets 1–4 (B♭); Trombones 1–3 and **Bass Trombone**; **Piano, Guitar, Bass, Drums**.
  - **Grouping:** a bracket per horn section; the rhythm section bracketed, with a brace on the piano; barlines joined within each section.
  - **Transpositions:** altos and bari in E♭; tenors and trumpets in B♭; guitar and bass sound an octave lower; drums on a five-line staff with a drum-kit map.
  - **Layout:**
    - one system per page (18 staves), readable, with room for chord symbols on piano and guitar;
    - tighter spacing within sections, wider between them, extra room above the rhythm section;
    - **4–8 bars per system**;
    - long names on the first system, short after;
    - large boxed rehearsal marks;
    - tempo and style text above the saxes.
  - **Parts:** portrait Letter (or A4), multimeasure rests, slashes and chord symbols in the rhythm parts.
  - **Judged on real music**, not empty scores. Test material: sax soli in sixteenths and eighths; brass shouts with accents, marcatos, falls and doits; rehearsal and style text; dynamics in every section; chord symbols with slashes and comping; walking bass; drums with time and fills; a sparse ballad and the densest tutti.
  - **Measured:** bars per system, systems per page, no overflow, minimum distances.
  - **The owner's verdict decides.**
  - The owner's later personal preference: the layout of their own chart *I Just Might* (see section A).
- **Custom templates:** Save as Template (name plus category, existing or new); user categories; supplied templates are never overwritten.
- **Fonts:**
  - The music font is a style setting, changeable at any time without rebuilding; switching back restores the original look.
  - **"Jazz handwritten" look** = music font + matching text font + handwritten-style chord symbols, set together.
  - **Font picker** in Style and New Score: real musical excerpts; filters for engraved, handwritten and jazz.
  - **A missing font** gives a clear notice and is never silently replaced in the saved score.
  - **Compatibility test before accepting any font:** it loads; a coverage score shows no missing symbols; no overlaps; a reference picture is kept.
  - About › Fonts lists the licences.
  - Fonts in current Jubelle: Leland (default), Bravura, Petaluma, MuseJazz, Finale Maestro, Finale Broadway, Gootville, MScore/Emmentaler, plus Sebastian, Eugene, Leipzig.
- **Falls and jazz articulations** — the requirements behind the rework:
  - fade during the fall; no pitch snap-back while the release sounds; smooth natural curves;
  - instrument- and symbol-specific behaviour: trumpet rough and smooth falls, trombone slide, sax fingered or lip;
  - length in milliseconds, scaled by tempo and register; small repeatable variation;
  - the same for doits, scoops, plops, bends, glissandos and the jazz turn;
  - a pitch bend must not affect other notes sounding on the same instrument;
  - sample-based falls via plug-in libraries with key switches (to investigate).
- **Gain (P1, owner-approved method):**
  - a defined test note per instrument at about −20 dBFS RMS;
  - a per-instrument gain table from measurements;
  - dynamic range kept; headroom checks;
  - a limiter only near 0 dBFS;
  - plug-in instrument trims.
- **Project pictures:** card image chooser (choose, position or auto-centre, remove). Stored beside the project, never inside the score file; survives restart, rename and move.

## Y. Refinement Phase (WRP = Windows Build Refinement Phase plan, 15 Nov; decisions D1–D9 approved in DA)
- **Branding:**
  - Jubelle colours: **#25252B** (dark), **#E600A9** (magenta accent), **#A855F7** (purple). Purple is used for the selected menu.
  - A full Jubelle theme with a consistent spacing and typography scale; compact dialogs (the owner found the Swing dialog too big).
  - No visible base-program wording; no third-party "getting started" or promotion screens.
  - Installer artwork and licence text are Jubelle's own.
- **The MuseSounds limitation** is shown as a quiet status line, not a start-up warning [WRP §1.2a]. (For Jubelle Next: no base-program sound engine at all; realistic sound comes through VST3 and sample libraries.)
- **Projects import ("Bring into Jubelle")** [WRP §1.3]:
  - a slim bar on scores opened from outside Projects ("Add to Projects… · Not now");
  - Add asks for a category and name, creates the project folders and **copies** the file (the original is never moved or changed);
  - asks once on first save ("Don't ask again for this file");
  - duplicates detected by original path and content fingerprint;
  - Import… handles several files at once.
- **Swing problems observed in the legacy build** [WRP §1.4] (relevant to BUG "swing worse"):
  - presets bunched together at real tempos (10–25 ms apart per offbeat), and only timing changed;
  - "Basie" made offbeats softer, the opposite of big-band phrasing;
  - **a plain "Swing" text in the score silently overrode the feel chosen in the dialog**;
  - the swing marking was drawn too small;
  - the dialog was too big.

  **Requirements for Jubelle Next:**
  - presets clearly distinct;
  - a text marking must never silently override the user's chosen feel (explicit, visible precedence);
  - the marking at metronome-mark size;
  - a compact dialog with presets and an "Edit values…" section;
  - saved custom feels.
- **Swing research to use** (public literature, cited in WRP §2; to be re-read in the specification room):
  - Friberg & Sundström, *Music Perception* 19(3), 2002 (ratio depends on tempo; ~3.5:1 slow to ~1:1 fast; short note ≥ ~100 ms; soloists swing less and sit behind on downbeats, synchronised on offbeats);
  - Datseris et al., *Communications Physics* 2022, "Downbeat delays are a key component of swing in jazz";
  - Corcoran & Frieler, "Playing it straight" (Weimar Jazz Database: soloists' eighths about 1.3:1);
  - Dittmar, Pfleiderer & Müller, ISMIR 2015 (ride ratios 1.0–3.3);
  - Lee Bash, "Where's the Groove", *The Instrumentalist* (rhythm section behind when slow, aligned at 120–180, ahead when fast);
  - Schuller, *The Swing Era*; Korall, *Drummin' Men* (the Basie rhythm section: even four-to-the-bar guitar and bass, hi-hat time);
  - jazz-education guides (Wiskirchen; Jazz at Lincoln Center; Karns) for Basie articulation: unmarked quarters short; eighths long except before rests and at phrase ends; the last offbeat of a phrase accented and clipped; kicks accented; tight ensemble.
  - Reference recordings for the owner's A/B listening: *One O'Clock Jump*, *Jumpin' at the Woodside*, *Swingin' the Blues*, *April in Paris*, *Corner Pocket*, *Li'l Darlin'*, *Splanky*, *Shiny Stockings*.
  - **Owner's REQ:** research another professional application's swing controls first, and do not lock the 2.5:1–3:1 proposal.
- **Proposed role-aware Basie model** (planned in WRP §2.4, owner listening required):
  - ride and hi-hat on the drummer curve;
  - horns on a lower ratio, downbeats slightly behind, offbeats with the cymbal;
  - guitar and bass in even quarters (the guitar short and light);
  - tempo-dependent placement;
  - horn articulation rules in playback only;
  - a tight ensemble with no random timing;
  - Light (soloist-like), Medium (moderate triplet feel), Heavy (shuffle-like, keeps unevenness at speed);
  - testing at 80, 120, 160, 200 and 240 bpm, with measured ratios, then the owner's A/B listening.
- **Repeats in Properties:** a "Repeat playback" section for any repeat barline, volta, jump (D.C., D.S.) or marker (Segno, Coda), with everything the Repeats dialog offers. The Repeats dialog remains as the whole-score overview.
- **Linked passages, the owner's interface fixes:**
  - no technical text on screen;
  - an on-screen bracket with a link icon and the leading staff's name (never printed);
  - right-click "Link to…" with the target staves picked in the score;
  - a Properties section (what follows, Re-sync, Unlink);
  - "your own" notes marked with a small dot in editing view.
- **Courtesy accidentals interface:** a dedicated group with a small live example per rule; presets Off / Standard / Thorough; a score on/off toggle.
- **Updates (D6, approved):**
  - Stable and Testing channels; development builds are never offered;
  - automatic checks off by default (Help › Check for updates…); offline, silent;
  - shows version, channel and notes, with Download and install / Later / Skip this version;
  - verification: HTTPS from the release host only; the checksum file's Ed25519 signature checked against a built-in public key; SHA-256 must match; any mismatch stops and deletes the download;
  - in-place upgrade with rollback; user data outside the program folder; the previous installer kept for "Reinstall previous version";
  - the private key is held by the owner only.
- **Crash reporting (D7, approved: private repository, browser submission):**
  - a crash handler plus a "session open" marker; on next start: Review report / Send / Don't send;
  - **contents:** version, OS, crash type, stack as module plus offset only, cleaned last log lines;
  - **cleaning:** user name and paths replaced; titles, file names and note content removed; tokens and e-mails removed;
  - memory dumps off by default, opt-in per report with a warning;
  - "Send" opens the browser on a pre-filled issue in a private tracker, with no stored token;
  - crash signatures group duplicates (+1 instead of a new issue); version labels show regressions;
  - debug symbols kept privately; works offline (sending waits).
- **Condensing:** the owner changed direction from a condensed *copy* to **live condensing in the full score** (see `condensing-requirements.md`). Settings and overrides are stored with the score; the condensed display is never saved, played, exported or put into parts.

## Z. Apply Part Layout, title-page alignment, articulation playback levels
Sources: APL = Apply Part Layout proposal, 14 Nov (built; the owner had not reported on it); TPA = Title Page Alignment proposal, 14 Nov (built; the owner's hands-on test passed); APO = Articulation Playback Passage Overrides design, owner decisions 14 Nov.
- **Apply Part Layout** [APL]:
  - Format the source part (e.g. Trumpet 1), then **Apply Part Layout…**: choose the source and tick destination parts (Select all / Clear); nothing is ticked at first.
  - **Copied:** system breaks, page breaks, keep-together marks, system locks, per-bar widths, staff spacers (skipped where the staff count differs), and page and spacing settings (size, margins, staff size, distances, spacing, multimeasure-rest settings).
  - **Never copied:** notes or any markings, text, chord symbols, repeats, tempo, instruments, names, or the positions of individual elements.
  - The destination's own layout items are **replaced, not mixed**. Section breaks are left alone.
  - **Before applying,** each part shows a status, ✓ Matches or ⚠ Partly, with plain sentences explaining each issue (e.g. a break inside a multimeasure rest has no effect; a missing title frame; different staff counts).
  - Option: "Skip breaks that fall inside this part's multimeasure rests".
  - Applied as **one undo step**, followed by a per-part report.
  - A one-off copy: no automatic sync afterwards.
  - Questions put to the owner: replace vs mix (replace recommended); copy page settings by default (recommended); copy breaks inside multimeasure rests or skip them; whole part only or a range of bars later; menu placement `[confirm]`.
- **Title-page alignment** [TPA]:
  - Align left, centre horizontally, align right; align top, centre vertically, align bottom; centre on both axes; distribute horizontally and vertically (3+ items: equal gaps, the outer items stay put).
  - **Align to:** Page / **Margins** (default) / Each other (offered for 2+ items; the group's edges or centre stay put). With several items and Page or Margins, they move **as a group**, and the command name says so.
  - **Where:** a Format › Align submenu, the right-click menu, and a button row in Properties (with tooltips); assignable shortcuts.
  - **Alignable:** frame text (title, subtitle, composer, lyricist, part name, other), images, and other free text (horizontally only).
  - **Never moved:** notes, rests, staves, bars, systems, frames. Each refusal gives a plain reason.
  - Items attached to the music: horizontal centring only.
  - Items on different pages are aligned page by page.
  - A move that pushes text outside its frame still happens, with a warning.
  - Frame text centred to the margins becomes "centre-aligned" so it stays centred when edited.
  - **Guarantees:** positions only (no size, font or aspect change); one undo step; a part's title page is separate from the score's.
  - Tests: positions checked to a fraction of a millimetre, on odd and even pages with different margins.
- **Articulation playback levels** [APO, owner decisions]:
  - **Order of precedence for each articulation:** passage → instrument → whole score → built-in default.
  - A **passage** is a hidden, never-printed playback line over the selection, one per instrument in the selection, covering the selected bars or beats.
    - It moves with inserted or deleted bars and with copy and paste; drag its ends to resize; delete it to remove the override.
    - It is shown in grey when invisible items are shown, labelled e.g. "Playback: stacc. 25%".
    - Overlapping passages on the same instrument: the later-starting one wins, per articulation (the owner was asked to confirm this) `[confirm]`.
  - **Editing:** right-click › Articulation Playback for Selection… opens a small popup listing **only the articulations present** (with "Show all").
    - Each row shows the value and its source ("set here ✕" in magenta, or "from Trumpets" / "from whole score" in grey).
    - ✕ resets a row; clearing all rows removes the line; each change is one undo step.
    - The same rows appear in Properties when the line is selected.
  - **The Articulation Playback dialog** has a Passages tab: a list with Go to and Remove, and the precedence chain shown (e.g. Global 50% → Trumpets 40% → bars 33–40: 25%).
  - **Settings per articulation:**
    - length (e.g. staccato %, rooftop accent);
    - loudness (accent intensity);
    - for falls, doits, scoops, plops, lifts, smears and bends: start, range, length and curve;
    - for the jazz turn: speed, width, start;
    - for glissandos: start and speed.
  - **MIDI export:** the overrides are not applied for now. Audio export and the saved score keep them.
  - **Written notation is never changed.**

## AA. Joint layout system (G3 = Joint Layout Design, **approved by the owner 15 Nov**, with its recommendations adopted)
One layout system combines three things: improved collision avoidance, rule-based engraving overrides, and magnetic layout.
- **Engraving rules:**
  - **Scope:** the whole score, one instrument, or one family (woodwind, brass, strings, voices, keyboards…).
  - **What a rule can control:**
    - placement above or below (e.g. dynamics always below, even for voices; slurs above for two voices; articulations at the stem end in beamed groups);
    - minimum distances from the staff or notes;
    - shape (slur and tie height and curvature limits; stem direction in beamed groups);
    - beams (e.g. beam across rests; flat beams for repeated notes);
    - spacing (e.g. extra space below a staff with lyrics; a minimum gap in crowded passages).
  - **Presets:** Standard, Jazz big band, Choral, Orchestral. Users can save their own (Engraving presets).
  - Rules are saved with the score only when changed, and they are undoable.
- **Collision avoidance:**
  - It finds real overlaps between items of different kinds, using exact outlines: dynamics vs lyrics, articulations vs slurs and ties, text vs hairpins, rehearsal marks vs tempo and system text, tuplet numbers vs slurs, condensing labels vs text.
  - **Priority table** (the more important item stays): notes > articulations > slurs and ties > dynamics and hairpins > lyrics > text > rehearsal marks and tempo.
  - The moving item tries a small vertical move first, then a limited sideways move, then a further vertical push.
  - The same overlap definition is used by Proofread's collision checks.
- **Magnetic layout**, three behaviours, each switchable:
  1. **Magnetic rows:** items of one kind line up across a system (dynamics with hairpins, expressions, lyric lines, rehearsal marks with tempo). An item leaves its row only to avoid a collision and returns when it can.
  2. **Sideways nudging** for text-like items (dynamics, expressions, staff text, chord symbols): **default ½ space, maximum 2 spaces**. A dynamic never leaves its note's beat.
  3. **Steadiness:** positions are worked out from defaults each time (no creep); only affected systems move; a small hysteresis margin avoids jitter while editing.
- **Manual overrides always win.** A dragged item, or one with automatic placement off, is never moved; it becomes an obstacle the others avoid.
- **Defaults:** **on for new scores, off for existing scores**, so existing scores look the same until switched on. With everything off, the layout is the unmodified default.
- **Settings:** one style page with magnetic layout on/off (and each behaviour), the sideways limit, collision avoidance on/off, and an editable rule list with presets.
- **Performance target:** no more than about 10% extra layout time on a 39-staff score.
- **Interactions:** condensed staves take part like ordinary staves; linked-passage markers don't; title-page items keep their fixed positions; courtesy-accidental parentheses are part of the note outlines.
- **Literature basis:** Gould, *Behind Bars* (standard practice). Another product's published documentation (sideways nudging of text) was cited as a black-box reference.

## AB. Phase 5 playback features and Apply Part Layout decisions (P5P = Phase 5 Plan, 14 Nov; approved)
- **Apply Part Layout, owner decisions (14 Nov 13:47)** — these resolve the `[confirm]` items in section Z:
  - replace, not mix;
  - page and spacing settings copied by default (left untouched when off);
  - breaks inside multimeasure rests copied by default, with a warning and a skip option;
  - **whole part only** (a bar range later);
  - one undo step; no music changed; no ongoing synchronisation;
  - the source is chosen, or preset when the dialog is opened from a part.
- **Articulation playback dialog (score-wide, saved in the score):**
  - staccato, staccatissimo, tenuto and rooftop-accent (marcato) length as a % of the written note;
  - accent and marcato loudness;
  - falls, doits, scoops and glissandos: duration, pitch range, speed (curve);
  - the jazz turn plays a real turn (upper, main, lower, main) at a tempo-linked speed;
  - sensible limits so extreme tempos still sound right;
  - per-instrument overrides (e.g. shorter staccato for trumpets than strings).
- **Swing, following the black-box model of another professional application's published "rhythmic feel" concept:**
  - **Feels:** Straight; Light, Medium and Heavy (tempo-dependent: a low tempo, a high tempo and a ratio at each, or one ratio at all tempos); fixed 2:1 and 3:1; Basie; custom feels.
  - The swing amount is shown as a ratio **and** a percentage; eighths or sixteenths can be swung.
  - **Where it applies:** the whole score; from a point in the score (a swing text with a feel choice); one instrument.
  - The first Basie definition (≈2.2:1 at ≤100 bpm easing to ≈1.6:1 at ≥220 bpm; offbeats ~8% softer and ~90% length) was **superseded** by the research-based v2 (section Y), and the owner reported the result as worse than the base program. So **no** Basie numbers are settled `[confirm]`.
  - Turning swing off gives straight playback.
- **Swing marking position:** just above the first tempo marking (or at the start). It updates when the swing changes and is removed when swing is turned off. It is ordinary printed text that is recognised so it is never duplicated, and it can be switched off. Options: text only / text plus equation (two eighths = triplet quarter and eighth, in the music font) / the user's own description.
- **Repeats:**
  - "Play this repeat" per repeated section and volta (Properties); when off, playback goes straight on and **the printed repeat signs stay**;
  - Playback › Repeats…: every repeated section (bars, rehearsal letters) with a checkbox, plus Play all and Play none;
  - D.C. and D.S. jumps keep their own "play repeats" option.

## AC. Sound libraries (PLE = Playback Libraries Evaluation, 15 Nov; owner decision P2: recommend, don't bundle anything that can't be redistributed)
- **Current Jubelle:** a built-in General-MIDI-style SoundFont (the base program's), level-balanced. For Jubelle Next, the base program's sound set is **not** reused (clean room); see DEPENDENCIES.
- **Player:** sfizz (BSD-2-Clause, SFZ player, available as a VST3 plug-in and as a library). It could be built in later (owner decision).
- **Free libraries recommended to users (not bundled):**
  - VSCO 2 Community Edition (CC0; ~3 GB; orchestral; no sax section);
  - VCSL (free; ~5 GB; tenor sax, percussion);
  - Virtual Playing Orchestra (mixed CC licences, some BY-SA: don't bundle);
  - GeneralUser GS (permissive own licence; uncertain sample provenance: bundling is the owner's call).
- **Realistic big band** (saxes especially) needs commercial or physical-modelling libraries via VST3.
- **Needed for usability:**
  - choose a plug-in instrument and preset per instrument, saved with the score's playback setup;
  - key switches for articulations (staccato, falls, mutes);
  - per-instrument level trims for plug-ins.
- **The owner's listening test:** the 40-bar big band chart and a ballad, judged on tone, dynamics (pp–ff), falls and swing, section blend, and CPU and memory.

## AD. Additional observations (OWA = Outstanding Work Audit, 17 Nov)
- **Proofread "preparation" checks that exist:** a long rest with no cue, no tempo, no title, no composer, bar numbers off, long stretches without rehearsal marks; and voice 2 crossing above voice 1 on one staff.
- **Planned:** section voicing checks *between* instruments (spacing, crossing, lead doubled in the wrong octave); doubling-change warning time; a who-is-playing overview.
- **A shared Properties pattern** "value / default / Use default": every setting that can be set at several levels shows where its value comes from ("set here", "from whole score", "from [instrument]", "default"), lets the user choose the level to edit, highlights values that are set, and has a clear "Use default". Built once and used everywhere.
- **Exported audio files must actually have the chosen bit depth and sample rate**, checked automatically.
- **Platform:**
  - credentials (e.g. a video-upload connection) stored in the OS secure store: Windows Credential Manager, macOS Keychain;
  - FFmpeg-style components available on both platforms;
  - macOS signing with **Jubelle's own** Developer ID (or unsigned/ad-hoc until then).

---

## Withheld (uncertain)
- Instrument timing and level figures quoted from the legacy implementation's own internal measurements (e.g. per-instrument gain values, internal pitch-bend resolution): implementation-specific, so withheld.
- Descriptions of how the base program's layout engine orders and places markings: internal behaviour learned from source reading, so withheld. Black-box layout requirements are kept in section AA.
- The legacy condensing architecture (display staves, internal data structures): implementation, so withheld. Behaviour is kept in `condensing-requirements.md`.
- Details of how the legacy Apply Part Layout and title alignment were stored in the base program's file data: implementation, so withheld.

## Documents read for this brief
Read in full: Requirements (authoritative, 14 Nov); Outstanding Requirements (17 Nov); Decisions Adopted (15 Nov); Release Candidate 2 (18 Nov); Complete Build 1 checklist (17 Nov); Requirements to Phase Mapping; Build 1 Feedback Assessment (17 Nov); Big Band Harmony proposal and implemented (18 Nov); Condensing Specification (18 Nov); Engraving Standards Audit (17 Nov); Menu and Properties Reorganisation (17 Nov); Handoff (17 Nov); Phase 6 Decisions; Development Roadmap Decisions; Phase 6 Plan (expanded); Additional Requirements Assessment (15 Nov); Windows Build Refinement Phase plan (15 Nov); Apply Part Layout; Title Page Alignment; Articulation Playback Passage Overrides; G3 Joint Layout Design; Phase 5 Plan; Playback Libraries Evaluation; Outstanding Work Audit (17 Nov).

**Allowlisted but not yet screened** (for the next screening pass): Phase 5 Status; Phases 2–4 Report; G2 Report; CP1, RB1, RB2, RB3 checklists; Release Candidate 1 Results; Web Version Feasibility Assessment; Development Roadmap (feature-complete first). These are mostly build checklists of features already covered above; a follow-up pass should confirm nothing is missing `[confirm]`.

## AE. Later screening pass (coordinator, 1–2 Dec): RC1 and RB3
- **RC1** (Release Candidate 1 Results, 18 Nov):
  - **MP4 check targets:** white printed pages (≥ 96% white), no cursor, sound 0 ms offset with correlation 1.000 against a WAV export.
  - **A defect found and fixed:** the encoder's start-up delay made the video sound 38 ms late. Requirement: compensate for encoder priming so the audio is sample-accurate. Checks compare loudness envelopes.
  - **Installation:** installs alongside other notation programs; uninstalls cleanly; other programs' files, settings and registry untouched. These are verified with negative controls.
  - **Release signature:** a one-byte-damaged file and an altered checksum list are both refused, before and after publishing.
  - **The updater must contain the release public key.** A packaging check unpacks the installer to confirm it.
  - **macOS:** no in-app updater in the legacy build. Jubelle Next needs one on both platforms.
  - **Editing target:** entering one note on a 39-staff score in under 100 ms (legacy: ~73 ms with every layout feature on).
  - **Testing channel:** Testing releases are offered only when switched on in Preferences.
- **RB3** (15 Nov), the owner-approved redesign mockups as built:
  - **Home:** a top bar with the Jubelle logo and name; tabs Scores, Templates, Extensions (plug-ins), Learning; a Settings cog.
  - **Controls:** rounded corners on buttons, fields, dropdowns, popups and dialogs.
  - **Score window:** panel titles in purple capitals; Properties sections as rounded cards; palettes as rounded tiles; a purple underline on the open score's tab; a filled purple Play button; a charcoal desk behind the page in the dark theme.
  - **A status-bar line** says which sound source plays the score, with details on hover.
  - **Linked passages:** hand-changed notes get a magenta dot (on screen only); Re-sync clears it; "All linked passages…".
  - **Plug-in presets:** a Preset list and Open preset file… in every VST3 window; the choice is saved with the score.
  - **Light theme** must stay readable.
- **RB2** (15 Nov):
  - The "Jazz handwritten look" and "Standard engraved look" are each **one undo step** and never change notes.
  - The updater looks only at the product's own releases and contains no other vendor's update addresses (checked automatically).
  - A crash report is offered only after an abnormal exit.

## AF. Projects, New Score, chord identification, courtesy accidentals (P24 = Phases 2–4 Report, 14 Nov)
- **Projects page:**
  - **Recent:** the 10 most recently saved scores, by real last-saved time, newest first, no duplicates; updated after Save and Save As; correct after restart, rename or move.
  - **Categories with counts:** create, rename, delete (refused while the category still holds projects), reorder by drag or Move up/down, Show in folder.
  - **Tags:** add; filter by several at once with All / Any matching; remove one filter or clear all; case-insensitive and reused across categories.
  - A score can be in **several categories** without copying files.
  - **Project cards** are square, with the user's image or a branded default tile. The ⋯ menu offers Open, Rename, Move, Categories & tags, Card image, Show in folder.
  - **Card image:** choose an image; drag to position it in a square crop or use Auto Center; exact preview; one stored image; Cancel keeps the old one, Remove restores the default; the score file is never touched.
  - **Rename** updates the folder, the score file and the project information, and can optionally change the printed title as an undoable edit.
- **Home:** Projects, Plug-ins, Template Library (start a new score from any template), Learning Center, Settings. No account features, no online-conversion service.
- **New Score:**
  - Everything a standard new-score flow offers: instruments (one up to a full ensemble), templates, title and score information, key, time, tempo, pickup.
  - Plus a **Project row**:
    - Composition name (defaults to the title);
    - Category, with "New category…" inline; the last category used is remembered;
    - "Will be saved in: [Product] Projects › Category › Name";
    - a note when a number will be added because the name exists; existing projects are never overwritten.
  - Templates for the chosen category are listed first ("Suggested for Big Band - Jazz Band").
  - Done creates the project folder and all subfolders, then saves the score into it with a crash-safe save. If creation fails, the empty folder is removed.
- **Courtesy accidentals:**
  - "Add courtesy accidentals automatically", **off by default**, with "Also in other octaves" (e.g. after F♯ in bar 1, the next F in bar 2 shows ♮);
  - updated live as the user edits; switching off removes them;
  - later: rule types such as "only across a system break" and "keep for two bars".
- **Identify chords** (Tools and right-click):
  - adds a chord symbol per beat of the selection, above the top staff;
  - names triads, 6ths, 7ths, 9/11/13, sus and altered dominants (♭9, ♯9, ♯11, ♭13, ♯5, ♭5, alt);
  - handles an omitted fifth; inversions as slash chords (C/E); follows the written enharmonic spelling;
  - works across staves at concert pitch; never replaces an existing symbol; one undo step;
  - writes a standard spelling (e.g. m7b5, maj7), with the display following the chord-symbol style;
  - unusual clusters are not named (nothing is guessed).
- **Engraving presets:** save the score's whole style as a named preset; apply presets to any score (undoable); presets are plain style files in the user's Styles folder.
- **Linked passages, the full design as stated to the owner:**
  - select a passage → Link to… → pick the target staves → tick what to sync (rhythm and positions, durations, articulations, dynamics and expressions, slurs, ties and other markings);
  - each edit is copied **in the same undo step**, and targets keep their own pitches and octave;
  - hand-changed target notes are marked as the user's own and skipped by syncing; Re-sync brings them back;
  - an on-screen bracket and link icon (never printed); a Linked Passages panel;
  - inserting or deleting bars outside a link shifts it; inserting inside extends it; deleting the whole passage removes the link.
- **Condensing setting** as first designed: "Condense instruments automatically", **off by default**, with per-group and per-passage overrides; staff names and labels automatic but editable.
- **Coexistence and app checks** that existed: accented (non-ASCII) file names; save-over; exports and re-imports.

## AG. Linked passages, courtesy rules, condensed copy: behaviour as delivered (G2 = G2 Report, 14 Nov)
*Requirement-level behaviour only. Implementation notes from that report are excluded (they describe the legacy code).*
- **Linked passages:**
  - Linking changes nothing at the moment of linking.
  - The sync options can be changed after linking.
  - Unlinking one staff leaves the others linked; unlinking the leading staff makes the next staff lead.
  - Links move with bars inserted before them, shrink when bars inside are deleted, and move with cut-and-paste; a pasted copy is not a second link.
  - Hand-edited target notes are remembered across save and reopen.
  - A rhythm change involving tuplets or grace notes in a linked passage is **refused with a message**, never guessed.
  - Links are never printed; they are visible on screen only.
  - Limits accepted for that version, to be lifted in the new design where feasible: voice 1 only; full score only.
- **Courtesy accidental rules** (each separate; none acts while courtesy accidentals are off):
  - for how many bars after the change: 1–4 (default 1);
  - also after changes on the instrument's other staves (piano right and left hand), default off;
  - show in parentheses, default off: display only, never stored; user-added parentheses kept; needed accidentals never parenthesised.
- **Condensed copy** (owner decision 14 Nov, 18:51):
  - An app setting "Enable condensed scores", **off** until switched on; never stored in a score; nothing switches it on by itself.
  - "Condensed score…" lists the player pairs that can share a staff and where the copy will be saved (`<name> (condensed)` next to the score). The copy is made or updated only on Create or Update.
  - **The original score is never changed** (byte-for-byte; nothing added to undo).
  - Per system: unison → one voice with **a2**; same rhythm → chords on one stem; different rhythms → two voices; one player alone → **1.** or **2.**; both resting → rests.
  - Divisi: where the music doesn't fit, both players get their own staves back **on that system only** (crossing parts, several voices, tuplets that would have to move).
  - System breaks are fixed first, so sharing never reflows the music.
  - The second player's markings (ties, slurs, hairpins, dynamics, texts) move with their notes; dynamics are not doubled.
  - Staff named "Trumpet 1.2" on shared systems; its own name on separate ones.
  - Update replaces the copy after a warning and a confirmation tick; it refuses while the copy is open; it never replaces a different file with the same name; it writes through a temporary file.
  - Manual overrides in the copy: Keep these bars separate / Condense these bars / Condense automatically (undoable, saved in the copy, reused at the next update, applied per system).
  - Only neighbouring single-staff woodwind and brass pairs of the same instrument; strings, keyboards, voices and percussion are never condensed.
  - Accepted limits then: pairs only; no parts; multimeasure rests off in the copy; cross-system second-player lines left out and **counted in a report**; overrides remembered by bar number.
  - **Live condensing in the full score** is a long-term goal, to be revisited after the planned features are complete; not guaranteed. (The later Condensing Specification, 18 Nov, in `condensing-requirements.md`, supersedes this where they differ.)
- **Test expectation carried forward:** a 48-bar mixed four-trumpet case where every note keeps its time and pitch in the condensed result.

## AH. Phase 5 behaviour decisions (P5S = Phase 5 Status, 14 Nov)
*Implementation notes excluded.*
- **Overlapping articulation-playback passages** on the same instrument: the later-starting passage wins, decided separately for each articulation.
- **Two articulations on one note** (e.g. accented staccato): the legacy rule averaged their lengths, with an accent counting as 100%. That rule came from the legacy engine, so it is **not adopted**; the new playback spec must decide this independently and raise it as an owner question.
- **MIDI export** did not use the articulation-playback settings, but audio export did. Carried forward as an owner question, not as a rule.
- **Repeats…** sits in a top-level **Playback** menu.
- **Play this repeat:** set on a repeat barline or a volta (Properties panel), and in Playback → Repeats… with Play all / Play none. The repeat signs stay printed.
- **Properties panel, articulation playback rows:** a "Set for" scope (passage, instrument or score); a value and a reset; shows "varies" across instruments; hidden for other element types.
- **Swing:** Basie feel at slow and fast tempos; Straight per instrument; a Swing text with a Heavy feel; automatic swing-marking styles, with update and removal.
- **Apply Part Layout:** take one part's formatting (breaks, locks, widths, spacers) and apply it to chosen parts. It has a preview, messages, a report and one undo step; the full score and the source part are unchanged.

## AI. Acceptance expectations from the CP1 checklist (14 Nov)
*Only owner-facing expectations are taken. Build and CI details are excluded.*
- **The kind of test the owner expects:**
  - open, edit, save, close and reopen with the edit kept;
  - save over an existing file;
  - PDF, MusicXML and MIDI export, then re-import;
  - a separate data folder;
  - install and uninstall leave other notation apps alone.
- **Title-page alignment:** Format → Align → Centre horizontally / Align to Page moves only positions; one undo.
- **Switching every courtesy option off** returns the score to exactly how it looked before.
- **"Enable condensed scores"** stays off when a score is created or opened.
- **Problem reports** give the step number, the action, what was expected and what happened, with an optional screenshot. This informs the Report a Bug design.

## AJ. Templates, plugins, falls (RB1 = RB1 Build Results, 15 Nov)
- **Templates as requested by the owner** (the instrument lists and layouts are owner requirements; the legacy template *files* came from MuseScore and are **excluded** — every template must be authored anew):
  - **Big Band:**
    - 11×17 landscape (A3 when the default page is A4);
    - order: saxes, trumpets, trombones (the 4th is **Bass Trombone**), then Piano, Guitar, Bass, Drums;
    - section brackets, a piano brace, bar numbers shown, a jazz/handwritten look;
    - an open question: whether 8 bars of dense writing per system is too tight.
  - **Solo + Piano:** 11 templates (e.g. Clarinet, Horn, Viola), US Letter, with the right transposition and clef, and the piano on two staves.
  - **Chamber Music:** Piano Trio and String Trio, 9×12; the strings bracketed.
  - **Page size** follows the user's default: US or international.
  - **Parts don't inherit the full-score spacing or page:** a Big Band part is portrait Letter at normal size.
  - Earlier open owner questions, to carry forward:
    - T6: Big Band + Vocal, Little Big Band, Jazz Octet and Studio Orchestra instrumentation; the Jazz Lead Sheet look;
    - Blank Custom Score: use the product's general style.
- **Startup:** no first-launch setup; no warnings about third-party sound services at start.
- **Plugins page** (on the home sidebar): Install plugin from file…, Open plugins folder, enable / disable / remove.
- **Swing marking:** the same size as a tempo marking. An ordinary "Swing" text uses the feel chosen in the Swing dialog, and the Light, Heavy and Basie feels must sound different. The presets are to be redesigned (legacy R5).
- **Falls (built-in sounds):**
  - no snap back at the end;
  - a fade as they drop;
  - a smooth pitch path;
  - doits, scoops and glissandos also smooth;
  - still to come: instrument-specific fall shapes and fall lengths in real time.
- **About** dialog; installer artwork in the product's own branding.

## AK. Web version (WEB = Web Version Feasibility Assessment, 17 Nov)
*The legacy findings depend on the MuseScore code base's own web configuration, so they are **excluded** as technical input. Only the owner's intent is kept.*
- A browser version is a **future track** and must not delay the desktop product.
- The direction recommended then: a **browser companion** first (open, view, play, comment, light edits), using the same file format and the same engine. A full browser editor would come only if measurements justify it.
- **Implication for the new architecture (a requirement, not a design):** the notation core should be buildable without the GUI toolkit and without threads, so that a later WebAssembly target stays possible. Constraints a web target imposes:
  - a file-access abstraction (browser storage, import and export);
  - an audio-output abstraction;
  - PDF download instead of printing;
  - no native plugins.

## AL. Testing register (DRF = Development Roadmap, feature-complete first, 14 Nov §9). Only items not already captured above.
- **Chord Identifier:** works on a selection or the **whole score**; **Roman numerals**; highlighting; undo.
- **Linked passages:** in a part (not the full score), the dialog explains that links are set up in the full score. "Show" highlights a linked staff's bars.
- **Title-page alignment:** each command; relative to Margins, Page or Each other; distribute; undo; **refusals** with messages.
- **Proofreading:** each check; jump to the problem; dismiss; mark as intentional.
- **Live tempo:** steady, rit., accel. and rubato; re-record a section; five storage conditions (from the requirements); follow-me playback; tests on real hardware.
- **Page turns:** suggestions, review, apply; manual breaks are kept.
- **Magnetic layout:** on/off; manual positions are kept.
- **Video export:** page ranges; repeats, D.C., D.S. and Coda; quality settings; rendering in the background.
- **Large scores:** the owner's 39-staff score and larger; long sessions.
- **Order of the owner's process:**
  - feature-complete first;
  - then a comprehensive build;
  - then **stabilisation and optimisation** (profiling, large scores, fewer recalculations, memory);
  - then macOS;
  - live condensing revisited only after that.
- **Owner's hands-on checklist format:** for each test, where to find the feature, what to do, what you should see, what would mean something is wrong, a pass/fail box and space for notes. Critical work comes first (create, save, reopen, compatibility), and dependencies between tests are marked.
- **Later capability:** MIDI pedal input for live tempo.
- **Backlog, approval-dependent:** a YouTube connection (sign-in screen and permission to be approved); Learning Center content in the final phase.
