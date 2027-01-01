# Play on selected repeat passes

PLY-184 · Owner clarification, 1 January 2027 · Proposed playback extension

**The setting controls what the listener hears during playback.** A printed
label is optional. Hiding it must never change the audio. “2x only” means
sound on the second pass alone, even if the section is played three times.

Select one or more instruments over a passage and choose **Play on passes**.
Show a checkbox for each numbered pass of the repeat and an Every pass
option. Allow any nonempty combination. Count the initial traversal as pass 1.
The repeat signs determine how many times the ensemble plays the section.
Changing one part's choices must never change the repeat order or timing.

## Listening test for three total plays

Apply all these choices simultaneously and verify the audible result.

| Instrument | Selected passes | First | Second | Third |
|---|---|---|---|---|
| Alto sax | 1 | Hear | Silent | Silent |
| Trumpets | 2 | Silent | Hear | Silent |
| Trombones | 3 | Silent | Silent | Hear |
| Guitar | 1 and 3 | Hear | Silent | Hear |
| Bass and drums | Every pass | Hear | Hear | Hear |

## Proposed behavior

- Extend SPEC-001 to store the selected pass numbers, instrument IDs, written
  range [start, end) and stable repeat identity. Preserve through undo, redo,
  save and reopen. Every pass clears the restriction.
- Extend SPEC-060 R-26 to check the repeat's local pass against this set
  before creating attacks and resolving ties. Keep existing playback-skip
  flags and ending eligibility. Never mute a shared mixer channel or plug-in.
  Use the same decisions in live playback, audio rendering and future MIDI export.
- Ask which repeat governs a nested passage. Reject ranges outside that
  repeat. If the repeat is deleted, flag the orphaned rule for removal or
  reassignment. Never silently attach it to a different repeat.
- Show mixed selections explicitly during multi-instrument editing. Every
  pass follows count changes. Explicit choices stay fixed. Flag unreachable
  choices after a count reduction and retain them for later editing.
- Proposed default for review with repeats disabled: use the pass represented
  by the chosen ending, or pass one without endings.

## Additional playback acceptance cases

| Setup | Expected result |
|---|---|
| Three plays, test all seven nonempty subsets | Hear exactly the checked passes |
| Four plays, choose 2 and 4 | Hear only the second and fourth |
| No passes checked | Prevent applying an empty selection |
| Trumpet 2 alone restricted on a shared plug-in | Other trumpets sound normally |
| Range begins on beat 2 and ends on beat 4 | Beats 1 and 4 unaffected |
| Inner repeat runs twice on each outer pass | Inner second-pass rule sounds once per outer pass |
| Jump revisits a bar without advancing local pass | Visit count alone never enables the part |
| Tie crosses from suppressed to eligible notes | First eligible note attacks, no orphan release |
| Unmarked voice sustains through suppressed entrance | No interruption or extra release |
| Seek into pass two | Same eligibility as uninterrupted playback |
| Reduce three plays to two with 3 only selected | Warn, stay silent, restore when count increases |
| Repeats off with second ending selected | Under proposed default, common bars use pass 2 |
| Hide optional marking, save and reopen | Identical audio choices |
| Clear and undo | Every pass, then the original set |

This proposal does not modify approved specifications or certify implementation.
