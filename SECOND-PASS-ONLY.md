# Play 2x only

PLY-184 · Owner request, 1 January 2027 · Proposed specification extension

Select the trumpet parts in bars 9–12 of a repeated passage and choose
**Play on → 2nd pass only**. The rhythm section plays both times. The
trumpets rest the first time and play the written notes the second time.
The marking does not add a repeat or change the length of the performance.

## Proposed behavior

- Offer **Every pass** to clear the restriction. Show **2x only** above
  the affected passage in the score and extracted parts, with an option
  to hide the instruction without changing playback.
- Bind the rule to the selected instruments, a start-inclusive and
  end-exclusive written range, and the enclosing repeat's stable identity.
  Prompt for the repeat when nested sections make the choice ambiguous.
  Reject a passage outside the chosen repeat.
- Extend SPEC-001 to retain the rule through save, reopen, undo and redo.
  A deleted repeat must leave a visible diagnostic and a way to clear or
  reassign the rule. Never silently attach it to a different repeat.
- Extend SPEC-060 R-26 to filter the selected instruments' sounding events
  by the chosen repeat's local pass number before tie and attack generation.
  Preserve S1 visit order and S2 timing. Do not mute a whole mixer channel.
  Apply consistently to playback, rendered audio and future MIDI export.
  Leave existing playback-skip flags and ending eligibility intact.
- Proposed default for review when repeats are disabled: use the pass
  represented by the selected ending. Without endings use pass one.
  Confirm this default and the printed marking before integration.

## Acceptance cases

| Setup | Expected result |
|---|---|
| Trumpets 1–4 marked, bass unmarked, two passes | Bass twice, trumpets on pass two only |
| Three passes | Marked passage silent on one and three |
| Only trumpet 2 marked, shared plug-in | Other parts keep sounding on both passes |
| Range begins on beat 2 and ends on beat 4 | Beats 1 and 4 unaffected on pass one |
| Inner repeat runs twice on each outer pass | Inner rule plays on each inner second pass |
| Jump revisits a bar without advancing the repeat pass | Bar occurrence two alone never enables the passage |
| Tie crosses from suppressed into eligible notes | First eligible note attacks, no orphan release |
| Unmarked part sustains through suppressed entrance | No interruption or extra release |
| Playback starts inside pass two | Same eligibility as uninterrupted playback |
| Repeats off, second ending selected | Marked common bars sound once under proposed default |
| Clear, undo, save and reopen | Rule and affected instruments match the saved state |

This proposal does not modify approved specifications or certify implementation.
