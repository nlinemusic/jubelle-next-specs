# Instrument Rack · four trumpets in one window

Owner-requested design for review, 30 December 2026. Companion to [Score and Mixer](Jubelle-UI-Design.md). The example uses one locally installed Kontakt 8 instance with four independently responding patches.

![Instrument Rack showing a shared instance and four separate returns](Jubelle-Instrument-Rack.png)

## Set up the section

1. Select the four trumpet staves in Score and choose **Assign to shared instrument**. Open Instrument Rack from the window menu, Mixer or Soundstage. Preserve the score selection and play position.
2. Choose an existing instance or create one named **Trumpets**. **Open plug-in** always brings forward the same editor for all four rows. Also offer individual instances for users who need them.
3. Load four patches in the plug-in and confirm their receiving channels and audio outputs. Use a verified preset when available. If the plug-in cannot expose a patch name or configure its internal routing, guide the user through the manual step. Never infer a patch from the plug-in name.
4. Propose free channels on the selected event bus and available stereo outputs from a verified map or explicit user choice. Show occupied channels and existing returns. Let the user reuse returns without replacing their inserts, sends, gain or automation.
5. Choose a profile for the selection, then adjust individual rows. Offer a section bus or the existing Brass bus. Show the proposed changes before committing.

| Score instrument | Patch slot | MIDI on input A | Plug-in audio pair | Mixer return |
| --- | --- | --- | --- | --- |
| Trumpet 1 | 01 | 1 | 1–2 | Tpt 1 |
| Trumpet 2 | 02 | 2 | 3–4 | Tpt 2 |
| Trumpet 3 | 03 | 3 | 5–6 | Tpt 3 |
| Trumpet 4 | 04 | 4 | 7–8 | Tpt 4 |

The pairs are plug-in outputs. The four returns can all reach the same physical speakers through Brass, Mix Bus and Master. Keep each return independently mixable and available for stem export. Do not also feed a duplicate copy of the summed instrument into Master.

**Test** auditions one validated slot and identifies the responding return. Restore the previous articulation and controller state afterward. Report silence or unexpected returns as diagnostic hints. If isolation cannot be tested safely, disable Test and explain why. Each button has a distinct accessible name such as “Test Trumpet 3”. Keyboard navigation announces the staff, slot, channel, pair and return.

**Apply routing** rechecks available buses, assignments and the full feedback path against the latest project state. Apply Jubelle changes together as one undo step. If any route became invalid, retain the existing mix and identify the affected row. Cancel discards pending Jubelle edits. Explain that manual changes inside an external editor may persist separately.

## Native articulation playback

**Edit mapping** pairs written techniques with playback actions. A rule can select a keyswitch, controller, velocity response or alternate patch. Allow lead time, latch or momentary behavior, release, default sustain, note length, attack compensation and playback-only transposition. Show MIDI note numbers alongside pitch names to disambiguate octave labels.

For a fall, send the configured switch before the attack on the target route. Preserve the note’s dynamic and return to the appropriate state for the next attack. Keep switch events out of printed notation, score staves and grace notes. Keep attack velocity, sustained dynamics, expression and mixer gain independent where the patch permits. CC1 and CC11 in the illustration are examples. Flag incompatible mappings instead of reserving velocity values or silently reducing dynamic resolution.

Different channels alone do not guarantee independent switch state. Require a verified mapping or explicit user confirmation. For overlapping incompatible techniques use a declared independent alternative if available. Otherwise preserve the sounding note, indicate “Shared patch busy” on the affected attack and offer another slot. Re-establish switch and controller state before playback after seeking, looping, reopening or starting an export midway.

## Save and reuse

Keep one saved instance state, stable instrument and return identities, slot assignments, output mapping and embedded profile revisions with the project. Allow reuse in a big-band template. Downloadable profiles contain mapping data only. Exclude samples, plug-ins, proprietary presets, scripts, credentials and license data. Preview profile updates and preserve local overrides. Missing instruments stay visible with their original assignments and a relink action. Never silently substitute an installed patch.

## Acceptance checks for the playback team

| Exercise | Expected observation |
| --- | --- |
| Play a shake, sustain, fall and staccato simultaneously on trumpets 1–4 with a profile supporting all four | Each slot receives only its own switches and notes. The sustained voice continues unchanged. |
| Repeat the same fall at piano and fortissimo, then play a plain note | Both falls retain their intended dynamics and the plain note returns to sustain. No score objects are added. |
| Start mid-phrase and export the same bars | Compare planned events with continuous playback. Confirm controller and switch state before the first sounding note. |
| Advertise only one stereo pair | Offer one shared return or separate instances. Never show four independent returns for one mixed pair. |
| Solo and export each dry return with sends off | Each stem contains only the intended patch. Reorder staves, save and reopen. The four routes still match by identity. |
| Change routing during setup so a proposed send closes a loop | Reject the batch before audition or publication. Confirm no partial returns or undo entries remain. |
| Compare one shared instance with four individual instances | Measure load time, peak memory and audio deadline misses with the same patches, buffer and score before claiming savings. |

## Review scope

Astra/GPT design proposal and original AI-assisted mockup based on the owner's Jubelle mixer. Kontakt is an example, with no claim of verified library compatibility. Coordinate with draft SPEC-064 R-47, R-58, R-60–70, R-84, R-89–95 and R-122–129, plus the SPEC-077 feedback guard. No specification approval or executable changes.
