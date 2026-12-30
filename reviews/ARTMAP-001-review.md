# ARTMAP-001: review of the owner's articulation-playback proposal and third-party instrument request

| Field | Value |
|---|---|
| Session | A-ARTMAP-001 (`sessions/2026-12-30-A-ARTMAP-001.prompt.md`), fresh specification agent, ENV-A |
| Date | 30 Dec 2026 |
| Requirement sources | OD-933: `inputs/user/2026-12-30 Owner request - Articulation keyswitch mapping.md` (owner's message "OM-A" and proposal "PR-A", items PR-A 1–9 and its acceptance table). OD-934: `inputs/user/2026-12-30 Owner request - Third-party instrument integration.md` ("OR-T", sixteen areas T-1 to T-16 in the owner's order). Earlier: `inputs/user/2026-12-23 Owner request - VST3 performance and automatic plug-in configuration.md` ("OR-V") |
| Checked against | `FEATURE_INVENTORY.md` (PLY rows), `ROADMAP.md` (M09, M10, M11, M14, §3, §7a), `architecture/ARCHITECTURE.md` (§4.1, §5.8, §5.9, §8.1, §11, §12.7, §13.2), SPEC-001 v0.5 (Approved), SPEC-002 v0.4, SPEC-010 v0.6, SPEC-013 v0.5, SPEC-021 v0.8, SPEC-900 v0.6, SPEC-901 v0.5 (all Reviewed (agent)), `inputs/user/2026-11-14 Requirements (authoritative).md` (Advanced articulation playback), `DECISIONS.md` |
| Outputs | `specs/SPEC-064-articulation-playback-mapping.md` (titled "Third-party instrument integration and articulation mapping"); `architecture/ARTMAP-EARLY-DECISIONS.md`; changes marked `(OD-933)` in `FEATURE_INVENTORY.md` and `ROADMAP.md` |
| Sources not used | No web, vendor manual, SDK text or third-party program was read or recalled. Every fact about a commercial library (patch names, versions, note numbers, trigger modes, which host it runs in) is treated as **unknown** until verified (OD-933). |

## 0. Summary for the owner (plain language)

- **Your idea fits the plan well.** The foundations you need are already there: the score keeps playback settings separate from the printed music, markings have stable meanings rather than text, playback is worked out as a separate stream of events, and plug-in sounds run in a separate process so a crash can't hurt your score. Nothing you asked for contradicts an approved decision.
- **What is new:** the reusable **instrument profile** (one per library patch and version) that says which keys, controllers and timings make a patch play each technique; the tracking of which technique each patch is currently set to, with automatic resets; the editor for profiles with audition and MIDI Learn; the "why does this note sound like that?" explanation; a separate MIDI export that includes key switches; and the whole set of third-party integration topics from your second message (multiple outputs, drum maps, latency, crash recovery, diagnostics, sharing profiles).
- **How it is organised:** one new specification, **SPEC-064**, holds all of it, so there is one profile format and one set of rules. Each requirement says which milestone builds it: the musical part (reading the score into "intent") and the mapping engine are built and tested in **M09 without any plug-in**, against a mock instrument; the plug-in part comes in **M11**; saving comes with the file format (M03 work); MIDI export with M04/M09.
- **Nothing is hard-coded for any library.** Straight Ahead Jazz Horns, Session Horns Pro, Kontakt 8, Steven Slate Drums, Shreddage 3 Stratus and SINE Player are your **priority test targets**. A compatibility table lists each of them with every cell "unverified". Nothing is called compatible until you have heard it work.
- **Current work is not delayed.** M01 and M02 continue unchanged. Five small, additive changes to the approved score model are recommended **before the file format is finished (M03)**; they need your approval because SPEC-001 is owner-approved (see the decisions list below and `architecture/ARTMAP-EARLY-DECISIONS.md`).
- **One numbering clash fixed:** the roadmap had already given the number SPEC-064 to "Tempo recording" (M14). The prompt assigns SPEC-064 to this work, so tempo recording becomes **SPEC-066** (no work existed under that number). The coordinator should confirm.
- **Licensing questions are listed, not answered** (§5): whether Jubelle may ship ready-made profiles that name commercial products, trademark use of library and host names, and the terms of the hosts. They are marked `[owner]` for a later licensing review.

## 1. What is already covered

| Proposal item / owner area | Already in the documents | Where |
|---|---|---|
| PR-A 2, "keep switches out of the score"; playback never changes notation | yes, as a general rule | REQ "Advanced articulation playback" last bullet; PLY-050; SPEC-001-R-138; ARCH §5.8 ("Playback settings never change notation") |
| PR-A 1, staff, voice, instrument changes | the model has instrument changes per player (SPEC-001-R-016), voices, ties as note properties (R-057), slurs and generic lines as spanners (R-085), playing-technique attachments with **stable technique IDs and cancel groups** (R-215) | SPEC-001 |
| PR-A 3, numeric notes 0–127 independent of octave labels | yes for drum kits (SPEC-001-R-025: 0-based MIDI note, library-specific mapping held in the playback setup) | SPEC-001 |
| PR-A 4, per-note playback overrides without changing the printed mark | partly: every attachment may carry a **playback override block** (SPEC-001-R-064, R-135) and the four-level precedence exists (R-134, R-137 "value and its source") | SPEC-001 §5.15.2 |
| PR-A 5, dynamics, CC and volume paths | dynamics in dB per family (PLY-012, SPEC-001-R-139); per-note pitch expression for plug-ins (ARCH §5.8 P5); mixer volume and pan (SPEC-001-R-152) | ARCH, SPEC-001 |
| PR-A 6, deterministic events; never shift the beat | `perform` is a pure function of snapshot, settings and seed (ARCH-R-29); events are D1 (SPEC-002-R-115); the G5 dump already has a `K` (key switch) event kind (SPEC-901-R-59) | ARCH, SPEC-002, SPEC-901 |
| PR-A 6, stop releases everything | PB-076 "Stop → every note released ≤ 2 buffer periods"; SPEC-002-R-56 "a swap never produces a stuck note" | SPEC-900, SPEC-002 |
| PR-A 8, routing and versioned data saved with the project | per-instrument **playback setup** with an opaque plug-in state blob, plug-in identifier and version and "a key-switch map reference" (SPEC-001-R-152); blobs stored once by digest (SPEC-010-R-11); plug-in state pulled at save with a deadline (SPEC-010-R-52) | SPEC-001, SPEC-010 |
| PR-A 2, ordinary MIDI export without key switches | **yes, already forbidden**: SPEC-013-R-119 ("Key switches, expression-map messages and plug-in-specific controllers… MUST NOT be written") | SPEC-013 |
| T-5 per-instrument plug-in bend range; T-14 sandboxing | PLY-092, SPEC-001-R-152 (bend range); PLY-146, ARCH §12.7, SPEC-002-R-60 (out-of-process host, RT never waits) | inventory, ARCH, SPEC-002 |
| T-12 real-time and offline rendering | one graph for both (ARCH §5.9; SPEC-002-R-61); plug-in determinism D3 (SPEC-002-R-115) | ARCH, SPEC-002 |
| T-13 CPU and memory | PB-071, PB-080 to PB-085 (plug-in benchmarks with JT-LOAD); OR-V asks "as fast as possible, even very demanding plugins" | SPEC-900 |
| T-11 preset restoration | PLY-054, SPEC-010 T-05 and T-34 | inventory, SPEC-010 |
| T-15 diagnostics | PLY-095 (plain load-failure messages), PLY-062 (sound-source status), SPEC-901 misbehaving test plug-ins | inventory, SPEC-901 |
| T-9 drum mapping, stems | drum-kit definitions with stem categories (SPEC-001-R-025, R-153); drum-component stems (PLY-061, PLY-074 to PLY-077) | SPEC-001, inventory |
| Key switches as a feature | PLY-098 (key switches in VST3 libraries), PLY-022 (expression maps, marked "professional baseline"), PLY-122 (sample-based falls via key switches, "to investigate"); ROADMAP M11 scope "key switches and expression maps"; ARCH §5.8 P5 "device mapping" | inventory, ROADMAP, ARCH |

## 2. Conflicts and tensions found

| # | Finding | Severity | Resolution in this session |
|---|---|---|---|
| C-1 | **SPEC-064 was already assigned** to "Tempo recording" (ROADMAP M14 SPECs list and §3 order 56). | Major (numbering) | SPEC-064 is used as the prompt directs; tempo recording renumbered **SPEC-066** in ROADMAP, marked `(OD-933)` and `[coordinator]` to confirm. No file or citation used the old number for tempo recording. |
| C-2 | **Milestone split of "key switches and expression maps"**: ROADMAP M11 lists them under plug-in hosting, while M09's SPEC-063 is titled "dynamics, expression maps and per-note expression". The proposal (Validation section) wants "synthetic event traces and a mock instrument first". | Major | SPEC-064 puts intent resolution and the generic mapping engine in **M09** (plug-in independent, tested on the mock instrument) and only delivery to real plug-ins in **M11**. ROADMAP updated. |
| C-3 | **Sampled versus synthesised jazz articulations.** ARCH §5.8 P3 and PLY-038 make falls, doits and scoops **synthetic pitch-and-gain curves**; PR-A 4–5 select a **sampled** fall and forbid a second synthetic effect ("avoid applying a second synthetic accent or shortening an already short sample"). Played together, a sampled fall would also get a pitch bend. | Major | SPEC-064-R-31 to R-33: each technique on each note has exactly one **realisation** (sampled by the profile, synthesised by SPEC-062, or plain with an explanation); synthetic curves and synthetic accents/shortening are suppressed when the profile says the sample already contains them. |
| C-4 | **Determinism versus external profiles.** ARCH-R-29 makes `perform` a function of the snapshot and settings. If a project referred to a profile file in the user's library, playback would depend on files outside the project. | Major | Profiles used by a project are **embedded in it** (content-addressed copy); the library copy is a template only (SPEC-064-R-60, ED-05). |
| C-5 | **One sound source per instrument.** SPEC-001-R-152 stores a sound source and *an* opaque plug-in state per instrument. Multi-timbral instruments (several score instruments sharing one plug-in instance on different channels, PR-A 7, T-8) and several outputs per instance (T-8, drum multi-out) need **plug-in instances and mixer channels as score-level objects** that instruments refer to. VST3 plug-ins also commonly keep two states (component and controller) in the public VST3 model. | Major (data model) | Not changed here (SPEC-001 is owner-approved). Recommended additive SPEC-001 change before M03: ED-04, ED-08, ED-09. |
| C-6 | **No technique substitution in override blocks.** SPEC-001-R-135's parameter list (length, loudness, curves) has no "play this mark as technique X" or "don't apply this technique" parameter, which PR-A 4 ("allow per-note playback overrides without changing the printed mark") and the acceptance case "marcato → growl for one patch only" need. | Minor (data model, additive) | Recommended additive parameters (ED-02). Until then, the per-patch case is fully covered by the profile (SPEC-064-R-27), which needs no model change. |
| C-7 | **No playback transposition, no automation in the model.** T-5 (per-instrument playback transposition) and T-10 (automation) have no data home. | Minor (additive) | ED-12, ED-13. |
| C-8 | **G5 ordering at equal times.** SPEC-901-R-59 sorts events by (onset, instrument, channel, pitch, kind, element ID) without defining the order of kinds; SPEC-013-R-127 orders note-ons after controllers by key. A key switch with zero lead time and a musical note at the same instant must be ordered "switch before note" on the same channel, and a release before a new switch. | Minor | SPEC-064-R-17 defines **phases**; SPEC-901 and SPEC-013 to adopt them at their next revision `[confirm]` (ED-03). |
| C-9 | **PLY-022 marked "professional baseline"** (not an owner requirement until OD-01) although the owner now requires it. PLY-122 "to investigate" is now required. | Minor (inventory) | Rows updated, citing OD-933. |
| C-10 | **OR-V (23 Dec) not yet in the inventory** ("to be added by the next inventory pass"). | Minor | Added as PLY-169, PLY-170. |
| C-11 | **ARCH §8.1 process model** ("one host per plug-in, or one per vendor, configurable `[confirm]`") and the **in-process option** (§12.7 `[confirm]`) bear on crash isolation, multi-timbral sharing and CPU. | Note | Left to SPEC-075 with constraints in SPEC-064-R-100 to R-102; ED-06, ED-17. |
| C-12 | **Two articulations on one note** is an open owner question (DN-25, for SPEC-062). PR-A 4 adds a resolution order (combination → attack → span → default). | Note | SPEC-064 provides the **mechanism** and the proposal's order; the musical default for built-in sounds stays DN-25's. |

No conflict was found with the clean-room rules: the proposal and request ask for behaviour only, and the VST3 standard (MIT, 3.8+) and MIDI 1.0 are permitted public inputs (CLEANROOM §1 item 3).

## 3. What is new (not covered anywhere before)

1. Intent resolution at each sounding attack, with attack-specific versus span techniques, tie continuations that never retrigger, and end-of-note triggers (PR-A 1).
2. The **playback plan** as the only home of control events, with phases and lead times (PR-A 2, 6).
3. The **instrument profile** format: per patch and version, rules with route, note, switch velocity, trigger mode, lead, hold/release, return action, optional CC/velocity/channel actions, verification status per rule (PR-A 3, 8; OM-A 3, 5, 6; T-1, T-16).
4. Explicit combination resolution and visible conflicts (PR-A 4).
5. Independent expression paths, CC routing and **response curves**, velocity-layer trade-offs (PR-A 5; OM-A 4; T-3, T-4).
6. Switch state tracking, reset, chase on seek/loop/repeat, pre-roll, reload (PR-A 6).
7. Shared-route conflicts and multi-timbral slots (PR-A 7; T-8).
8. Profile matching that suggests and asks, missing patches, mapping editor, audition, MIDI Learn from observable input, timing controls, presets, per-project overrides (PR-A 8).
9. "Explain playback" for a note, audition with state restore, suppression of unverified switches on unavailable routes (PR-A 9).
10. Performance MIDI export **with** library control data, separate from SPEC-013's existing modes (PR-A 2).
11. From OD-934: per-instrument playback transposition (T-5), attack and plug-in latency compensation (T-6), intelligent lengths and transitions (T-7), multiple outputs (T-8), library drum maps (T-9), automation (T-10), state restoration with profile pins (T-11), crash recovery with state chase (T-14), compatibility diagnostics (T-15), shareable profiles (T-16), and the compatibility matrix and "no hard-coding" rules.
12. From OR-V: automatic configuration ("a drum plugin will automatically be configured") becomes **profile matching plus automatic application of a verified profile** (SPEC-064 §5.14); "as fast as possible" becomes SPEC-064 §5.19 constraints on SPEC-070/075 plus SPEC-900 rows.

## 4. Acceptance tests: gaps in the proposal's table
The proposal's eight cases are kept verbatim as SPEC-064 T-01 to T-08. The review found these problems in the proposal that its table does not test, now added as T-09 onward: end-of-note triggers; velocity-layer technique selection; two mutually exclusive switches never sent; printed score identical after a per-note override; lead time never moving the beat or the previous sounding note; momentary hold and release; chase at an arbitrary position equal to playing from the start; repeats and D.S. passes with different techniques; instrument changes; patch reload and host crash; unavailable-route suppression; transposition invariance under octave lines and playback transposition; latency and attack compensation; legato and repeated notes; multi-timbral isolation; multi-output drums and stems; library drum maps; CC curves; D1 determinism and live = offline plans; library change leaving the score canonically equal; hostile profile files; "no hard-coding" proven by an invented library; explanation and audition; MIDI Learn only from observable input; budgets; performance MIDI export; and the compatibility matrix.

## 5. Commercial-rights and licensing notes (for a later licensing review; none decided here)

| # | Question | Mark |
|---|---|---|
| L-1 | **Jubelle's own rights.** The profile format, the mapping engine and the profile editor are Jubelle's own design (this specification), so they stay proprietary and commercially distributable. Profiles are **data** with no executable content (SPEC-064-R-26), so no scripting-licence or sandbox question arises from them. | — |
| L-2 | **VST3 SDK.** Recorded as MIT from 3.8 (DEPENDENCIES D-12, ARCH §12.7). Use of the VST name and logo follows the trademark owner's rules (LR-09). Nothing in SPEC-064 needs a non-public SDK. | `[owner]` confirm with LR-09 |
| L-3 | **Hosting commercial plug-ins** (Kontakt 8, SINE Player and the plug-ins of the other priority libraries) is ordinary plug-in use by the customer under the customer's own licence. Whether any host's or library's terms restrict **automated offline rendering**, **caching rendered audio** (hybrid audio, PLY-137) or running in a **separate host process** is unknown. | `[owner]` licensing review |
| L-4 | **Ready-made profiles that Jubelle ships** for named commercial libraries: (a) whether naming products and vendors in Jubelle's interface or profile catalogue is acceptable nominative use of their trademarks; (b) whether a mapping table derived from a vendor's published documentation may be redistributed (facts versus the vendor's presentation of them); (c) whether any vendor programme or agreement exists or is needed. Until decided, Jubelle ships **no** vendor-named profiles; profiles come from the owner's own testing, kept in his user library (SPEC-064-R-118). | `[owner]` licensing review |
| L-5 | **User-shared profiles** (T-16): terms under which users share profiles (who owns a user-made profile; no vendor content, no state blobs, no sample content; SPEC-064-R-111). | `[owner]` |
| L-6 | **No reverse engineering.** Jubelle never parses a plug-in's opaque state to recognise the loaded patch (SPEC-064-R-81). Recognising an exact state the user already confirmed, by comparing its hash, does not interpret it. Whether even that is acceptable under each host's terms is unknown. | `[owner]` licensing review |
| L-7 | **Diagnostics** never upload plug-in states, audio or sample content by default (SPEC-064-R-106), protecting both the owner's licences and his customers' privacy. | — |
| L-8 | **AU, CLAP** (PLY-115, PLY-116) would carry their own SDK terms (CLAP recorded as MIT, D-30); the profile format is format-neutral so profiles survive a later format. | — |

## 6. Decisions that need the owner soon
1. **SPEC-001 v0.6 additive changes before M03** (ED-02, ED-04, ED-08, ED-09, ED-12): score-level plug-in instances and mixer channels, route/slot assignment, a list of named state blobs, playback transposition, technique-override parameters. Small and additive; needed before the native format writes the playback setup.
2. **Ready-made vendor profiles** shipped with Jubelle, or user-made only (L-4).
3. **Shared-route conflict fallback** default (SPEC-064 Q-64-03): keep the sounding note's state (recommended) or switch for the new attack.
4. **Performance MIDI export** offered as a third mode, off by default (Q-64-05).
5. **Automation** scope and where it lives (ED-13), by M10.
6. **Owner test sessions** with your libraries to fill the compatibility matrix (how, under DN-33).

## 7. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 30 Dec 2026 | A-ARTMAP-001 (ENV-A) | First version, including the OD-934 widening received during the session. |
