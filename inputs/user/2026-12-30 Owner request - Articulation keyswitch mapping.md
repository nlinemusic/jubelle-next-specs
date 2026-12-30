# Owner request: articulations that play the right sample (30 Dec 2026, 03:27 CT)

Stored verbatim. Part 1 is the owner's message; part 2 is the attached proposal file (Jubelle-Keyswitch-Articulations.md), unchanged.

## Part 1: owner's message (verbatim)

I want to add the attached feature proposal to Jubelle Next as an owner-requested requirement.

The goal is for Jubelle to automatically translate written articulations into the appropriate instrument library keyswitches and playback instructions.

I want users to be able to load instruments such as Straight Ahead Jazz Horns or Session Horns Pro, select an instrument profile, and write music normally without needing custom scripts, hidden staves, grace notes, or manual keyswitch programming.

Please:

1. Review the attached proposal against the existing specifications and feature inventory.
2. Incorporate the requirements into the appropriate M09 playback and M11 VST3 hosting specifications.
3. Make articulation mapping a native, extensible part of Jubelle's playback architecture.
4. Preserve independent dynamics, expression, velocity and articulation control wherever the instrument supports them.
5. Support automatic keyswitch resetting, customizable mappings, MIDI Learn, adjustable timing and reusable instrument profiles.
6. Ensure the architecture supports other third-party instrument libraries without requiring engine modifications.
7. Add acceptance tests covering the problems described in the proposal.
8. Record this as an owner-requested feature and update the roadmap where appropriate.

Please identify any architectural decisions that need to be made now to avoid expensive redesigns later.

Maintain all clean-room and proprietary licensing requirements. Do not delay current milestone development unnecessarily.

The intended experience is simple: write the articulation on the score, and Jubelle automatically makes the instrument perform it correctly.

## Part 2: attached proposal (verbatim)

# Jubelle | Articulations that play the right sample

Owner proposal for M09 score playback and M11 VST3 hosting • For coordinator review • No implementation or patch values implied

## The musician’s workflow

Load a Kontakt instrument, choose its patch profile once, and write normally. Put a scoop on the first trumpet note, a fall on the last one, then write an unmarked note. Jubelle selects the scoop and fall samples and restores the active base technique for the next attack. A crescendo through the phrase still works. Switching libraries keeps the score intact.

Start with Straight Ahead Jazz Horns and Session Horns Pro. Treat each patch and version separately. Kontakt alone does not identify the loaded instrument. Suggest verified matches, ask when ambiguous, and offer manual setup. Never assume that two patches share keys or that every technique has a dedicated sample.

## Proposed requirements

1. **Read notation as musical intent.** Resolve staff, voice, instrument changes, slurs, technique spans and note markings at each sounding attack. A fall attached to a note can select a sampled fall before its attack even though the symbol extends past the note. A tie continuation must not retrigger the note. Support end-of-note triggers when specified by the patch.
2. **Keep switches out of the score.** Generate control events only in the playback plan. Never add hidden staves, grace notes, rests or printable data. Preserve layout, part extraction, undo history and written pitches. Omit control notes from notation exports and ordinary musical MIDI export. Offer a separate performance MIDI option that includes them.
3. **Map per patch.** Each rule records the marking or combination, route, MIDI note number (0–127), switch velocity, trigger mode, lead time, hold or release timing, and return action. Store numeric notes independent of octave labels. Never transpose switches with written or concert pitch, octave corrections or instrument transposition. Support latched, momentary and one-shot switches, plus optional CC, velocity or channel actions where the patch requires them.
4. **Resolve combinations explicitly.** Prefer a matching combination, then an attack-specific technique, then an active span, then the patch default. Apply compatible modifiers separately. For an accented fall, select the fall sample and retain the accent where supported. Show unresolved conflicts. Never silently send two mutually exclusive switches. Allow per-note playback overrides without changing the printed mark.
5. **Protect expression.** Keep switch velocity independent of the musical note. Preserve the configured dynamics, CC1, CC11, volume and pan paths. Never reserve musical velocities globally for falls or scoops. If a patch uses velocity layers to choose techniques, show the trade-off and let the user choose the mapping. Avoid applying a second synthetic accent or shortening an already short sample unless requested.
6. **Restore the correct state.** Track each independent instrument slot and channel. After a temporary technique, return to the underlying span or default as its patch requires. Release held switches on stop or route change. Rebuild state on seek, loop, repeat, restart, patch reload and offline export. Use pre-roll for the first attack when necessary. Order same-time events deterministically and never shift the musical beat to accommodate a switch.
7. **Handle simultaneous parts.** Detect incompatible techniques sharing a switch state, including a sustained note on one voice under a new attack in another. Route to configured independent channels or instances where possible. Otherwise show the conflict and use a documented fallback. Never steal a sounding voice or assume that different MIDI channels isolate a shared patch.
8. **Make setup reusable.** Provide a mapping editor with audition, manual numeric entry, MIDI Learn from observable input, timing controls, reset, duplicate and per-project overrides. Do not assume clicks on a plug-in keyboard return MIDI. Save versioned profile data and routing with the project. Allow reusable user presets. Missing or mismatched patches must leave notation editable and offer remapping. Store no sample content.
9. **Explain playback.** Selecting a note should reveal the resolved technique, patch, route, switch number, timing and fallback reason. Let the musician audition the note and restore prior state afterward. Suppress unverified switches on an unavailable route so they cannot sound as bass notes.

## Initial acceptance tests

| Case | Expected result |
|---|---|
| Scoop → ordinary → fall → ordinary on a transposing trumpet | Correct samples, no stuck switch, no extra displayed or audible notes. Switching concert pitch leaves control numbers unchanged. |
| Soft and loud accented falls under a crescendo | Same intended technique, distinct dynamics where supported, continuous expression and no double accent. |
| Marcato and staccatissimo | A user can map them to Growl and Brass Shake for one patch only. These are optional overrides, never universal defaults. |
| Begin mid-slur, loop across a fall, stop on a held switch | First attack has correct state, loop repeats consistently, stop releases the switch. |
| Trombone 3 and 4 plus overlapping voices | Each assigned part responds independently. A shared-route conflict is visible and reproducible. |
| Ties, chords and repeated pitches | No retrigger on tie continuation, no duplicate switch per chord when a single switch suffices, correct one-shot rearming. |
| Save, reopen, change library, export | Mapping survives reopen, printed score stays identical, live and offline event order agree, ordinary MIDI contains no keyswitches. |
| Missing patch or unknown switch | No guessed notes. Show a useful warning and preserve the score. |

## Validation and ownership

Use synthetic event traces and a mock instrument first. Verify actual patch names, versions, trigger modes and note numbers with authorized documentation or owner testing, then listen on both libraries. Record which cases are verified, unsupported or awaiting hardware. Do not treat these examples as vendor mappings. Keep all work within Jubelle’s clean-room, provenance and review process.
