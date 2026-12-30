# Jubelle · Score and Mixer

Design proposal for owner and coordinator review. No implementation or change to approved requirements.

An arranger working on Trumpet 1 in bar 18 should be able to adjust the brass sound, hear the result and return to the same passage without finding it again. The two views share one transport and one rehearsal strip. They keep separate editing selections.

## Score · shape a phrase

![Trumpet 1 at bar 18 with the selection inspector open](Jubelle-Score.png)

Select bar 18 on Trumpet 1. The right panel names the staff and bar before offering edits. A magenta outline marks the passage without changing the printed ink. With a range selected, Accent applies to eligible attacks in that range only. Show a mixed state when some attacks already carry accents. One action applies the mark to all eligible attacks, and one undo restores the exact previous pattern. Slur requires two eligible endpoints. Explain unavailable actions on focus.

The lower shelf holds duration, rest and accidental choices. Keep the active duration visible when the inspector closes. Concert pitch changes the displayed spelling and staff view while preserving sounding pitch. “From score” follows written playback instructions. Any playback override gets a visible label and a reset action. No playback setting inserts hidden notes.

## Mixer · audition the same passage

![Brass send chooser with the Hall return path and Plate alternative](Jubelle-Mixer.png)

On the first switch, bring the channel associated with the selected staff into view. Selecting the Brass bus then changes only the mixer inspector. Keep the master accessible while scrolling strips. Provide numeric entry for pan and gain, a unity reset and separate accessible names for mute and solo. A return to Score restores the selection, zoom and scroll position. Switching views never starts or stops playback.

In this example Hall already feeds Brass. The user inspects the unavailable Hall destination and then selects Plate. Keep the explanation visible until the choice is confirmed or dismissed.

- Show the proposed Brass → Hall connection in magenta and the existing Hall → Brass path in a neutral color. Also label the proposed connection in text for nonvisual access.
- Hall remains readable and inspectable, but cannot be applied. A mute or a send level of minus infinity does not make it safe.
- “Choose Plate” confirms only the selected destination after validation against current routing. If the route has changed, refresh the reason and keep the chooser open. Never substitute a destination automatically or audition an unsafe change.
- Cancel or Escape returns focus to Add send. A rejected or cancelled choice changes no audio, routing or undo history. One successful change creates one undo step.

Follow the screened feedback-prevention proposal and OD-937 for routing policy. The example shows one possible path, not a restriction to two-channel loops.

## Shared layout and accessibility

| Element | Proposed behavior |
| --- | --- |
| Header | Keep document, active view, play state and tempo in consistent positions. Use an underline and selected state for the active view. |
| Rehearsal strip | Build labels from actual rehearsal marks. Show bar ranges on focus and disambiguate duplicate letters. With no marks, use bar numbers. Navigation reveals the section without changing the edit selection or seeking playback. A separate play action starts there. |
| Right inspector | Aim for 300 logical pixels in Score and 400 in Mixer. At narrow widths collapse to a named drawer before reducing music legibility or fader precision. Keep an open routing decision accessible on resize. |
| Keyboard | Tab between regions, arrow through peer controls, Enter to confirm and Escape to dismiss. Restore focus to the invoking control. Announce instrument, bar, control value, disabled reason and route path as applicable. |
| Output | Selection borders, playhead, warning cards and inspector labels stay out of printed scores and exports. |

Use charcoal **#25252B** for the shell, magenta **#E600A9** for current actions and purple **#A855F7** for secondary context. Reserve meter and warning colors for level and safety information. Pair color with text, shape or state. Use a light outer focus ring on dark surfaces and dark ink on paper. Maintain 4.5:1 contrast for normal text and 3:1 for controls and focus indicators. Prefer white text on charcoal with a magenta edge where a solid fill would miss contrast.

## Review walkthrough

1. Select an accented and an unaccented attack together. Apply Accent and undo. Verify the original two states and selection return.
2. Play from B, switch to Mixer, inspect Brass and return. Verify uninterrupted playback, the same score viewport and the same selected staff and bar.
3. With Hall feeding Brass, try the reverse send by keyboard. Verify the full explanation is announced. Cancel and verify the previous mix remains unchanged.
4. Select Plate, then change its return to Brass before confirmation. Verify the stale choice cannot be applied.
5. Repeat with a narrow window, 200% text scaling and color cues removed. Every action and warning must remain reachable and identifiable.

## Provenance and limits

Original Astra/GPT proposal for N Line Music, 30 December 2026. Based on the owner's palette and workflow brief and the earlier Jubelle feedback-guard proposal. Two AI-generated visual studies were created from text descriptions without competitor reference screens or imported icons. The illustrative notation, meter readings and logo variations are placeholders. Use a single approved mark in both views, a dot for staccato and a separate control for slurs. The written requirements govern these details. No score examples, font files or production assets are supplied for reuse.
