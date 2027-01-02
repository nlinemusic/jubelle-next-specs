# Jubelle window studies

Original design proposals for review, 1 January 2027. The [score and console](Jubelle-UI-Design.md) and [instrument rack](Jubelle-Instrument-Rack.md) remain unchanged. These studies cover the remaining checklist views. Example values illustrate controls and confer no approval on defaults, fonts, devices or integrations.

Open each view from the current selection. Preserve keyboard focus, viewport, sounding position and pending edits on return. Tab follows reading order. Escape cancels the preview and restores the prior settings. Expose selected state and validation text to assistive technology. Show a reason for every unavailable action. Keep previews reversible and apply a complete musical edit as one undo step. Stop remains available during playback. In a narrow window move the inspector below the preview with the action row pinned.

Astra generated the original static images with geometric primitives and rasterized Inter text. No external score, music font, application screenshot or redistributable font file is included.

## 241 · Playback toolbar

![Choose the controls that stay within reach above the score.](Window-241.png)

Reorder by keyboard or dragging. Announce the new position and retain accessible names in icon mode. On overflow keep transport controls visible and move optional items into More.

## 242 · Transport

![Audition the selected phrase without losing your place.](Window-242.png)

Use a half-open loop. On pause retain pass and beat. Seeking to a repeated position offers the available visits. Device loss stops the transport and requires an explicit restart.

## 243 · Instrument setup

![Trumpet section   /   Four independent players](Window-243.png)

Keep written and sounding pitch distinct. Preview any changes to existing parts before committing. A patch assignment opens the shared rack at the selected instrument.

## 244 · Articulation mapping

![Trumpet 1   /   Brass ensemble   /   Channel 1](Window-244.png)

Separate Jazz Turn from classical turns and Shake from trills. Refuse conflicting controller assignments. An unknown patch silences its route until confirmed. Report unsupported marks without inventing library-specific triggers.

## 245 · Plug-in routing

![Four trumpet parts share one Brass instance with separate returns.](Window-245.png)

Open the same editor from all four parts. Refuse two distinct patches listening on one channel and show both names. For a shared patch on one channel, preserve a held unison and suppress a colliding second attack. Reject feedback before replacing a route.

## 246 · Repeat playback

![Section B   /   Bars 18–21   /   Full score](Window-246.png)

Preview the actual visit order, including skipped endings and jump targets. Reject an unbounded path with its source location. Reducing the count flags unavailable choices and preserves them for correction.

## 247 · Play on passes

![Section B   /   Bars 18–21   /   Three total plays](Window-247.png)

PLY-184 proposal. Apply to selected instruments before tie resolution. Require at least one pass. Every pass tracks changes in count. A hidden label never changes sound. Name the governing repeat for nested selections. Flag an orphaned rule if its repeat disappears.

## 248 · Tap tempo

![Set a pulse for the passage beginning at bar 18.](Window-248.png)

Show the measured intervals and identify rejected taps. Reset starts a fresh series. Do not change the score until confirmation. MIDI and pedal inputs remain unavailable pending approval.

## 249 · Tempo recording

![Take 2   /   Bars 17–24   /   Accelerando into ritardando](Window-249.png)

Keep the prior take available for comparison. Allow a smaller punch range and show its joining points. Reject invalid timestamps. Restore the previous curve on cancellation. Production interpretation awaits SPEC-061.

## 250 · Dynamic curve

![Trumpet 1   /   Written crescendo with a local playback adjustment](Window-250.png)

Show explicit end marks, inherited levels and overrides separately. Allow numeric editing at the selected point. Replaying the passage must restore the same start level without affecting another staff.

## 251 · Keyboard shortcuts

![Find a command, select a shortcut, then press the new combination.](Window-251.png)

Preview conflicts in overlapping contexts before saving. Offer replace, clear or cancel. Expose a keyboard-only restore action. These example bindings are proposals.

## 252 · Preferences

![Manage application defaults and keep document settings separate.](Window-252.png)

Distinguish user defaults from project overrides. List pending changes before dismissing. A failed save preserves the previous preferences and lets the user retry.

## 253 · New score

![1  Ensemble      /      2  Instruments      /      3  Score details](Window-253.png)

Keep the existing opening window. Start with an empty score or reviewed template. Reorder instruments and review transpositions before creation. Going back preserves title, meter and ensemble choices.

## 254 · Export

![Midnight Brass   /   Standard MIDI file](Window-254.png)

Preview channel sharing, missing mappings and ignored setup data before writing. Show only supported formats. Confirm before overwriting. Cancellation leaves the existing destination intact.

## 255 · Print

![Full score   /   Pages 1–2 of 8](Window-255.png)

Show page clipping and invalid ranges before opening the system print dialog. Preserve per-part layout settings. Cancelling the system dialog must leave the document untouched.

## 256 · Part management

![Choose which staves appear in the selected part.](Window-256.png)

Preview included staves and transpositions. Distinguish deleting a part layout from removing a player. Warn about lost layout overrides before changing membership.

## 257 · Engraving settings

![Trumpet 1   /   Layout preview](Window-257.png)

Show collisions that persist after spacing changes. Reflow the affected layout only. Reset restores inherited values. The study uses schematic rests without a shipping music font.

## 258 · Audio device

![Output configuration   /   Simulated device](Window-258.png)

Show buffer period separately from measured round-trip latency. Stop safely on device loss. A failed change keeps the last usable settings. Hardware choices depend on the audio library decision.

## 259 · Font management

![Document fonts   /   Synthetic test catalogue](Window-259.png)

List missing glyphs separately from missing families. Preview substitutions and line breaks without silently rewriting font records. Never bundle an unreviewed font. All names here are fictional.
