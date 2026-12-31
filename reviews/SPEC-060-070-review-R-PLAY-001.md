# Review R-PLAY-001 of SPEC-060, SPEC-070 and the first-sound plan (all v0.1 Draft)

| Field | Value |
|---|---|
| Documents | `specs/SPEC-060-performance-model-and-repeats.md`, `specs/SPEC-070-audio-engine-and-real-time-rules.md`, `architecture/FIRST-SOUND-PLAN.md`, each v0.1 |
| Reviewer | R-PLAY-001, fresh agent, ENV-A (`sessions/2026-12-31-R-PLAY-001-review.prompt.md`), not the author |
| Date | 31 Dec 2026 |
| Checked against | `CLEANROOM.md`; `DECISIONS.md` OD-919, OD-933 to OD-950; the parts of SPEC-001 v0.6, SPEC-002, SPEC-013, SPEC-064 v0.3, SPEC-077 v0.2, SPEC-900 and SPEC-901 that the documents cite or rest on. Beyond the prompt's list, only text the documents cite was looked up: SPEC-021-R-048, ARCH §4.1 and R-29, R-30, R-34, R-35, R-64; also the layout of an earlier review, and search hits in the registers. No web, source code, legacy or scan material |
| Result | **2 Blocker, 17 Major, 18 Minor.** All Blockers and Majors fixed in v0.2; 14 Minors fixed, 4 open. Status of all three: **Reviewed (agent)** |

## 1. Summary for the owner

The design is sound, and nothing has to be started again. Repeats, tempo, note timing and the audio rules fit your approved score model, and swing, jazz articulations, sound libraries and VST3 instruments have a proper place to connect.

I worked examples by hand and found faults that would have been heard, or would have cost time later. All are corrected in the text:

- **Drum charts with bar-repeat signs:** the repeated bars would have carried the same internal names as the first one, so notes could have been mixed up during playback.
- **"What you export is what you hear"** held only for the first playback after starting. Now every start is a clean start.
- **Unusual endings:** a To Coda at the start of a second ending, a repeat inside an ending and a missing ending number went wrong.
- **A crescendo into a sudden soft note** would have become softer instead of louder.
- **Tenuto with accent** would have been played too short.
- **Editing during playback:** changing the tempo or inserting a bar before the playing place had no defined result.

**One new question for you:** if the Coda has its own repeat sign, should Jubelle play that repeat after a D.S.? I recommend yes, as players do. The four questions already asked (switched-off endings, grace notes, the sound-card component, keeping the simple tones) stay open. None of them stops work on the WAV file.

## 2. Findings

Severity: **Blocker** and **Major** must be fixed before "Reviewed (agent)"; **Minor** should be fixed.

### Blocker

**B1. Attacks under a bar-repeat sign share one attack ID.** *SPEC-060-R-26, R-40, INV-05; SPEC-070-R-27.*
The ID was (note, occurrence of the note's bar, index). Bar 1 followed by three bars of one-bar repeat signs plays bar 1's notes four times, with that bar's occurrence still 1: four attacks with one ID. Note-offs, voice matching after an edit and starting phases all go by this ID. It was also not said whether dynamics follow the source bar or the covered bar.
*Direction:* put the played bar into the ID; state the rules for covered bars. **Disposition: fixed** (R-40, new R-66, T-37).

**B2. Live output equals the offline render only on a fresh engine.** *SPEC-070-R-58, R-13, R-19, R-47.*
An offline render starts with a new engine. Live playback inherits limiter recovery, unfinished ramps, delay lines and left-over frames from what was played before; conversely, connections of a new offline graph would count as "new" and fade in over 5 ms, while a graph already accepted live would not. T-02 compares fresh engines, so it could pass while the requirement fails.
*Direction:* define one initial state for every start. **Disposition: fixed** (new R-66; R-58 states its conditions, now including no feed miss; T-25). Locate and loop wrap are excluded, because effect tails carry over there.

### Major

**M1. A gap in ending numbers.** *SPEC-060-R-11, R-13.* Endings [1.] and [3.] gave n = 3. Pass 2 finds no ending and goes on, so pass 3 never happens; a D.C. waiting for "the last performed pass" is never taken. *Direction:* end at the first number no ending lists. **Fixed** (R-11, T-04).

**M2. Repeats inside an ending.** *SPEC-060-R-09, R-11.* SPEC-001-INV-035 and INV-036 allow `[2. |: C :| ]`. Under v0.1 the end repeat counted as ending 2's own, giving a third pass from the wrong start. *Direction:* one inner level, inside a volta only. **Fixed** (R-09, T-34).

**M3. A sign at the start of a second ending.** *SPEC-060-R-07, R-14.* Offset 0 was moved to "the end of the previous bar", the end of the first ending, which is not played after a D.C.; the To Coda was missed. R-14 also lacked R-13's wording for signs inside an ending. *Direction:* obey the sign on entering the bar. **Fixed** (R-07, R-14, T-35).

**M4. Landing inside an ending.** *SPEC-060-R-15.* Landing in ending 1 "on the last performed pass" (2) contradicted the ending's own number, and To Coda was not covered. **Fixed** (R-15, T-36).

**M5. Repeats first heard after a jump.** *SPEC-060-R-13.* Every section after a jump was played once, so a repeated vamp in the Coda was played once although never heard before. SPEC-001-R-093 ("repeats are not taken after D.C./D.S. unless indicated") can be read either way. *Direction:* skip only repeats of music already visited. **Fixed as the recommended default; owner question Q-60-03 open** (T-33).

**M6. No field for grace-note displacement.** *SPEC-060-R-05, R-35, R-41.* The delayed start of a main note is neither its nominal time nor SPEC-061's swing offset, and the shortened neighbour's end would be overwritten by S5. R-35 also read the sounding length, a result of the later stage S5. SPEC-061 would have forced a redesign. **Fixed** (grace shift, end limit, nominal duration; T-39).

**M7. Two times at one position.** *SPEC-060-R-23 to R-25.* At a fermata or pause the position has a time before and after the hold, and nothing said which one a start or an end uses. **Fixed** (R-25: arrival and departure).

**M8. A crescendo into a sudden soft dynamic.** *SPEC-060-R-52.* Example: mf, crescendo, then p at its end. The p was taken as the target, so the crescendo fell from 0 to −10 dB. *Direction:* use the next dynamic only in the hairpin's direction, as R-21 item 4 does for tempo. **Fixed** (T-38). SPEC-013-R-110 has the same weakness: passed on in C-60-07.

**M9. Tenuto with accent.** *SPEC-060-R-45, R-46.* "The shortest resolved length" chose the accent's "as unmarked" (5 % short) over tenuto's 100 %. **Fixed** (R-45).

**M10. A voice does not know its end.** *SPEC-060-R-57; SPEC-070-R-23, INV-04.* Voices must go on "to their known ends" when a block is missing, but the note-on carried no end. Pitch and loudness ramps had no start value, although each event must stand alone (R-58). **Fixed** (R-57).

**M11. The playing position after an edit that shifts time.** *SPEC-070-R-26, R-27, R-30.* The feeder was to map the position "first", but the audio thread moves on meanwhile, and every held note would seem to have a changed start and be released. **Fixed** (new R-67: the new block carries a time map; T-26).

**M12. Graph blocks with an unchanged document revision are refused.** *SPEC-070-R-12, R-35, R-49.* A changed plug-in latency "makes a new graph block", but without an edit its revision is not greater, so the audio thread would refuse it. **Fixed** (stamp of revision and build number, which keeps SPEC-077-R-18; T-28).

**M13. Two ways to round to a frame.** *SPEC-070-R-30, R-60; SPEC-060-R-18.* Counting from an origin between two frames can give another frame than converting the event's own time. Example at 48 kHz (14 700 units a frame), origin 7 000, event at 14 000: frame 1 − 0 = 1 by one way, and ⌊7 000 / 14 700 + ½⌋ = 0 by the other. At 384 kHz a frame is 1 837.5 units, so counting time in whole units drifts. **Fixed** (R-30, T-27).

**M14. The source interface could not take a plug-in.** *SPEC-070-R-24, R-36, R-37.* It had no audio inputs (SPEC-077-R-05 items 5, 5a) and no tempo or bar information. "The previous period" is not constant when callbacks vary, so latency could not be constant either. **Fixed** (places reserved now, empty until M11; fixed exchange blocks).

**M15. The shared event types would break the module rule.** *Plan FS-0, FS-5; SPEC-070-R-02.* `audio` may not include `perform` types, yet the tone generator was to be built on "the event types of SPEC-060-R-57". Several steps would also have edited the same `jubelle-cli` and build files. **Fixed** (types in `audio` or `core`; FS-0 makes one file per command and each step's directory).

**M16. Milestone A asked for a test only B can run.** *Plan §5.* T-02 needs the live transport of FS-8. T-05 (refusing an old graph block, [FS]) and SPEC-060-R-65 belonged to no step. **Fixed.**

**M17. The order in which voices are added.** *SPEC-070-R-07, R-39.* Sums of 32-bit floats depend on their order. Slots are allocated differently after earlier playback or an edit, so "sample for sample" could fail. **Fixed** (order of note-ons; T-25).

### Minor

| # | Requirement | Finding and direction | Disposition |
|---|---|---|---|
| m1 | 060-R-18, R-19 | Overflow: at 192 kHz, t × r leaves 64 bits after about 19 hours; R-19's products leave it at once | Fixed: said in R-19 |
| m2 | 060-R-20 | A power exponent of 0 or less gives no ordinary curve | Fixed: p > 0 |
| m3 | 060-R-23, R-24 | How the event's duration is measured during a ritardando; whether "pause after" and a caesura at one place add up | Fixed |
| m4 | 060-R-53 | "Bends by more than 25 mB" named no reference line; holds had no points | Fixed |
| m5 | 060-R-54 | Rounding, values below −30 dB and velocity deltas (SPEC-001-R-135) undefined | Fixed |
| m6 | 060-R-61 | Missed long notes sounding into a changed span, and an earlier ritardando or hairpin whose target changes | Fixed |
| m7 | 060-R-52 | A dynamic **inside** a hairpin is not covered | **Open**, SPEC-063 |
| m8 | 060-R-21, PP5 | A ritardando written just before the Coda sign leaves its slow tempo in force at the Coda, unless a tempo mark stands there. Consistent, but perhaps not what the player expects | **Open**, `[confirm]` by listening |
| m9 | 070-R-31 | The 1 s limit could cut a grace group of 12 or more notes | Fixed |
| m10 | 070-R-32, R-39, R-44 | Percussion both obeyed and ignored note-off; a voice swelling from silence would have been ended at once; normal releases are longer than the 60 ms fade at stop | Fixed |
| m11 | 070-R-35 | The trim depended on the range, so one flow alone would sound louder and separate stems would not add up | Fixed: whole score |
| m12 | 070-R-42, R-44 | Envelope shape, release time and percussion level undefined | Fixed, `[confirm]` by listening |
| m13 | 070-R-46, R-47, R-60, P-02 | 5 ms is not a whole number of frames at 44.1 kHz; rounding above the ceiling; the end cut off by the latency; start target left out the limiter's delay | Fixed |
| m14 | 070-INV-02, INV-06, R-04 | Block swaps missing from the inputs; the graph block does stay in use when stopped; callback time also depends on events | Fixed |
| m15 | 070 T-14, T-16 | "Nothing above 0.45 × rate" fails for any envelope; "clearly below" cannot be tested | Fixed |
| m16 | Plan §3 | The diagram lacked FS-0 | Fixed |
| m17 | 070-R-13 item 2 | Holding a removed connection's last sample and fading it is one valid way; whether it is inaudible on loud low notes needs listening | **Open**, M10 |
| m18 | 070-P-06, P-07 | 0.1 % of a core for each voice allows 10 × real time only up to about 100 voices, which ORCH-40×300 may pass | **Open**, C-70-04, by measurement |

## 3. What was checked and found right
- **Units:** the least common multiple of the six rates is 28 224 000; × 25 = 705 600 000; one unit is 1.417 ns; the range is about 414 years.
- **Tempo:** the ritardando 120 → 60 over one bar takes 4 ln 2 = 2.772589 s; the midpoint steps fall 0.0000305 s short, giving 2.772558 s. T-10's times are right.
- **Repeats:** T-01 to T-03, T-05 and T-06 worked by hand agree, also under v0.2.
- **Pitch and tuplets:** a B♭ trumpet's written D5 sounds C5, key 72; two-note tremolos and nested tuplets follow from SPEC-001-R-036 without a second calculation.
- **Budgets:** SPEC-060-P-02 (50 + 5 + 5 = 60 ms) and P-04 (20 + 5 + 10 + 15 = 50 ms) agree with SPEC-900.
- **Real-time safety:** copying into voices at note-on fits SPEC-002-R-183; no wait or allocation is needed on the audio thread. The graph swap obeys SPEC-077-R-19: no processed quantum has two topologies.
- **SPEC-064:** order, phases, separate accent and time anchors are kept, so profiles add a mapping and change no stage.

## 4. Left open
- **Owner:** Q-60-01, Q-60-02, **Q-60-03 (new)**, Q-70-01, Q-70-02, Q-FS-01. The text works with the recommended answer in each case. Q-60-01 departs from the literal words of SPEC-001-R-090 ("goes straight on") for repeats with endings, so SPEC-001 needs a note when it is answered.
- **Other specifications:** all `[confirm]` items; m7, m8, m17 and m18 above; SPEC-077 and SPEC-002 to record the answers listed in C-70-06.
- **Status:** no Blocker or Major is open, so all three are **Reviewed (agent)**. The fixes were written by this reviewer and have not been reviewed by anyone else. New or largely new, and worth a check by the implementer's reviewer: SPEC-060-R-66; SPEC-070-R-66 and R-67.
