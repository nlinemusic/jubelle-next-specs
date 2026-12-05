# Jubelle Next: decisions

## Part 1: Decisions awaiting the owner (DN)
Work continues around each of these. Each one lists the provisional default used meanwhile (reversible) and what it blocks.

| ID | Decision | Options | Provisional default (until you decide) | Blocks |
|---|---|---|---|---|
| DN-01 | **Application UI framework** | Qt 6 (LGPL-3, dynamic linking; or a paid commercial licence) · wxWidgets (wxWindows Library Licence) · Slint (licence terms to verify) · native UI per platform · others found by the architecture study | The engine is UI-independent (plain C++), so no UI code is written until you decide. The architecture study compares the options. | the application layer milestones |
| DN-02 | **Repositories** | create `nlinemusic/jubelle-next` and `nlinemusic/jubelle-next-specs`, both private and empty | built locally now; pushed when they exist | backups off the session machine |
| DN-03 | **Spec approval mode while you're away** | as authorised on 1 Dec: implementation may start from specifications in "Reviewed (agent)" status, provisional until you approve | in use | — |
| DN-04 | **MuseScore file import/export** (`.mscz`) in Jubelle Next | (a) no MuseScore format at all (MusicXML only) · (b) import only, from a black-box format study · (c) import and export | (a) for now; not in early milestones | the FIL milestone for `.mscz` |
| DN-05 | **ASIO on Windows** | sign Steinberg's free proprietary ASIO agreement · rely on WASAPI exclusive mode only | WASAPI only, until you decide | low-latency audio milestone |
| DN-06 | **LGPL components** (FluidSynth, FFmpeg; Qt if chosen) | allow, with dynamic linking and a compliance checklist · avoid (permissive or own alternatives, platform encoders) | avoid | SoundFont playback; video export |
| DN-07 | **Default music font** | Bravura (Steinberg, OFL) · Leland (MuseScore Ltd, OFL) · other OFL fonts | Bravura in development | the look of the engraving |
| DN-08 | **Payment, storefront and licence server** | e.g. Paddle, Lemon Squeezy, FastSpring (merchant of record, handles tax) · your own server | none chosen; the licensing architecture is designed to be provider-neutral | commercial infrastructure milestone |
| DN-09 | **Code-signing certificates and Apple Developer membership** (cost money) | buy when release-ready | not bought | signed public releases |
| DN-10 | **Names of the workflow profiles** ("MuseScore-style", "Finale-style", "Noteflight-style") | keep the names · use neutral names | keep the names in the specifications; revisit before release (LR-08) | release only |
| DN-11 | **Big Band Harmony source material** ("Jazz arranging.txt", Pandemonium Big Band lessons) | supply the file · rely on your written rules and general arranging knowledge | rely on your written rules plus public arranging knowledge; marked [confirm] | the Harmony specification's detail |
| DN-12 | **19 Nov Stable release remediation** (legacy, separate) | see "Jubelle Stable - Nov 19 Release Remediation Plan" | nothing done to the public release | — |
| DN-14 | **Start the corrected Stable build** (legacy remediation) | — | **Done 4 Dec** (owner-approved; testing mode, `publish=off`). Results: macOS **success** (run 47406857485); Windows MSI **success**, Windows portable **failed** (run 47406852648). Open: whether to investigate the portable failure (needs legacy build logs and a legacy fix) | the corrected Stable release (publishing still needs the owner: DN-12) |
| DN-15 | **Architecture choices recommended by A2** (still Draft; review R2 running) | UI toolkit Qt 6 Widgets under LGPL-3, dynamic linking (fallback: the paid Qt Small Business licence); own SoundFont sampler (no FluidSynth); platform video encoders (no FFmpeg); out-of-process VST3; Skia rendering; ZIP native format; a JavaScript sandbox for scripting | none adopted; the engine work doesn't depend on them | the application milestones |
| DN-16 | **Product questions raised by the architecture** | default sound set; where customers' crash and bug reports go; licence policy (grace period, lifetime update scope, activation count, what happens on lapse, trial); undo history kept after reopening; file extension; backup retention; accessibility level; interface languages; telemetry at all; reference machines; YouTube publishing; self-hosted test machine vs paid CI | not decided | various; see ARCHITECTURE §14 |
| DN-17 | **Contradictions found in the inputs** (ROADMAP §8) | e.g. audio-export defaults (17 Nov vs 18 Nov); magnetic layout on for new scores vs off at first; MP3 encoding on macOS; the Leland vs Bravura default | listed for the owner; items 13–15 added by review R2 (order of work, line-breaking stability, projects in several categories) | — |
| DN-18 | **SPEC-001 owner questions Q-01…Q-10, Q-14** (undo across reopen, polymeter, voices per staff, saving Harmony versions, linked-passage back-propagation, multi-instrument players, swing precedence, intentional marks, drum stem groups, deleted-bar markers, enharmonic keys) | see SPEC-001 §12 | the specification's proposals stand provisionally | — |
| DN-19 | **SPEC-001 v0.2 owner questions from review R1:** Q-22 (after deleting or moving bars, does the music after the cut keep its own time signature, key and so on? proposed: yes) and Q-23 (is the automatic swing marking on by default?) | see SPEC-001 §12 and `reviews/SPEC-001-review-R1.md` | the proposals stand provisionally | — |
| DN-13 | **Minimum OS versions** | e.g. Windows 10 22H2+ and macOS 13+ | Windows 10/11 64-bit and macOS 13+ (Apple Silicon and Intel) | platform milestone |
| DN-20 | **Line breaking** (ARCH Q18): best overall spacing (systems before an edit may move) or stability (only systems after an edit move)? | as listed | decide after comparing PDFs of both on your own charts | engraving milestone M06 |
| DN-21 | **Windows installer tool** (ARCH Q19, D-24): WiX v6+ (maintenance fee once revenue exceeds $10,000 a year) · an older WiX version (licence review) · another MSI builder | **may cost money** | none chosen; no cost until M12's installer work | M12 |
| DN-22 | **A project in several categories** (ARCH Q20) alongside one physical folder per project | as listed | home category = folder; extra categories and tags as metadata | SPEC-010 project library |
| DN-23 | **Scope and timing** (ARCH Q21) of audio tracks, OMR and MNX (OD-27), and which "professional baseline" items you accept (OD-01) | as listed | audio tracks, OMR and MNX in M23; baseline items scheduled provisionally where they belong | ROADMAP M23 |
| DN-24 | **ICU** (Unicode License v3) if Qt, Skia or localisation want it (ARCH Q22) | allow · avoid | avoid unless a need is shown | localisation |
| DN-25 | **How two articulations on one note should sound** (FB §AH; raised again by review R2b) | to be decided afresh in SPEC-062; the old program's rule is not adopted | none | SPEC-062 |
| DN-26 | **Undo history after saving** (review R4, m15): the inventory (NOT-057) says history is "optionally kept after saving". SPEC-020 keeps it across a save always, and treats keeping it across close and reopen as the option (SPEC-020 Q-01) | as listed | SPEC-020's reading (follows ARCH-R-15) | — |
| DN-27 | **Order at start-up** (review R4, m14): when the recovery window and the crash-report offer are both due, which comes first? | recovery first · crash report first | recovery first | — |
| DN-28 | **A physical test machine for the power-cut test** (SPEC-010 T-47, C-27; review R3): if virtual machines can't simulate a real power cut reliably, buying a machine is needed | **may cost money** | none: try virtual machines first | M03 file-format work |

## Part 2: Decisions made (by the coordinator, reversible, within the owner's authorisation)

| ID | Date | Decision | Why | Reversible? |
|---|---|---|---|---|
| D-001 | 1 Dec | Two environments: `jubelle-next-specs` (specification) and `jubelle-next` (implementation), separate git repositories with no legacy history | owner's brief §2 | yes |
| D-002 | 1 Dec | Specifications are written by fresh AI agents; the coordinator (contaminated) writes only process documents | owner's answer, 1 Dec ("Fresh agents") | yes |
| D-003 | 1 Dec | Owner-project documents are screened by a fresh agent under an allowlist (`inputs/SCREENING.md`) before use | to keep MuseScore internals out | yes |
| D-004 | 1 Dec | The core engine is written in C++20, with no dependency on a UI framework | portability; performance; keeps DN-01 open | yes (before implementation) |
| D-005 | 1 Dec | Conservative dependency policy (`DEPENDENCIES.md`): permissive licences only without approval; no GPL; LGPL only with approval | brief §9, §12 | yes |
| D-006 | 1 Dec | The native project format is a Jubelle-own format (designed in the file-handling specification), not MuseScore's | clean room; LR-05 | yes |
| D-008 | 1 Dec | Three fresh agents ran in parallel (inventory, architecture, SPEC-001) to save time. Consistency is restored by the reviews (R1, R2) | speed while the owner is away | yes |
| D-009 | 1 Dec | Spec numbers follow ROADMAP.md's catalogue. Editing operations = SPEC-021. Undo, transactions, the journal and recovery = **one** spec, SPEC-020, which also replaces the roadmap's SPEC-022. SPEC-010 also covers the roadmap's SPEC-011 (project folders and library). The prompt files were written with other numbers; the agents were told the correction at launch time (logged here) | consistency with the roadmap | n/a (numbering) |
| D-007 | 1 Dec | Legacy work preserved as `legacy/*` branches in the old repository; `engine/next` frozen (freeze marker branch) | brief §11 items 1–3 | n/a (additive) |
