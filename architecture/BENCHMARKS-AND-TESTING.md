# BENCH-T: Benchmarks, score corpus and regression testing

| Field | Value |
|---|---|
| Status | **Reviewed (agent)** (not yet approved by the owner). Reviewed by R2 and completed by R2b (fresh agents; `reviews/ARCHITECTURE-review-R2.md`); Blocker: none; Major fixes applied |
| Version | 0.6, 10 Dec 2026 (0.3: 4 Dec 2026; 0.4: 5 Dec 2026; 0.5: 9 Dec 2026) |
| Authoring session | A2 (`sessions/2026-12-01-A2-architecture-roadmap.prompt.md`), ENV-A |
| Related | `architecture/ARCHITECTURE.md` (ARCH-001; budgets in §9.2), `ROADMAP.md`; to be refined into SPEC-900 (performance) and SPEC-901 (testing) |
| Inputs | BR §8 (benchmarks, equivalence, corpus, regression suite); FB §M, §R (performance plan), §U (never weaken tests), §V (hands-on checklist); CR test obligations; BBH test material |

## 0. Plain-language summary for the owner
- We will only say "Jubelle Next is faster" when both programs did **exactly the same job**: the same music, the same steps, the same output, on the same computer.
- The test music comes from three places:
  1. **your own scores**, kept private on your machine and never put in any repository;
  2. **scores our tools generate** (for example a 40-staff, 300-bar orchestral score);
  3. **public-domain music** whose licence we have checked.

  We never use any files supplied with MuseScore.
- Every change to the program is checked automatically: thousands of tests, picture comparisons of engraved pages, and speed limits that fail the build if something gets slower. Then you do a short hands-on checklist, and **your verdict decides**.

---

## 1. Benchmark plan

### 1.1 Equivalence rules (normative)
**BT-R-01:** A comparison between Jubelle Next and another program (current Jubelle or any other) is reported as a comparison **only** when all of the following hold. Otherwise it is reported as two separate measurements and never as a speed-up.

| Rule | Requirement |
|---|---|
| E1 Same document | The same music in both programs, by one of these paths: **(a) identical input file:** both programs import the same MusicXML file (the strongest form); **(b) native-to-native:** each opens its own native file, and the two files are shown to hold the same music by an **equivalence check**: both programs export MusicXML and the normalised note content matches (pitches, durations, voices, markings in scope), or the two MIDI exports match in notated-rhythm mode. For path (b) the files must also match in what affects the measured work but not the notes (v0.2, R2 m-10): the same number of parts or layouts, the same page and staff size, no embedded images or sound data in one file only, and the same playback setup where playback is measured. Any remaining difference is listed in the report. The path used is recorded, and path (b) results are labelled "native-to-native". |
| E2 Same operation | A written, step-by-step procedure, identical for both programs: the same start state (cold or warm), the same selection, the same keystrokes or commands, the same end condition. |
| E3 Same output requirement | The same output: the same page size, staff size and number of pages laid out; the same PDF scope (all pages vs first page); the same audio format and sample rate; "first page visible" defined identically. When the two programs' engraving produces page counts that differ by more than 5%, layout, PDF and opening times are reported in the "not comparable" table (with pages listed per program), never as a speed-up (v0.2, R2 m-10). A "first page visible" time is always reported together with the "all pages laid out" time, because Jubelle Next shows the first page before finishing the rest; the first is a user-perceived latency, not a measure of layout speed. |
| E4 Same machine and conditions | The same machine, OS build, power plan (AC power, "best performance"), display scaling, antivirus state, no other user apps, disk state; the program versions recorded. |
| E5 Same measurement method | **External** measurement for both programs where an internal timer would favour one side: process start to the window's first paint (OS event tracing), input injection to pixel change (screen-capture timing), file timestamps for exports. Our internal counters are used only for Jubelle-Next-only diagnostics. |
| E6 Statistics | At least 10 runs (warm) and 5 cold runs (after a reboot or cache flush); median and p95; a 95% bootstrap confidence interval. A **difference is claimed only if the intervals don't overlap and the difference is ≥ 5%**. Every raw number is kept. |
| E7 Fidelity | A speed-up achieved by doing less (lower quality layout, skipped pages, lower sample rate) is not a speed-up. Output equivalence (E3) is checked, and quality is not traded for benchmark gains (FB §M). |
| E8 Same sound sources (added in v0.2, R2 M-9) | Playback start, playback under load, audio export and memory depend heavily on the sounds loaded. Comparisons of B-PLAY-1/2/3, B-AUDIO and B-MEM-1 are made only when both programs play **the same sound sources**: the same SoundFont file loaded in both, or the same VST3 instruments with the same presets, or sound disabled (for memory). "Each program's own built-in sounds" is never a comparison: those rows go in the "not comparable" table. Plug-in comparisons also need the same plug-in versions and buffer size. Current Jubelle hosts VST3 on Windows only, so plug-in comparisons are Windows-only. |

The current Jubelle can be driven through its user interface and through the **command-line export options** documented in the base program's published user handbook (black-box, user-level knowledge; LR-16). Its outputs are only measured, never copied into our product.

### 1.2 Reference machines
- **RM-W:** the owner's Windows PC. The specification is to be recorded `[owner]`.
- **RM-M:** an Apple-silicon Mac (M1 or later, 16 GB). Which machine is `[owner]`, as the owner may not have one.
- **CI runners:** used only for *relative* gates (§4), never for published comparisons.

### 1.3 Benchmark catalogue
Each benchmark has an ID, a document set (§2), a procedure, a metric and an output requirement. Budgets are in ARCH §9.2.

| ID | Area | Documents | Procedure (summary) | Metric |
|---|---|---|---|---|
| B-OPEN-1 | Opening | ORCH-40×300, BB-18×200, PIANO-DENSE, PAGES-500, owner set | from a running app, open the file | time to first page fully drawn; time to all pages laid out |
| B-OPEN-2 | Opening (cold) | as above | after a reboot: launch the app with the file | launch → first page drawn |
| B-IMPORT | MusicXML import | the same `.musicxml` in both programs (E1a) | File › Import or Open | time to first page; the import report |
| B-SAVE-1 | Saving | as above, after one edit | Save | UI blocked time; time until the file is complete on disk |
| B-SAVE-2 | Autosave cost | ORCH-40×300 | 200 scripted edits | per-edit UI time added by the journal and autosave |
| B-NOTE | Note entry | BB-18×200, ORCH-40×300 | type a fixed 64-note sequence at bar 100 of Trumpet 1 (keyboard input, same key map) | keypress → note ready to display (**processing latency**, SPEC-900-R-33, R-33a; *0.4*, was "keypress → note visible"), per note: p50, p95, p99; end-to-end (light from the screen) measured externally and reported, not budgeted |
| B-EDIT-1 | Local edit | ORCH-40×300 | change one note's pitch in bar 150 | input → repaint |
| B-EDIT-2 | Reflowing edit | ORCH-40×300 | insert one bar at bar 10 | visible repaint; complete relayout |
| B-EDIT-3 | Bulk edit | ORCH-40×300 | select all, add staccato to every eighth (Find and Select) | completion time |
| B-UNDO | Undo and redo | after B-EDIT-1..3 | undo, then redo, each step | input → repaint |
| B-LAYOUT | Engraving and layout | all sets | relayout everything (style change: staff size +5%; in Jubelle Next the layout caches are cleared first, font caches kept warm, so that the run is a full layout: SPEC-900 B-LAYOUT, SPEC-032 C-032-08; *0.6, R24*) | time to all pages laid out; pages produced (E3) |
| B-PARTS | Part switching | BB-18×200 | open each part view in turn | time to first page of each part |
| B-RENDER-1 | Rendering (screen) | ORCH-40×300 | scripted scroll through all pages at 100% and 200% zoom; zoom steps | frame times p50/p95/p99; dropped frames |
| B-RENDER-2 | PDF export | all sets | export the full score (and all parts for BB) to PDF | wall time; page count; PDF validates |
| B-MIDI | MIDI export | all sets | export | wall time |
| B-PLAY-1 | Playback start | ORCH-40×300 and BB-18×200, with the same SoundFont file in both apps, or the same plug-ins (E8); built-in sounds only for Jubelle-Next-only gating | press Play at bar 1, then at bar 200 | press → first sample at the output (loopback capture) |
| B-PLAY-2 | Playback under load | ORCH-40×300 | play 5 minutes while editing | dropouts (loopback analysis); CPU |
| B-PLAY-3 | Re-preparation | BB-18×200 | edit during playback | edit → changed sound audible |
| B-AUDIO | Audio export | BB-18×200 | export WAV 44.1 kHz/24-bit, the same SoundFont in both apps (E8) | wall time; file verified |
| B-MEM-1 | Memory | each set | open; lay out all pages (sound disabled); then, separately, play 30 s with the same SoundFont in both apps (E8) | peak and steady-state resident memory, reported with and without sound data |
| B-PRINT (added in v0.2) | Printing (Jubelle Next only) | ORCH-40×300 | print all pages to a virtual PDF/XPS printer | wall time; page count and page geometry equal to the PDF export (ARCH-R-61) |
| B-BULK (added in v0.2) | Large transactions (Jubelle Next only) | ORCH-40×300 | import the MusicXML; transpose the whole score; apply BBH to 32 bars | longest UI-thread block (ARCH-R-58); completion time |
| B-MEM-2 | Leaks | ORCH-40×300 | open/close 50× | memory growth |
| B-RECOVER | Recovery (Jubelle Next only) | ORCH-40×300 + 5,000 journalled edits | kill; restart | time to a restored document |
| B-COND | Condensing (Jubelle Next only) | ORCH-40×300, BB-18×200 | condensing on vs off: B-LAYOUT and B-EDIT-1 | added time (budgets ≤ 10% and ≤ 2 ms) |

**Coverage of BR §8:**

| BR §8 topic | Benchmarks |
|---|---|
| opening | B-OPEN-1/2, B-IMPORT |
| saving | B-SAVE-1/2 |
| note entry | B-NOTE |
| editing | B-EDIT-1..3 |
| undo and redo | B-UNDO |
| engraving and layout | B-LAYOUT, B-PARTS |
| rendering | B-RENDER-1/2 |
| playback start-up | B-PLAY-1 |
| memory | B-MEM-1/2 |
| large orchestral scores | ORCH sets |
| large Big Band scores | BB sets |
| complex multi-page scores | PAGES-500, the owner set |

### 1.4 Reporting
- A benchmark report states, for every row: the path (E1a or E1b); both versions; the machine; the raw runs; the medians, p95 and intervals; and whether the outputs were equivalent (E3), with page counts.
- Rows that fail any equivalence rule are shown in a separate "not comparable" table.
- Results are presented to the owner in plain language, in this form (the numbers here are made up, to show the format only): "Opening your 18-staff big band chart: current Jubelle X s, Jubelle Next Y s (same machine, same file, 10 runs each)." A row that is in the "not comparable" table is never presented this way (R2b).

---

## 2. The score corpus

### 2.1 Rules
- **BT-R-02:** **No MuseScore-supplied files** of any kind: no demo scores, templates, test files, style files or sound fonts from its distribution or repositories. No files downloaded from MuseScore's score-sharing site either: their licences vary and their provenance is unclear.
- **BT-R-03:** Every corpus item has a **manifest entry**:
  - ID;
  - origin (owner / generated / public domain);
  - licence and the evidence for it;
  - the private flag;
  - size metrics (players, staves, bars, events, pages at the reference style);
  - the features exercised (tags such as `tuplets-nested`, `lyrics-3-verses`, `cross-staff`, `swing`, `drums`, `condensing-pairs`);
  - a SHA-256.
- **BT-R-04:** **Owner scores are private:**
  - they are kept on the owner's machine (or an owner-controlled private location) and are **never committed** to any repository, never uploaded to CI, and never sent to an online service;
  - only their manifest entries (IDs, metrics, tags and hashes, with **no titles**) may be recorded;
  - tests that need them run locally, and their results are reported without musical content.
- **BT-R-05:** **Public-domain material** is admitted only when:
  1. the musical work is in the public domain in the owner's jurisdiction (the composer and any arranger or editor died long enough ago) **and**
  2. the encoded file itself carries an explicit public-domain dedication or permissive licence (CC0 or equivalent) from its encoder, **or** we encode it ourselves from a public-domain source.

  Modern engraved editions may have their own rights in some jurisdictions, so a scan is used as a reading source for our own entry, never as a file to redistribute `[confirm]` LR review. Each item's evidence is stored in its manifest.
- **BT-R-06:** The corpus is **versioned**. A golden result is tied to the corpus version and the engine version. Adding items never silently changes existing goldens.

### 2.2 Tiers
| Tier | Content | Stored | Used for |
|---|---|---|---|
| C1 Owner | the owner's charts (big band, concert band, orchestra, small ensembles), exported from current Jubelle as MusicXML (and the native files for E1b) | owner's machine only | the realism of benchmarks; owner hands-on checks; import robustness |
| C2 Generated | deterministic synthetic scores (§2.3) | generator + seed in the repository; outputs regenerated on demand | benchmarks; stress tests; property tests; condensing stress |
| C3 Public domain | public-domain works with verified file licences, or our own encodings (chorales, string quartets, piano works, orchestral movements, early jazz and ragtime where the composition is public domain `[confirm]` per work) | the specification or test repository, with licence evidence | engraving goldens; MusicXML round trips; part extraction |
| C4 Feature unit scores | tiny hand-made scores, one feature each (a nested tuplet, a two-voice tie, a drum-kit bar, a swing bar, D.S. al Coda with switches) | the repository | unit and golden tests |
| C5 Format history | one native file per released format version | the repository | backward-compatibility tests |
| C6 Adversarial | malformed and fuzzer-found MusicXML, MIDI and native files | the repository | parser robustness |

### 2.3 The generator (C2)
An **independently written**, deterministic generator (seeded pseudo-random, fixed algorithm, versioned). It is musical enough to exercise real layout behaviour:
- realistic instrument ranges;
- metre-aware rhythms with a mix of durations;
- rests, ties, tuplets and chords;
- dynamics every few bars, hairpins, slurs and articulations;
- chord symbols in rhythm parts;
- rehearsal marks every 8–16 bars;
- key and time changes;
- repeats and jumps;
- lyrics for vocal staves.

| Document ID | Description |
|---|---|
| ORCH-40×300 | 40 staves (symphony orchestra plus harp, piano, percussion), 300 bars, ~150 k events |
| ORCH-39×285 | sized to match the FB §M observation (39 staves, 285 bars) for continuity |
| BB-18×200 | 5 saxes, 4 trumpets, 4 trombones (incl. bass), piano, guitar, bass, drums (18 staves) |
| BB-18×40 | the FB §M 40-bar size |
| BB-DENSE | sax soli in sixteenths, brass shouts with accents, falls and doits, drum fills, comping slashes (the FB §X test material) |
| PIANO-DENSE | piano, 200 bars of dense chords, cross-staff beams, pedal |
| PAGES-500 | a solo-plus-piano work long enough for 500 pages |
| VOCAL-LYRICS | SATB with 3 verses |
| COND-STRESS | woodwind and brass pairs and quartets with all condensing textures and boundary cases (CR) |
| SWING-SET | swing charts at 80/120/160/200/240 bpm, for playback onset tests |
| *(0.4)* RD-1 | SPEC-001's realistic orchestral score, ≈ 60 000 events (same 40-staff ensemble and 300 bars as ORCH-40×300, realistic texture); **not** ORCH-40×300 (SPEC-900-R-18) |
| *(0.4)* BB-18×300 | as BB-18×200, 300 bars (SPEC-900-R-16) |
| *(0.4)* BB-18×2000 | as BB-18×300, continued to 2 000 bars; length-locality partner of BB-18×200 (SPEC-900-R-68a) |
| *(0.4)* SQ-4×64 | string quartet, 64 bars (the "small score") |
| *(0.4)* PAGES-1000 | violin and piano, long enough for 1 000 pages; PAGES-500 is its first half |
| *(0.4)* STRESS-100×1000 | 100 staves × 1 000 bars, ≈ 350 000 events (alias RD-3 of SPEC-001) |
| *(0.4)* PLUG-18 | BB-18×200 with every instrument on the reference test plug-in |

*(0.4, A-XREF-1; SPEC-900 v0.2, review R8 §3.3 item 6.)* The ORCH-40×300 count (~150 k events) is unchanged: it is the document on which ARCH §8.7 and §9.2 state their budgets. Exact parameters, seeds and expected sizes of every generated document are SPEC-900's (§5.3 and Appendix A, generator JG1); BB-18×200 is also SPEC-001's RD-2 (alias). The name ORCH-40×300-H used in a SPEC-900 draft is withdrawn. The feature-coverage documents (BB-DENSE … SWING-SET) and RD-4 are defined in SPEC-901-R-159.

### 2.4 Real-world compatibility
A **compatibility campaign** at M04 and again before M22:
- import all of C1 and C3;
- record every import-report entry;
- triage them into "must fix" or "accepted (documented)".

The owner reviews the summary (BR §3: compatibility testing with real-world scores).

---

## 3. Regression testing

### 3.1 Unit tests
- Every module has unit tests for its public contract. Each SPEC requirement (`SPEC-NNN-R-xx`) maps to at least one test ID, recorded in a traceability file.
- **BT-R-07:** **Tests are never weakened to make a change pass** (FB §U). Changing an expected value needs a written reason in the change, and for goldens a reviewer's approval (§3.3).

### 3.2 Property-based tests
| Property | Generator |
|---|---|
| Model invariants hold after any sequence of primitive operations and editing commands | random operation and command sequences on C2 and C4 |
| **Undo exactness:** after any sequence, undoing N steps restores the snapshot *equal by value* to the earlier one; redo restores the later one | as above |
| **Serialisation round trip:** load(save(s)) = s; save is byte-deterministic | random snapshots |
| **Journal replay:** replay(base, journal) = the final snapshot | random sequences |
| **Incremental = from scratch:** layout after an incremental update equals a full layout of the same snapshot (display-list equality) | random edits on C2 |
| Layout idempotence: laying out twice changes nothing (FB §W) | C2, C3 |
| **Condensing:** no note lost; on → off → on is identical; the music data is unchanged by toggling (CR obligations 1–2, 5) | COND-STRESS + random edits |
| MusicXML round trip (normalised) | C3, C4, random snapshots within the MusicXML-expressible subset |
| Linked passages: follower edits respect the enabled categories and keep "your own" differences | random linked setups |
| BBH: the melody, the rhythm section and protected staves are byte-identical after apply; output is deterministic | random melodies with chord symbols |
| Playback determinism: the same input gives the same event hash; swing changes only onset times and durations, never pitches or the written notation | SWING-SET + random |

Shrinking (minimising a failing case) is required, so that a failure is reported as a small reproducible score.

### 3.3 Golden layout images and display lists
- **Primary golden:** a **canonical text dump of the display list** per page: glyph IDs, positions quantised to the layout quantum, path summaries and model IDs. Differences are exact and explainable ("the stem of note X moved 0.25 sp"). This is robust across rasterisers.
- **Secondary golden:** **PNG renders** per page at a fixed resolution (e.g. 150 dpi), compared with a perceptual tolerance, for catching rasteriser or font regressions. Both OSes produce PNGs; display-list goldens must be **identical across OSes** (ARCH-R-26).
- **Review workflow:** a changed golden produces a visual diff report (before, after, overlay). Accepting it is an explicit, reviewed act, recorded with a reason. Engraving changes that affect the owner's scores are shown to the owner at the next hands-on check.
- **Glyph-metric tests** for every bundled font, so that "squished symbols" can't recur (BUG; ROADMAP M05).
- **Template checks:** every bundled template, filled with the generator's material, lays out with no collisions or overflow and within its specified bars per system (BL-003).
- **The collision checker** (shared with Proofread) runs on all goldens, and unintended overlaps fail.

### 3.4 Audio and playback goldens
- **Event goldens:** the performance event streams (onsets, durations, velocities, controller curves) for C4 and SWING-SET, as canonical text. Swing feel ratios are measured against the specification's tolerances.
- **Audio goldens:** offline renders with the built-in sampler have a **hash-identical** output requirement (repeat exports identical, FB §J). Plus analytic checks:
  - peak ≤ −1 dBFS;
  - no clipping;
  - the limiter leaves quiet passages untouched;
  - 16-bit exports are dithered;
  - the file has the requested format, rate, depth and channels.
- **Video:** WAV-against-MP4 comparison of timing, pitch, sample rate, channels, peak, clipping, loudness and joins (FB §R).

### 3.5 Fuzzing and robustness
Coverage-guided fuzzing of:
- the MusicXML, MIDI and native-format readers;
- the journal reader;
- the preferences and profile readers;
- the licence-file and update-manifest parsers.

Each runs for 24 h before a release, and continuously at low priority where CI budget allows `[confirm]`. Every crash becomes a C6 corpus item.

### 3.6 Fault injection (never lose work)
- Kill the process at random points (≥ 10,000 trials per release) during: a save; a journal append; a checkpoint; a project rename or move; an export.
- Truncate or corrupt journal and file bytes.
- Simulate a full disk and a read-only folder.
- Simulate cloud-sync locks (a file held open by another process).
- Crash the plug-in host.

**Pass criteria:**
- the saved file is always the old or the new complete version;
- recovery restores every transaction flushed before the kill;
- no data loss beyond the documented ≤ 1 s window;
- plain-language messages for every failure.

### 3.7 Performance gates
- **Per change (CI, relative):** a reduced benchmark subset (B-LAYOUT, B-EDIT-1, B-SAVE-1 internal timings, B-MEM-1 on small documents) measured as **instruction counts or CPU time**, not wall clock, to reduce runner noise. A **> 5% regression** against the main-branch baseline fails the build, unless the change carries an approved budget note. *(0.4)* The 5% applies to per-change **instruction counts** (and allocation counts, bytes allocated and peak accounted memory), as SPEC-900-R-77 states; where counts cannot be taken, SPEC-900-R-76a applies.
- **Nightly (reference or self-hosted machine, wall clock):** the full Jubelle-Next-only catalogue against the ARCH §9.2 budgets. Any budget miss opens a blocking issue. *(0.4, A-XREF-1; SPEC-900 X-04, review R8 §3.3 item 6.)* In addition, a **relative rule**: a nightly wall-clock median more than **10%** worse than the rolling baseline (median of the last 7 valid nights), confirmed by an immediate interleaved re-run, is a regression and opens an issue (SPEC-900-R-81); a cumulative 10% against the last accepted milestone also fails (SPEC-900-R-82). Wall-clock results use 10%, not 5%, because night-to-night noise alone is about ±3% (SPEC-900-R-80a).
- **Per milestone:** the comparison benchmarks of §1 on RM-W (and RM-M where available), reported to the owner.
- **Real-time safety:** the RT-allocation trap build plays the soak set for 1 hour with 0 violations.
- Memory: leak checks (sanitizer builds) on all tests; B-MEM-2 nightly.
- CI budget: heavy jobs run on the developer's or a self-hosted machine, not on paid runner minutes, until the owner approves otherwise (FB §V) `[confirm]`.

### 3.8 Application tests
- **Command registry completeness:** every command has a menu or palette path in every workflow profile, a test, and a plain-language name. This is the "no command disappears" test (FB §P, §T).
- **UI smoke tests:** scripted through the command layer: open, edit, save, export, recover, switch profiles. Dialog layout at 100/150/200% scaling (FB §J).
- **Accessibility smoke tests:** the canvas tree is navigable; announcements are correct for sample positions.
- **Report a Bug end-to-end**, online and offline, on both OSes.
- **Licence-state matrix and updater tamper tests** (ROADMAP M20).
- **Installer tests:** a clean install, an upgrade, a rollback, an uninstall that keeps user data, and coexistence with current Jubelle.

---

## 4. Test gates per milestone
**A milestone is "built and tested" only when:**
1. all unit, property, golden, fuzz-smoke and fault-injection tests in its scope pass on Windows and macOS;
2. its performance budgets are met (or a recorded owner decision changes them);
3. provenance records are complete (SPEC references, dependency licences verified, including transitive components; ARCH-R-59), and the similarity scan (ARCH-R-60) reports ~~no unreviewed match~~ **"no match"** (SPEC-906-R-97; *0.5, R16; SPEC-906 review R11 m3:* a milestone cannot pass with matches under review or with the scan not run, SPEC-901-R-138);
4. its owner hands-on checklist is delivered.

**It becomes "done" only after the owner confirms the checklist** (FB §U). The status is reported in separate steps: code written → local tests → builds → owner's hands-on test.

## 5. The owner's hands-on checklist (format)
Delivered with every test build, in plain language, with no developer commands (FB §U).

| # | Where to find it | What to do | What you should see | What would mean something is wrong | Pass / Fail | Notes |
|---|---|---|---|---|---|---|
| 1 | File menu | choose File › Open… and pick your chart "Big Band 1" | the first page appears in under a second; symbols look normal size | a blank page for several seconds; squashed or oversized symbols | | |
| 2 | the Play button (after test 1) | press Play | sound starts almost instantly; swing feels like your chosen preset | silence, a long delay, or straight eighths | | |
| … | | | | | | |

(Format extended by R2b to the owner's own checklist format, FB §AL: where to find the feature, what to do, what you should see, what would mean something is wrong, a pass/fail box and space for notes. The first example's time now agrees with the §9.2 budget of 0.8 s for the first page.)

**Rules:**
- Each checklist covers the milestone's features, plus a **regression section** for earlier owner-approved features.
- Each item refers to an inventory ID so that failures map to requirements.
- Critical work comes first (create, save, reopen, compatibility), and an item that depends on an earlier one says so ("after test 1"), so a failure early on explains later ones (FB §AL; added by R2b).
- The owner's kind of test is always included where it applies: open, edit, save, close and reopen with the edit kept; save over an existing file; export and re-import; a separate data folder; other notation programs left untouched (FB §AI; added by R2b).
- Results are stored (pass, fail, comments, date and build) in the specification repository's review records.
- A "Fail" reopens the item; it is never closed by an agent.

## 6. Open questions
1. RM-W hardware details; whether an RM-M Mac is available to the owner. `[owner]`
2. A self-hosted test machine vs paid CI minutes for nightly suites. `[owner]` (cost)
3. The public-domain encoded sources to use for C3, each verified per BT-R-05. `[confirm]` by the C3 curation task.
4. Whether owner scores may be used in automated local regression runs on the owner's machine, or only in hands-on checks. `[owner]`
5. The exact swing tolerances come from SPEC-061, after the owner-requested research. `[confirm]`

## 7. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 1 Dec 2026 | session A2 (ENV-A) | first draft |
| 0.2 | 1 Dec 2026 | review session R2 (fresh agent) | from `reviews/ARCHITECTURE-review-R2.md`: E8 "same sound sources" and the affected benchmarks (M-9); E1b and E3 strengthened (m-10); B-PRINT and B-BULK added; milestone gate 3 includes transitive licences and the similarity scan (M-6, M-10) |
| 0.3 | 4 Dec 2026 | review session R2b (fresh agent, completing R2) | R2's v0.2 edits verified; status set to "Reviewed (agent)" (no Blocker). §5 checklist format brought to the owner's format (FB §AL, §AI) and its example time aligned with the 0.8 s budget (m-33); §1.4 example numbers marked as illustrative (m-34). |
| 0.4 | 5 Dec 2026 | Consistency revision, session A-XREF-1 (fresh agent) | Changes requested by SPEC-900 review R8 §3.3 item 6 and SPEC-901 review R7 m17, nothing else: §2.3 keeps ORCH-40×300 at ~150 k events and adds SPEC-900's documents (RD-1, BB-18×300, BB-18×2000, SQ-4×64, PAGES-1000, STRESS-100×1000, PLUG-18) with a note on aliases and the withdrawn ORCH-40×300-H; §1.3 B-NOTE metric is processing latency (SPEC-900-R-33); §3.7: the 5% per-change rule is on instruction counts (SPEC-900-R-77), and a nightly 10% wall-clock rule with confirmation and a 10% cumulative rule are added (SPEC-900-R-81, R-82). No budget or threshold loosened. Status stays **Reviewed (agent)**: all changes are confined to the cross-reference items assigned to A-XREF-1. |
| 0.5 | 9 Dec 2026 | Combined re-review R16 (fresh agent; OD-904; `reviews/CONSISTENCY-review-R16.md`) | Follow-up only: §4 item 3 requires the scan to report "no match" (SPEC-906-R-97), not "no unreviewed match" (SPEC-906 review R11 m3). Status stays **Reviewed (agent)**. |
| 0.6 | 10 Dec 2026 | Review R24, combined engraving consistency pass (fresh agent; `reviews/CONSISTENCY-review-R24.md`) | Follow-up only: B-LAYOUT clears Jubelle Next's layout caches before the style change (SPEC-032 C-032-08, as SPEC-900 v0.6). |
