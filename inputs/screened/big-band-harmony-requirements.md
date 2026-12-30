# Screened requirements: Big Band Harmony and Orchestration System

**Screened by:** the coordinator (ENV-C), 1 Dec 2026, from two documents in the owner's project:
- "Big Band Harmony and Orchestration System (proposal for approval, 18 Nov 2026)" [BBH-P];
- "… (implemented, 18 Nov 2026)" [BBH-I], which records the owner's decisions.

**Kept:**
- the owner's requirements and decisions;
- arranging **techniques**, restated in our own words from the owner-supplied lesson transcripts. The source is the Pandemonium Big Band lessons by Elliot Deutsch, 8 lessons; see LR-15. The lesson text itself is not reproduced.
- the user-visible workflow.

**Dropped:** every reference to how the legacy code did it, its parsers, paths, and tests on its engine.

`[S]` = stated in the lessons. `[S-ex]` = made precise from a lesson example. `[C]` = conventional practice, not in the lessons.

## 1. Owner's requirements and decisions
- **Workflow** (owner's feature description, 17 Nov) [OR §16]:
  - select a melody → choose instruments or sections → choose a technique → set options → preview and listen → apply as ordinary, editable notes;
  - the melody is untouched;
  - regenerate one passage without changing the rest.
- **Ensembles** [OR §16]:
  - trumpets 1–4, trombones 1–4 (lead and bass roles), altos 1–2, tenors 1–2, bari;
  - any combination up to full band;
  - instruments can be left out, doubled, given roles, or left on their own material.
- **Non-AI:** deterministic, rule-based, offline (owner's 1 Dec brief §4; OR §16).
- **Never silently overwrites** existing material [OR §16]. The owner's description asked for replace / keep / write elsewhere. The built version offered "Leave alone" or "Replace" only; "write into another staff" is still missing [BBH-I].
- **Compare approaches** by ear: closed vs Drop 2, Drop 2 vs Drop 2 and 4, chord treatments, section combinations. Keep up to four versions [OR §16, BBH-I].
- **Score integration:** transposing instruments, clefs, undo and redo, save and reopen, parts [OR §16].
- **Testing material:** ballad, medium and fast swing, fast figures, sustained melodies, chromatic passages, non-chord tones, extended harmony, each section and full band, every method, with and without chord symbols, with existing parts. **The owner's listening decides musical quality** [OR §16].
- **Owner decisions** recorded with the implementation [BBH-I]:
  1. Proposal approved.
  2. Optional extras **off** in the first version: chord suggestion when there are no symbols; voice-leading tie-break; trombone-led closed voicing. (The proposal had recommended including suggestion, the tie-break and trombone-led; the owner's decisions left them off.) `[confirm]` whether they come later.
  3. **Speed thresholds:**
     - under 0.2 s per note counts as fast, and fast lines get unison, octave unison or at most closed;
     - spread voicings need most notes longer than 0.4 s;
     - "short notes" for the baritone are under 0.3 s.
  4. **Chord symbols written** on the piano staff, else guitar, else the top staff.
  5. **Alterations on a resolving V: on by default**, with ♭9♯5 preferred where the melody allows.

  Also: the half-step slide (tritone substitution) is **off** by default, and altos filling high trumpet triads are **off** by default.
- **Default controls** [BBH-I]:

  | Section | Choices | Default |
  |---|---|---|
  | Trumpets | automatic (closed, or trumpet triads above concert A5), closed, trumpet triads, unison, leave out | automatic |
  | Trombones | octave below the trumpets, unison, leave out | octave below |
  | Saxophones | full band (double the trombones, baritone on roots), unison, octave unison 4/1, octave unison 2/3, two-part, closed, Drop 2, Drop 2 and 4, four-part Drop 2, Drop 2 with baritone roots, leave out | full band |
  | Passing notes | choose per note, chromatic planing, diatonic, diminished | choose per note |

  A staff that already has notes: leave it alone (default) or replace it.
- **Explanations instead of silent behaviour** [BBH-I]:
  - no baritone, so the bass trombone takes the roots;
  - fewer than four trumpets;
  - a missing section;
  - triads chosen for a low lead;
  - four-part Drop 2 leaves tenor 2 free;
  - alto fill needs the full-band choice;
  - the melody staff is itself trumpet 1;
  - chords, grace notes or other voices in the melody;
  - N.C. or unreadable chord symbols (that passage stays in unison).

  After preview, a report lists: notes written, the treatment of each passing note, chord symbols changed, staves left alone, anything out of range (with the bar), unison bars, and any step that no spelling can make read correctly.
- **Markings** copied from the melody: ties, tuplets, articulations, slurs, dynamics, hairpins, breaths. Not copied: lyrics, chord symbols, other text, fingering, ottavas, grace notes [BBH-I].
- **Never changed:** the melody, the rhythm section, staves the user chose to leave alone [BBH-I].
- **A Proofread check** from the spelling lesson: "looks like a third but sounds like a second", and the reverse [BBH-P, BBH-I].
- **Later candidates** (owner's description said "research and assess") [BBH-P §3]: Drop 3, spread five-part brass, upper-structure triads, quartal voicings, clusters.
- **Placement:** Tools › Arranging › Harmonise melody…, beside the chord identifier and linked passages, with a Learning Center guide [BBH-I].

## 2. Arranging techniques to support (restated)
### 2.1 Chord families [S]
- Three families: major, minor and dominant. Colours can be swapped within a family:
  - major: 6, 6/9, maj7, maj9, maj13;
  - minor: m, m6, m7, m9, m11 (the 9 is often omitted in m11);
  - dominant: 7, 9, 13.
- Swapping colours lets a closed voicing fit within an octave.
- Alterations are a deliberate, separate choice, not a free colour swap.

### 2.2 Four-voice closed voicing [S]
Voiced downward from the lead:
- at least a minor third between the lead and the second voice;
- omit the root, unless the melody is on the 3rd (then the second voice takes the root);
- a melody on the root gets the 6th or 13th beneath;
- all four voices within an octave;
- classical parallel-fifth and parallel-octave rules don't apply.

When a fourth voice won't fit without doubling the melody, use another colour of the same family [S-ex] (e.g. a D melody over Dm7 voiced D–A–G–F, or momentarily as Dm6). Diminished-seventh chords are stacked in minor thirds.

### 2.3 Full-band closed ("ensemble soli") [S]
- Trumpets 1–4 take the closed voicing; trombones 1–4 double it an octave lower.
- Altos 1–2 and tenors 1–2 play the trombone notes in the same octave (an octave away where out of reach).
- The baritone plays mostly roots; on short notes it may take other chord tones. With no baritone, the bass trombone takes the roots.
- Suitable for a shout chorus while the lead trumpet is at or below about concert A at the top of the treble staff (trombone 1 then at or below the A at the top of the bass staff).

### 2.4 Reduced textures and counter-melody [S]
- Brass only, or trumpets plus saxes only, with the same closed parts, so players can rest or a section is free for a counter-line.
- In counterpoint, harmonise at most one line; the others are in unison or octave unison.
- Examples: trombones in unison; altos and tenors in unison with the baritone on roots with the brass; saxes in octave unison with the baritone an octave below.

### 2.5 Non-chord tones: three tools, chosen per note [S]
Harmonise all chord tones first. Then, for each remaining note:
1. **Diminished passing chord:** stack minor thirds down from the melody note. Simple, but typical of early swing, so don't overuse it.
2. **Diatonic passing chord:**
   - on a major chord: usually its V7 (sometimes ii, IV or vi);
   - on a minor chord: its V7;
   - on a dominant chord: its ii.
   - If the note fits neither, offer the other tools.
3. **Chromatic planing:** when a non-chord tone moves by half step to a chord tone, voice the target first, then move every voice the same half step in the lead's direction.

Analysis hints: chord tones fall on strong beats, and phrases end on chord tones. When the tools tie, the default order is planing for a chromatic approach, diatonic otherwise, diminished as a fallback [proposal, owner-approved].

### 2.6 Shout chorus, ranges, trumpet triads [S]
- **Trumpet:** altissimo is always loud; a professional lead reaches about concert F, a sixth above the concert-A threshold.
- **Lead trombone:** strong from about B♭ or C at the top of the bass staff up to the C above; usually stop at A; higher only for a specific player.
- **Saxes:** with alto 1 in the treble staff and closed voicing down to the baritone an octave below, every sax is comfortable.
- **Trumpet triads (lead above about concert A5):**
  - trumpets 1 and 4 in octaves;
  - trumpet 2 a chord tone at least a minor third under the lead;
  - trumpet 3 the chord tone nearest the midpoint [S-ex, owner-approved];
  - trombone 1 in its own strong range (B♭3–A4), below trumpet 4, with the others closed under it.
- When the trumpets are very high, the altos may fill the middle (default off). Keep the lower voices close.
- Going beyond the limits is the arranger's choice, worth it only for a big musical payoff.

### 2.7 Alterations on V [S]
- ♯5, ♭5, ♯9 and ♭9 add tension before I.
- The melody decides which are allowed, keeping at least a minor third under the lead:
  - no ♯9 under a melody on the 3rd;
  - no ♭5 under a melody on ♯5;
  - (as built: no altered 5th under a melody on the 5th or 13th) `[confirm]`.
- Simultaneous counterpoint must not clash with the spelling.
- Place the ♯9 above the 3rd (♯9 in the trumpets, 3rd in the trombones or saxes).
- ♭9 only without the root, or never below a present root.
- ♯5 and ♭5 in any octave.
- Default preference ♭9 with ♯5. An alternative to alterations is V9sus.
- Update every copy of the chord symbol.

### 2.8 Tritone substitution ("half-step slide") [S]
- In ii–V–I, replace V with the dominant a tritone away (e.g. Dm7–D♭7–C).
- Mainly a rhythm-section and solo device. In ensemble passages the rhythm-part symbols must state exactly what the horns play; optional, off by default.

### 2.9 Saxophone section: nine voicings, from tight to spread [S]

| Voicing | How it's built |
|---|---|
| Unison | all five saxes; the baritone drops out when the line is too high for it |
| Octave unison 4/1 | altos and tenors in unison, baritone an octave below |
| Octave unison 2/3 | altos above; tenors and baritone an octave below |
| Two-part | altos on the melody; tenors and baritone on a second line, mostly in 3rds or 6ths, same rhythm (some freedom at cadences) |
| Closed | alto 1 melody; baritone the melody an octave below; the others between |
| Drop 2 | from closed, the 2nd voice dropped an octave; tenor 2 takes the melody an octave below; often a 4th or 5th gap below the lead |
| Drop 2 and 4 | slow music only; tenor 1 doubles the melody an octave below; the others spread a 5th or 6th apart |
| Four-part Drop 2 | when one sax is busy elsewhere; Drop 2 on the other four without the doubled melody |
| Drop 2 with baritone roots | Drop 2 in altos and tenors, baritone mostly on roots |

The faster the line, the tighter the voicing: see the speed thresholds in §1. Choose the section's octave phrase by phrase, to avoid octave jumps inside a line [BBH-I].

### 2.10 Spelling the generated parts [S]
- Use the fewest symbols and respect the key signature.
- Descending chromatic lines take flats, even in sharp keys.
- Avoid B♯, C♭, E♯ and F♭; respell a whole phrase if needed (e.g. an A♭ major arpeggio rather than G♯ with B♯).
- **Intervals must look the way they sound.**
- Spell per player, as written for that player.

Spelling priority as built (owner-accepted):
1. the fewest steps that look wrong;
2. the fewest B♯, C♭, E♯ and F♭;
3. the chord's own spelling.

No double accidentals. Report any steps that can't be spelled to read correctly.

### 2.11 Chords [owner decisions]
- Read the chord symbols where they exist.
- Where there are none, name the chord the rhythm section plays, using the built-in chord identifier. Horns and melody are not counted.
- Never alter or substitute identified chords, and never invent symbols.
- No guessing for polychords, N.C. or unreadable symbols: unison there, with an explanation.
- Chord **suggestion** is a later option (off).
