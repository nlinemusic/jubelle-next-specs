# Screened requirements: automatic and live condensing

**Screened by:** the coordinator (ENV-C), 1 Dec 2026.

**Sources:**
- "Jubelle Engine - Condensing Specification (18 Nov 2026)" [CS], approved by the owner on 18 Nov (D-E: "condensing approved");
- the owner's requirements (REQ §2);
- earlier decisions in other documents: groups configurable (D-E12); labels like "Tpt. 1.2" (D-E18).

Only behaviour, options, defaults and test obligations are kept. All engine data structures and references to legacy code were removed. Black-box observations of another product's (Dorico) published documentation are kept as observations.

## Goals (owner-approved)
1. In the full score, players of the same instrument (e.g. Flutes 1–2, Trumpets 1–4, Horns 1–4) share staves wherever the music stays readable. They get their own staves back (divisi) where it doesn't. This happens automatically.
2. **The music is never changed.** Each player's part stays complete. Condensing is a way of *showing* the music.
3. **Reversible at any level:** the whole score (on/off), a group, a passage, a system. Nothing is lost.
4. **Accepted engraving practice:**
   - a2 / a3;
   - "1." / "2.";
   - chords on one stem;
   - two voices;
   - player labels;
   - divisi staves;
   - staff labels that name the players present.
5. **Parts are never condensed.** A part shows its player in full.
6. **Fast enough to be live:** an edit re-condenses only what it touches. Targets: ≤ 2 ms added per edit; ≤ 10% added to a full layout of a 39-staff orchestral score.

The owner's REQ adds:
- intelligent handling of different rhythms, simultaneous notes, rests and divisi;
- automatic combine/separate decisions;
- appropriate labels;
- manual overrides;
- an **on/off control**. The owner's 1 Dec brief: "with appropriate controls and the ability to disable it".

## Current Jubelle (black-box)
- A **condensed copy** of a score can be made. It holds shared staves for **pairs** of woodwind or brass players (a2, chords, two voices, 1./2., separate, divisi per system; dynamics, slurs, ties and hairpins placed; labels; staff names). It works, per the owner's hands-on test.
- **Known limitations of the copy:**
  - it is a separate file;
  - manual changes are anchored by bar number, so they shift when bars are inserted;
  - ties and slurs across a change between shared and divisi systems are dropped.
- Live condensing in the full score: **not built**. It is the owner's final gate.

## Groups
- **Default groups:** maximal runs of **adjacent** players in score order, with the same instrument type, the same transposition and the same staff type, each with one staff. **Woodwind and brass only** by default. Strings, keyboards, voices and percussion are not condensed; string divisi is a separate later feature.
- **Size:** 2–4 players. A group of 3–4 uses up to ⌈players/2⌉ staves. Horn pairing by convention 1+3 / 2+4, with an option for 1+2 / 3+4.
- **Custom groups:** the user can split or regroup (e.g. Trumpet 1 alone, 2–4 together).
- **Transpositions** are never mixed, except in a concert-pitch layout with an option that is off by default.

## Phrases and textures
- **Phrase boundaries:**
  - rests in every player of the group of at least one beat, or a full bar of silence in any one player;
  - rehearsal marks, double barlines, key or meter changes, flow starts;
  - manual condensing changes;
  - system starts.
- **Textures, in order of preference:**

  | Texture | When | How it is shown |
  |---|---|---|
  | Tacet | nobody plays | rests (multimeasure rest if the whole system is tacet) |
  | Solo "1." / "2." | one player plays | that player's music, with a label |
  | Unison a2/a3 | identical pitches, rhythms, ties and articulations | one voice, "a2" label; differing dynamics prevent a2 |
  | Chords | identical rhythms, no crossing, span ≤ an octave (option), compatible articulations, slurs and tuplets | one voice, shared stems |
  | Two voices | one voice per player, at most two rhythms, no crossing (option), compatible clefs | upper player stems up, lower stems down |
  | Divisi | crossing, multiple voices in a player, more than two rhythms, incompatible tuplets, too wide a range, lyrics, dense independent markings, staff-specific clef changes | separate staves |

- For 3–4 players: the fewest staves such that every staff passes one of the textures.
- **Voices:** the upper player is in the upper voice for the whole phrase (no swapping mid-phrase).
- **Rests:** shared when they coincide. Ties and slurs follow their player's voice.
- **Smoothing:**
  - a phrase shorter than one bar takes its neighbour's texture if it fits;
  - a2 → chords → a2 within a bar becomes chords;
  - labels repeat only at texture changes and system starts.

  This avoids label noise, a side effect observed in another product's documentation.

## Markings
| Marking | Rule |
|---|---|
| Dynamics and hairpins | identical → one, below; different → each by its voice (upper above, lower below) |
| Articulations | per note; a2 needs identical articulations |
| Slurs | per voice; identical slurs in chord or unison texture are drawn once |
| Text and techniques | stay with their player; "mute" in one player → divisi or a label "1. mute" |
| Lyrics | prevent condensing |
| Ottava | per player; different → divisi |
| Cues | not condensed |

## Accidentals and spelling
- Accidentals are computed **for the shared staff**: two players share one accidental state per bar. So an extra courtesy or cancellation may be needed (e.g. F♯ in player 1, then F♮ in player 2). With courtesy rules on, the previous bar *of the shared staff* is considered.
- Each note keeps its own spelling; condensing never respells.

## Options (per layout, overridable per change)
| Option | Default |
|---|---|
| enabled | **off** for the full score (earlier decision); on by the user's choice |
| families | woodwind, brass |
| max chord span | octave |
| allow crossing | no |
| phrase rest threshold | 1 beat in all players, or 1 bar in one |
| minimum phrase length | 1 bar |
| unison label | "a2"/"a3" (option "unis.") |
| solo labels | "1."/"2." (option "Solo") |
| rests for the silent player | shown in two-voice texture; hidden in solo texture |
| horn pairing | 1+3 / 2+4 |
| staff label style | "Trumpet 1.2" / "Trumpets 1.2" / stacked numbers (owner preference: "Tpt. 1.2" style) |
| condense when the system is tacet | yes |

## Labels
- Player labels at texture changes: a2, 1., 2., "1. 2." (in two-voice texture only where not obvious). They are placed like any text, with collision avoidance.
- Staff labels per system list the players on that staff ("Tpt. 1.2", or "Tpt. 1" and "Tpt. 2" on divisi systems), following the long and short naming styles.

## Layout interaction
- The staff set is fixed per system, so a system shows the maximum staves any part of it needs.
- There is a bounded number of re-layout passes (default 3), then the last result is frozen. Layout must never loop.
- Ties, slurs and hairpins crossing between condensed and divisi systems are drawn as continuations (unlike the old copy).
- Page filling uses the real system heights; a group that is tacet across a whole system becomes one condensed staff with the rest.

## Editing
- **Selection:**
  - clicking a note on a condensed staff selects its real note;
  - for an a2 note, both players' notes are selected, and Tab cycles between them.
- **Edits always change the real music:**
  - an edit to an a2 note asks once per session whether to change both players or only the clicked one (default: both);
  - note input in the upper voice goes to the upper player, the lower voice to the lower player, and a solo phrase to the soloist.
- **Commands** (all undoable, none touching the music):
  - *Show players separately* (from here);
  - *Condense here*;
  - *Reset to automatic*.
- **Turning condensing off** shows every player separately at once; the settings are kept for later.
- **View › Show condensing** toggles the view without changing the setting.
- **Manual changes** are anchored to musical time, never to bar numbers, so inserting bars doesn't shift them.

## Parts, playback, export
- **Parts:** condensing off. A combined part (e.g. "Trumpets 1–2") is a layout with two players and condensing on.
- **Playback** is unaffected (it reads the players' music).
- **MusicXML and MIDI export:** the players' music.
- **PDF, print and video:** the layout as shown.

## Test obligations
1. **No note lost:** every player's notes are reachable from the condensed presentation, with the same time, pitch, duration and spelling.
2. **Reversibility:** on → off → on gives an identical presentation; the music data is unchanged by turning condensing on or off.
3. **Golden classification cases:** pairs, 3–4 players, smoothing, per-voice markings, shared-staff accidentals.
4. **Layout convergence:** bounded passes; deterministic.
5. **Edits:** random edit sequences give the same result incrementally as from scratch.
6. **Round trip:** settings and changes survive save and reload, and inserting or deleting bars before them.
7. **Visual review set** for the owner: big band, wind ensemble, classical orchestra, film score.

## Later (designed for, not first version)
- String divisi;
- condensing different instruments (e.g. Flute 3 / Piccolo);
- three or more voices on one staff.
