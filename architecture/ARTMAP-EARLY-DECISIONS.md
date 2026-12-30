# ARTMAP early decisions: what to fix now so that instrument integration needs no redesign later

| Field | Value |
|---|---|
| Status | **Draft** (A-ARTMAP-001, 30 Dec 2026; OD-933, OD-934). Recommendations only: nothing here changes an approved or reviewed specification. |
| Covers | *(OD-937, ED-18 to ED-23)* also the mixer routing and feedback-prevention architecture of SPEC-077; and the whole third-party instrument integration architecture of SPEC-064: intent and overrides, technique vocabulary, the plan event model and order, profile/instance/route/slot identity, the plug-in host process boundary, latency compensation, multi-output and mixer identity, state-chunk storage, profile storage and versioning, offline-render determinism, MIDI export separation, playback transposition and drum maps, automation, the "data, not code" rule, profile matching, process grouping |
| Inputs | `reviews/ARTMAP-001-review.md`; SPEC-064 v0.1; SPEC-001 v0.5 (Approved); SPEC-002 v0.4, SPEC-010 v0.6, SPEC-013 v0.5, SPEC-901 v0.5; ARCHITECTURE v0.6; ROADMAP v0.3; DECISIONS (OD-922: M01 finishing, M02 started; M03 not started) |
| What "touches written code" means | Implementation state is known here only from `DECISIONS.md`: M01 (score model, runtime incl. the audio boundary and settings) is written; M02 (editing) is in progress; M03 (native format, journal) and everything later is not written. No implementation code was read. Each entry says whether the change would touch M01–M03 code and how little. |

## Plain-language summary for the owner
Most of the integration can be decided when M09–M11 are specified. **Five things should be settled before the file format is finished (M03)**, because the file format would otherwise have to be migrated later: where plug-in instances and mixer channels live (so several instruments can share one Kontakt and one instrument can have several outputs), how a plug-in's settings are stored (two pieces, not one), a "play this note as technique X" override, a playback transposition, and embedding profiles in the project. All five are **additions** to the approved score model; none changes or removes anything, and the code already written needs only small additions. Because SPEC-001 is owner-approved, these need your approval (ED-02, ED-04, ED-08, ED-09, ED-12). The rest are for the coordinator and the later specifications, and are listed so that nobody designs them differently by accident.

*(OD-937)* **Mixer feedback prevention adds three more small items before M03** (ED-18 to ED-20): a rule in the score model that the mixer routing never contains a loop (so every edit, preset, Undo and Redo is checked by one rule), the final form of sends (destination, before or after the fader, level, on/off) plus an optional bus output for instrument channels, and a way to keep an unsafe connection from an opened project switched off instead of treating the project as damaged. All are additions to the approved model and need your approval; written code needs at most the shape of the existing "sends" field. ED-21 to ED-23 are for SPEC-070, SPEC-074 and the coordinator; SPEC-020 (undo) needs no change.

## Decision table (summary)
| ID | Decision | Decide by | Cost if late | Touches M01–M03 code | Mark |
|---|---|---|---|---|---|
| ED-01 | Technique vocabulary separate from printed symbols | SPEC-062 (before M09) | medium | no | `[coordinator]` |
| ED-02 | Where per-note playback overrides of technique live | before M03 format work (latest M09) | low–medium | small addition (M01 model) | `[owner]` |
| ED-03 | Plan event model and deterministic order (phases) | SPEC-060 (before M09); SPEC-901 G5 at next revision | high | no (G5 dumper not in M01–M03 scope `[confirm]`) | `[coordinator]` |
| ED-04 | Plug-in instance, route, slot and assignment identity | **before M03** writes the playback setup | high | small addition (M01 model) | `[owner]` |
| ED-05 | Profiles embedded in the project, content-addressed and versioned | SPEC-010 revision before M03 | medium | no (M03 not written) | `[coordinator]` |
| ED-06 | Plug-in host process boundary: generic host, mapping in the main process | SPEC-070 (M10) block format; SPEC-075 (M11) | high | no | `[coordinator]` |
| ED-07 | Latency: attack compensation in the plan, plug-in latency in the graph | SPEC-070 (M10) | high | no | `[coordinator]` |
| ED-08 | Multi-output and mixer-channel identity independent of instruments | **before M03** | high | small addition (M01 model) | `[owner]` |
| ED-09 | State-chunk storage: named list of opaque blobs plus profile pin | **before M03** | medium | trivial (one field becomes a list) | `[owner]` |
| ED-10 | Offline-render determinism: plan D1, plug-in audio D3, same plan live and offline | SPEC-073, SPEC-075 | medium | no | `[coordinator]` |
| ED-11 | MIDI export separation: a third, opt-in mode | SPEC-013 next revision (before M09 export) | low | no | `[owner]` (default) |
| ED-12 | Playback transposition and library drum-map corrections in the playback setup | **before M03** | low | small addition (M01 model) | `[owner]` |
| ED-13 | Automation data home and scope | SPEC-070 (M10) | medium | no | `[owner]` |
| ED-14 | Profiles are data, never code | now | very high | no | `[coordinator]` |
| ED-15 | Patch identity without parsing plug-in state | SPEC-074 (M11) | medium (licensing) | no | `[owner]` (licensing) |
| ED-16 | One intent stage shared by built-in sounds and plug-ins | SPEC-062/063 (M09) | medium | no | `[coordinator]` |
| ED-17 | Host-process grouping must allow per-instance isolation | SPEC-075 (M11) | medium | no | `[coordinator]` |
| ED-18 | *(OD-937)* Routing acyclicity is a score-model invariant over one routing graph | **before M03** (M01 addition task) | high | small addition (M01 validator) | `[owner]` |
| ED-19 | *(OD-937)* Sends get their concrete form; instrument channels get an optional output | **before M03** | medium | small addition (M01 model) | `[owner]` |
| ED-20 | *(OD-937)* Unsafe saved routing is kept as inactive routing records; load guard, not damage | **before M03** | medium | small addition (M01 model); M03 loader not written | `[owner]` |
| ED-21 | *(OD-937)* Sidechains, plug-in inputs and inserts are edges of the same graph; channel-level conservative nodes; the engine's topological order doubles as the check | SPEC-070 (M10), SPEC-074 (M11) | medium | no | `[coordinator]` |
| ED-22 | *(OD-937)* Routing automation contributes every destination it can select | SPEC-070 (M10), with ED-13 | medium | no | `[coordinator]` |
| ED-23 | *(OD-937)* Undo and redo need no special re-validation; the validator and the graph builder check every transaction | now (confirms SPEC-020 unchanged) | low | no | `[coordinator]` |

## The decisions

### ED-01 Technique vocabulary separate from printed symbols `[coordinator]`
- **Decide:** playback uses stable, namespaced technique IDs (never reused; aliases on rename); notation maps to them through a table (SPEC-062); profiles map them to messages (SPEC-064-R-06 to R-08).
- **By:** SPEC-062, before M09 implementation.
- **Cost if late:** if mapping were keyed by symbol kinds, every new symbol would need every profile changed, and shared profiles would break between versions.
- **Recommended:** as above. SPEC-001-R-215 already gives playing-technique attachments technique IDs with cancel groups; articulations keep their kinds and are mapped by the table.
- **Alternatives:** (a) map symbols directly to switches (rejected: couples libraries to notation); (b) free-text technique names (rejected: the FB §Y failure where text changed playback).
- **Touches written code:** no. SPEC-001's model already has the identifiers it needs.

### ED-02 Per-note playback overrides of technique `[owner]`
- **Decide:** the playback override block (SPEC-001-R-135) gains technique parameters: `playAs` (substitute technique IDs), `addTechnique`, `suppressTechnique`, and `allowSyntheticWithSample` (SPEC-064-R-15, R-32). A playback passage over a single note may carry them too.
- **By:** with the other SPEC-001 v0.6 additions before M03's format work; at the latest before M09.
- **Cost if late:** low–medium: the override block is a sparse map, so new parameter IDs are an additive minor format change (ARCH-R-50); late, it means one more minor schema version and editor work in M13.
- **Recommended:** additive parameters in SPEC-001 v0.6 (owner approval, because SPEC-001 is owner-approved, OD-901/OD-912).
- **Alternatives:** (a) a new never-printed "playback technique" attachment kind (more model surface); (b) per-patch only, through profiles (SPEC-064-R-27): works for the acceptance case "marcato → growl for one patch", but not for "this one note only".
- **Touches written code:** M01 model: the parameter-ID set of the override block gains entries; no structural change.

### ED-03 Playback-plan event model and deterministic order `[coordinator]`
- **Decide:** one event model for musical and control events, ordered by (time, route order, phase, channel, data order, element ID) with the seven phases of SPEC-064-R-17; times in seconds from the tempo map with an exact score position for the source; lead and compensation as offsets that never move the musical timeline.
- **By:** SPEC-060 (first M09 spec); SPEC-901-R-59 (G5 sort key) and SPEC-013-R-127 (equal-tick order) adopt the phases at their next revision.
- **Cost if late:** high: goldens (G5, MIDI bytes) would all change when the order is fixed, and a "switch after note" order would play wrong samples.
- **Recommended:** as above.
- **Alternatives:** (a) order by event kind only (current G5 wording; ambiguous for zero-lead switches); (b) give every switch a minimum lead of one tick (hides the problem, fails zero-lead patches).
- **Touches written code:** none expected; the G5 dumper belongs to M09 `[confirm]` with the coordinator's M01 checklist.
- *(A-ARTMAP-003, finding 7)* **Revised:** the key is (time; instance order; phase; event bus; channel; data order; source element ID; profile rule ID; action index): instance before phase, because routes of one instance can share state, and a final action index so no two events tie; every action has a phase (momentary starts in phase 2, non-zero-length switch note-offs in phase 1); plan order survives rounding to samples and ticks (SPEC-064-R-17).

### ED-04 Plug-in instance, route, slot and assignment identity `[owner]`
- **Decide:** plug-in **instances** become project-level objects with stable IDs (plug-in identity, saved states, buses); **routes** are (instance, event bus, channel); **slots** are user-declared patches inside an instance bound to a profile; each score instrument's playback setup holds an **assignment** referring to slot(s), with overrides (SPEC-064-R-60 to R-64).
- **By:** **before M03** writes the playback setup to the native format.
- **Cost if late:** high: SPEC-001-R-152 today keeps "sound source assignment … or plug-in instance" and one state blob **per instrument**. Sharing one multi-timbral instance between instruments, or one instrument using several slots, would then need a major format change (ownership moves from instrument to project), a migration, and new undo and delete policies.
- **Recommended:** SPEC-001 v0.6 addition: a score-level instance list; R-152's playback setup refers to an assignment; deleting an instrument deletes its assignment (cascade) but not a shared instance; deleting an instance nullifies assignments to it (they become "unassigned", SPEC-064-R-79 behaviour). The single-instrument case stays exactly as simple as today.
- **Alternatives:** (a) keep per-instrument ownership and duplicate instances per instrument (wastes memory and CPU, can't express a multi-timbral patch with shared state, the very conflict PR-A 7 asks Jubelle to detect); (b) put instances in the extension store until later (not interpreted by this version, SPEC-001-R-167; rejected).
- **Touches written code:** M01 model: one new object kind, one reference field in the playback setup, two delete-policy rows. Additive.
- *(A-ARTMAP-003, review SPEC-REVIEW-GPT-001 finding 4)* **Revised:** a route belongs to at most one slot of its instance (SPEC-001-INV-061; provisional, SPEC-064 Q-64-14); each slot persists a **state-sharing statement** per state kind (`switch`, `controller`, `program`; `unknown` = shared), replacing the single channel-isolation statement; plug-in parameter state is instance-wide; the resulting **state domains** (SPEC-064-R-67) are derived from persisted data only, so they are the same on every machine; a profile's isolation declaration is only offered to the user. Slots also persist an optional **confirmation** (SPEC-001-R-246; SPEC-064-R-79a). The shared-patch conflict choice keeps only `keepSounding` (`stealVoice` withdrawn: "Never steal a sounding voice", PR-A 7). Touches written code: none written yet beyond the v0.6 shapes; one enumeration becomes a three-member record.

### ED-05 Profiles embedded in the project, content-addressed and versioned `[coordinator]`
- **Decide:** every profile a project uses is stored inside the project as its canonical form, identified by digest, with profile ID and revision; the user library holds templates; updating a project's profile is explicit and undoable (SPEC-064-R-60, R-110).
- **By:** SPEC-010 revision before M03 implementation (a new part kind, for example `playback/profiles/<sha256>.json`, using the blob and manifest rules already there).
- **Cost if late:** medium: without it, playback would depend on files outside the project (breaks ARCH-R-29's purity and D1 tests) and projects would change when a library profile is edited.
- **Recommended:** as above.
- **Alternatives:** (a) reference by profile ID only (rejected, as above); (b) copy profile content into each assignment (duplicates; harder to update).
- **Touches written code:** no (M03 not written).
- *(A-ARTMAP-003, finding 3)* **Revised:** the digest is SHA-256 over the profile's exact canonical bytes (SPEC-064-R-24a: sorted members, no whitespace, exact-decimal number forms, unknown optional members canonicalised syntactically and kept); the document holds no digest member, so nothing is excluded; the format copies the bytes verbatim (SPEC-010-R-136). Profile ID and revision do not identify content: equal-revision copies with different digests may coexist, projects are pinned by digest and never replaced implicitly (SPEC-064-R-127a; SPEC-001-INV-056 revised). Cross-platform fixtures: SPEC-064 Appendix B.

### ED-06 Plug-in host process boundary `[coordinator]`
- **Decide:** the host process stays **generic**: it receives per-block event lists with sample offsets in the plan's order and returns audio; it never reads profiles or computes states. Intent, mapping, chase and restoration bursts are computed in the main process by the playback preparer (non-RT) and delivered as prepared blocks (SPEC-002-R-54). After a host restart, the main process re-sends states and a chase burst (SPEC-064-R-101).
- **By:** SPEC-070's block format (M10) must carry per-route event lists with phase order; SPEC-075 (M11).
- **Cost if late:** high: mapping in the host process would duplicate state and make crash recovery lose it.
- **Recommended:** as above.
- **Alternatives:** (a) mapping inside the host process (rejected: state lost on crash; host must load profiles); (b) mapping on the audio thread (rejected: SPEC-002-R-55).
- **Touches written code:** no. M01's audio boundary (prepared blocks, rings, epochs) is generic and fits.

### ED-07 Latency compensation `[coordinator]`
- **Decide:** two separate mechanisms. **In the plan (D1, plug-in independent):** lead times and declared sample-attack offsets (SPEC-064-R-45, R-46), with pre-roll. **In the audio graph:** each plug-in's reported latency and the host-process transport delay, compensated by aligning all sources (SPEC-064-R-48).
- **By:** SPEC-070 (M10).
- **Cost if late:** high: baking plug-in latency into the plan would make plans machine- and plug-in-version-dependent (no D1 goldens) and double-compensate when the graph also compensates.
- **Recommended:** as above.
- **Alternatives:** compensate everything in the plan (rejected, as above); compensate nothing (rejected: T-6).
- **Touches written code:** no.

### ED-08 Multi-output and mixer-channel identity `[owner]`
- **Decide:** mixer channels are project-level objects with stable IDs, independent of instrument IDs; an instance's output buses connect to channels; several sources may feed one channel; stems are made per channel or channel group (SPEC-064-R-69, R-70).
- **By:** **before M03**, with ED-04 (SPEC-001-R-152 now stores "mixer channel state" inside each instrument's playback setup).
- **Cost if late:** high: a drum library with six outputs, or two instruments on one stereo output, cannot be expressed with one mixer state per instrument; changing ownership later is a major format change.
- **Recommended:** SPEC-001 v0.6 addition: a score-level mixer-channel list; the per-instrument mixer state becomes a reference to the instrument's default channel, created automatically, so simple scores look exactly as they do now.
- **Alternatives:** (a) one channel per instrument plus "extra outputs" lists (awkward for shared outputs); (b) leave mixer data outside the score (breaks "saved with the score", FB §D).
- **Touches written code:** M01 model: one new object kind and a reference. Additive.
- *(A-ARTMAP-003, finding 1)* **Revised (supersedes the "Recommended" line above):** the per-instrument mixer state is **not** turned into a reference. One ownership model (SPEC-001-R-243): the **instrument channel** is the channel state each playback setup owns (SPEC-001-R-152, unchanged); **score mixer channels** are separate objects; each channel is one gain stage and one graph node; a plug-in instance is one node and no gain stage; for an `assignment` instrument, sound enters the mixer only through the instance's output connections, each bus into exactly one channel. Simple scores look as before because the assigning command connects bus 0 to the instrument's own channel; shared outputs go to a score mixer channel (SPEC-064-R-69a). Worked, serialised examples with graph and gains: SPEC-010-R-134, tests T-70.

### ED-09 State-chunk storage `[owner]`
- **Decide:** each instance stores an **ordered list of named opaque blobs** (for VST3 in the public model: the processor component's state and the edit controller's state), with the plug-in identity as reported and a **profile pin** (profile ID, revision, digest) per slot; Jubelle never parses a blob (SPEC-064-R-81, R-91).
- **By:** **before M03**.
- **Cost if late:** medium: SPEC-001-R-152 says "an opaque plug-in state blob" (one); storing two states in one blob would need a Jubelle-defined wrapper inside the blob, and a later split would need a migration.
- **Recommended:** SPEC-001 v0.6: "one or more named opaque blobs"; SPEC-010-R-11 already stores each blob once by digest.
- **Alternatives:** a Jubelle wrapper format inside one blob (works, but hides structure from the format's integrity rules).
- **Touches written code:** M01 model: one field becomes a list of (name, blob reference). Trivial.

### ED-10 Offline-render determinism `[coordinator]`
- **Decide:** the plan, pre-roll and chase are D1 and identical for live playback and offline export; plug-in audio is D3 (SPEC-002-R-115); offline export uses the plug-in standard's offline processing mode where supported, otherwise renders at real-time pace (SPEC-064-R-95).
- **By:** SPEC-073 and SPEC-075.
- **Cost if late:** medium: export and playback could diverge, which the owner's acceptance case forbids ("live and offline event order agree").
- **Recommended:** as above; a test compares the plan dumps of a live run (fake device) and an export (SPEC-064 T-28).
- **Alternatives:** a separate export planner (rejected: two code paths).
- *(A-ARTMAP-003, finding 9)* **Revised:** the chase is defined from a common starting state (everything unknown) and is the same live and offline, except that program and bank changes already in place are not repeated; the target state is D1; unknown defaults and leads beyond the pre-roll cap get visible fallbacks (SPEC-064-R-58).
- **Touches written code:** no.

### ED-11 MIDI export separation `[owner]` (default)
- **Decide:** SPEC-013's existing modes keep SPEC-013-R-119 (no library data). A third mode, "performance MIDI for this sound setup", writes the plan as sent to each route (SPEC-064-R-113).
- **By:** SPEC-013's next revision, before M09's MIDI-export-from-performance work.
- **Cost if late:** low.
- **Recommended:** offered, off by default (Q-64-05).
- **Alternatives:** an option inside performance mode (confusing: the same file would mean two things).
- **Touches written code:** no (M04 not written).

### ED-12 Playback transposition and drum-map corrections `[owner]`
- **Decide:** the assignment (playback setup) holds a playback transposition (semitones, optional cents) and the per-score library drum-map corrections that SPEC-001-R-025 already anticipates "in the playback setup"; neither ever touches notation or switch numbers (SPEC-064-R-44, R-75).
- **By:** **before M03**, with ED-04.
- **Cost if late:** low: additive fields.
- **Recommended:** SPEC-001 v0.6 additive fields.
- **Alternatives:** profile-only transposition (insufficient when the same patch is used for a different octave in one project).
- **Touches written code:** M01 model: additive fields.

### ED-13 Automation `[owner]`
- **Decide:** whether mixer and plug-in parameter automation is in scope for 1.0, and its data home. Recommended: automation lanes in the playback setup, anchored to score positions, never printed, played through the plan (plug-in parameters) and the graph (mixer) (SPEC-064-R-72).
- **By:** SPEC-070 (M10); UI in M14.
- **Cost if late:** medium: needs a model addition either way; anchoring to seconds instead of score positions would break when tempo or bars change (the lesson of SPEC-001 principle 3).
- **Recommended:** as above, as a later additive SPEC-001 change; nothing needed before M03.
- **Alternatives:** automation as hidden spanners in the music (mixes playback setup into the music, rejected); no automation (owner's choice).
- **Touches written code:** no.

### ED-14 Profiles are data, never code `[coordinator]`
- **Decide:** profiles contain no scripts or evaluated expressions; every library is interpreted by the same engine code; a build check keeps library names out of engine code (SPEC-064-R-01, R-26, T-31).
- **By:** now.
- **Cost if late:** very high: a scripting escape hatch, once used by profiles, would need a sandbox (SPEC-110), security review and a licence question for every shared profile, and would make "no engine change for a new library" untestable.
- **Recommended:** as above. If a library ever needs behaviour the schema can't express, the schema gets a new declarative feature in a minor version.
- **Alternatives:** profiles as scripts (rejected).
- **Touches written code:** no.

### ED-15 Patch identity without parsing plug-in state `[owner]` (licensing)
- **Decide:** patch identity comes from the user's confirmation or a verified profile match; Jubelle never interprets a plug-in's opaque state. Optional: recognise a state identical (by digest) to one the user already confirmed (SPEC-064-R-80, R-81).
- **By:** SPEC-074 (M11).
- **Cost if late:** medium: if implementation drifted into decoding a host's state format, that would raise reverse-engineering and licence questions (review L-6) that are costly to unwind.
- **Recommended:** as above; the digest option only after the owner's licensing review.
- **Alternatives:** decode host state formats (rejected: licensing risk, brittle across versions).
- **Touches written code:** no.

### ED-16 One intent stage for built-in sounds and plug-ins `[coordinator]`
- **Decide:** the built-in sampler (SPEC-071) consumes the same performance intents as profiles do (SPEC-064-R-14); built-in sounds have their own internal "profile" in the same format where they use switches or layers.
- **By:** SPEC-062/063 (M09) and SPEC-071 (M10).
- **Cost if late:** medium: two interpretations of the same score would sound different for reasons nobody can explain.
- **Recommended:** as above.
- **Alternatives:** a separate built-in path (rejected).
- **Touches written code:** no.

### ED-17 Host-process grouping `[coordinator]`
- **Decide:** SPEC-075's grouping options (ARCH §8.1: one host per plug-in or per vendor, `[confirm]`) MUST include **one host per instance**, so a crash in one instance affects only the instruments assigned to it; grouping into fewer processes is an optimisation the user may choose for CPU or memory (OR-V).
- **By:** SPEC-075 (M11).
- **Cost if late:** medium.
- **Recommended:** per instance by default `[confirm]` with SPEC-900 measurements (PB-080, PB-082), with grouping per plug-in available.
- **Alternatives:** per vendor only (one crash silences many instruments).
- *(A-ARTMAP-003, finding 12)* **Revised:** a crash or hang affects exactly one process group, which the interface shows; hangs are detected by missed block deadlines and a liveness check, the audio thread never waits (missing audio is silence for that group), host messages carry a generation number so late audio of an old host is discarded, and restarts are bounded (SPEC-064-R-100, R-101a).
- **Touches written code:** no.

### ED-18 Routing acyclicity as a score-model invariant `[owner]` *(OD-937)*
- **Decide:** "the routing graph has no cycle" is an invariant of the score model (SPEC-001-INV-059, over the derived graph of SPEC-001-R-239), generalising the existing INV-055 (mixer-channel outputs only) to plug-in output connections, instrument-channel outputs and sends, and, as later versions add their data, sidechains, plug-in inputs and routing automation. One guard implementation (a pure function) is used by the command layer (to explain a refusal), the incremental validator (backstop) and the engine's graph builder (before publishing) (SPEC-077-R-10, R-11).
- **By:** the M01 addition task before the M03 format writer (the same task as ED-02/04/08/09/12).
- **Cost if late:** high: without it, every path that changes routing (commands, shortcuts, scripts, presets, profile packages, undo, redo, journal replay, paste) would need its own check, and a path added later could forget it; a file written before the invariant could hold a loop that later versions would then have to treat as damage.
- **Recommended:** as above. The check runs only when a transaction touches routing data, so it costs nothing for other edits (SPEC-077-P-07).
- **Alternatives:** (a) check only in the mixer UI (rejected: OR-F 6 requires undo/redo and presets; scripts and shortcuts bypass the UI); (b) check only in the audio engine (rejected: the score could hold a loop that the engine then refuses to play, and the user would get no explanation at the time of the edit).
- **Touches written code:** M01 validator: one invariant with a small graph search over channels and instances, plus test generators. M02's transactions and undo are unchanged (ED-23). No existing behaviour changes, because no M01–M02 command creates sends or bus routing yet `[confirm]` with the coordinator's M01 checklist.

### ED-19 Sends and instrument-channel outputs in their final form `[owner]` *(OD-937)*
- **Decide:** the "sends" that SPEC-001-R-152 (approved 0.5) names without a form become an ordered list of (target score mixer channel, tap pre/post-fader, level in dB or −∞, on) (SPEC-001-R-237); an instrument's own channel may name an output score mixer channel, absent = the main mix as now (SPEC-001-R-238).
- **By:** **before M03** writes channel state.
- **Cost if late:** medium: whatever ad hoc form M01/M03 gave sends would be written to files and need a migration; group buses for built-in instruments could not be expressed (OR-F names group buses).
- **Recommended:** SPEC-001 v0.6 additions (written by A-FBG-001), serialised by SPEC-010-R-127.
- **Alternatives:** (a) leave sends unspecified until SPEC-070 (rejected: M03 comes first); (b) route instruments to buses only through plug-in output connections (rejected: built-in sounds have none).
- **Touches written code:** M01 model: if the channel state already holds sends in some form, that field takes the new shape (a value type change inside the playback setup, no structural change); one optional reference field on the instrument channel. Additive for documents (both default to the 0.5 meaning).
- *(A-ARTMAP-003, finding 2)* **Revised:** every channel is in exactly one **output state**: default (no output reference: main mix), explicit (a score mixer channel), or **blocked** (a `channelOutput` record of effect `blocksOutput` and no output reference: the output feeds nothing, while the channel's accepted sends stay active and audible) (SPEC-001-R-244; serialised in SPEC-010-R-135).

### ED-20 Unsafe saved routing kept inactive, not treated as damage `[owner]` *(OD-937)*
- **Decide:** a score-level list of **inactive routing records** (SPEC-001-R-240) keeps connections that would close a loop: created by the **load guard** (SPEC-077-R-33; SPEC-010-R-128), which runs before the full validator in a fixed, deterministic order (outputs before sends before sidechains), and by "Apply the rest" for presets; repaired by undoable commands. A file with a loop opens as an ordinary document with a notice (not D2, not "(repaired)"), keeping every score datum.
- **By:** **before M03**: the loader and its outcomes (SPEC-010-R-58, R-59) are being implemented there.
- **Cost if late:** medium: under SPEC-010 0.7 without this, a loop fails the full validator and the file goes to D2 ("Open what can be read", "(repaired)"), which treats an intact score as damaged and has no repair pass that keeps the connection (OR-F 5 asks for "repair without discarding score data").
- **Recommended:** as above.
- **Alternatives:** (a) a D2 repair pass that drops the closing connection (rejected: discards the user's routing, and "(repaired)" is alarming for an intact score); (b) an `inactive` flag on every send and output (works, but spreads the state over many objects and makes "active" a property every engine path must test; one list is easier to show, repair and test).
- **Touches written code:** M01 model: one new object kind and its validator (SPEC-001-INV-060). M03 loader: not written; one pass between model build and the full validator.
- *(A-ARTMAP-003, findings 2, 15, 19)* **Revised:** records carry an **effect** (`blocksOutput` from the load guard; `keptPrevious` from "Apply the rest" when a preset tried to re-target an existing output, which then stays active and unchanged) and, for sends, their **index**; the effect of each repair command and of undo is defined (SPEC-001-R-244). "Apply the rest" chooses the connections kept off by adding the preset's connections one at a time in the preset's order, as the load guard does, and the result is validated again as a whole (SPEC-077-R-31). The load guard first finds the strongly connected components of the whole file graph and runs its one-at-a-time insertion only inside them, with the same result in linear time when the file has no loop (SPEC-077-R-33).

### ED-21 Sidechains and plug-in inputs in the same graph; conservative nodes `[coordinator]` *(OD-937)*
- **Decide:** one routing graph for everything that can carry audio: sidechain inputs of built-in effects (SPEC-076) and plug-ins (SPEC-074) are edges from the feeding channel to the host node; a plug-in instance's every input feeds its every output (internals unknown); each channel is one node (SPEC-077-R-05, R-08). The engine's graph builder obtains its processing order from the same topological sort that checks for cycles (SPEC-077-R-18).
- **By:** SPEC-070 (M10) and SPEC-074 (M11), which add the insert and sidechain data to SPEC-001-R-239 as a later additive change.
- **Cost if late:** medium: a separate "sidechain dependency" check would duplicate the graph and could disagree with it; per-tap nodes chosen ad hoc could accept a loop.
- **Recommended:** as above; a refinement to tap-level nodes only with the proof and oracle test of SPEC-077-R-08.
- **Alternatives:** (a) ignore sidechains (rejected: OR-F scope; a sidechain loop can still feed back through the effect's output); (b) tap-level nodes from the start (more permissive, more complex; deferred).
- **Touches written code:** no (inserts and sidechains are M10/M11 data).
- *(A-ARTMAP-003, finding 14)* **Revised:** the plug-in's internal dependency is implied by its single node, not written as an edge (no false self-loop); inserts live inside their channel and are never also instance nodes; ordinary audio inputs of instances are edges like sidechains (SPEC-077-R-05, R-08a).

### ED-22 Routing automation counts every destination it can select `[coordinator]` *(OD-937)*
- **Decide:** when automation (ED-13; data in M10, UI in M14) or any other time-varying control can switch a connection's destination, the routing graph contains an edge to **every** destination it can select, so the check is made once, when the automation is edited, and playback never switches into a loop (SPEC-077-R-05 item 7, T-17).
- **By:** SPEC-070 (M10), with ED-13's data home.
- **Cost if late:** medium: checking at play time would be on or near the audio thread and could only mute, not explain.
- **Recommended:** as above. Automation of levels, pans and mutes adds no edges (SPEC-077-R-06).
- **Alternatives:** check each automation point at play time (rejected, as above).
- **Touches written code:** no.

### ED-23 Undo and redo need no special re-validation `[coordinator]` *(OD-937)*
- **Decide:** undo, redo, jumps and journal replay are SPEC-001 transactions already checked by the incremental validator (SPEC-020-R-06, R-07, R-09, §7.3), and they restore committed states, which satisfied SPEC-001-INV-059 when committed; so the history needs no routing logic of its own. Their routing reaches the engine like any other change (validated graph block, atomic swap at a buffer boundary, no interruption; SPEC-077-R-29). A refused change creates no step (SPEC-020-R-03). A step that would fail is a program error handled by SPEC-020-R-37.
- **By:** now: it confirms that **SPEC-020 needs no change**.
- **Cost if late:** low.
- **Recommended:** as above.
- **Alternatives:** a routing re-check inside the history manager (rejected: duplicates the validator; can disagree with it).
- **Touches written code:** no (M02 undo code unchanged).

## What this means for current milestones
- **M01, M02:** continue unchanged. The only M01 code affected is the playback-setup part of the score model, and only by additions (ED-02, ED-04, ED-08, ED-09, ED-12), once the owner approves SPEC-001 v0.6.
- **M03:** SPEC-010's revision adds the embedded-profile part kind (ED-05) and the new objects' serialisation; do it in the same pass as the SPEC-001 v0.6 additions, before the format writer is implemented.
- **M04:** no change; SPEC-013's third export mode is written before M09 (ED-11).
- **M09–M11:** as allocated in SPEC-064 §10.
- *(OD-937)* **M01 addition task, M03:** ED-18 to ED-20 add to the same M01 addition task: the send form, the instrument-channel output, the inactive-record kind, SPEC-001-INV-059/060 and the guard as a pure function (written against SPEC-001 v0.6 §5.15.13); M03 serialises them and runs the load guard (SPEC-010 §5.3.8). **Written M01–M02 code:** no behaviour changes; the only possible touch is the shape of the existing "sends" field if M01 already stores one (ED-19). M02 (transactions, undo) is unchanged (ED-23).
- *(OD-937)* **M10–M14:** as allocated in SPEC-077 §10 (engine graph M10; sidechains and plug-in buses M11; command path and theme M12; mixer and routing view M14).

## Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 30 Dec 2026 | A-ARTMAP-001 (ENV-A) | First version, widened to the whole integration architecture by OD-934. |
| 0.1 + OD-937 | 30 Dec 2026 | A-FBG-001 (ENV-A) | ED-18 to ED-23 for SPEC-077 (mixer feedback prevention, OD-937): routing acyclicity as a model invariant, send form and instrument-channel output, inactive routing records and the load guard, sidechains in one conservative graph, routing automation, undo and redo; table rows, milestone notes, Covers field. ED-01 to ED-17 unchanged. |
| 0.1 + A-ARTMAP-003 | 30 Dec 2026 | A-ARTMAP-003 (ENV-A) | Revisions after the outside review `reviews/SPEC-REVIEW-GPT-001.md` (disposition `reviews/SPEC-REVIEW-GPT-001-disposition.md`): ED-04 (route in one slot, per-kind state sharing, confirmation, `stealVoice` withdrawn), ED-05 (digest input, equal-revision conflicts), ED-08 (one channel-ownership model, superseding the reference wording), ED-19 (three output states), ED-20 (record effects, Apply the rest order, linear load guard); also ED-03, ED-10, ED-17, ED-21 notes. Marked *(A-ARTMAP-003)*. |
