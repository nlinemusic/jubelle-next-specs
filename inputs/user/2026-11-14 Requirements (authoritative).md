<!-- Source: owner's claude.ai project document "claude/Jubelle - Requirements (authoritative, 14 Nov 2026).md" (created 2026-11-14), copied verbatim by the coordinator on 2026-12-01, except that two example folder trees, which the source had broken into numbered fragments, are shown as single code blocks with the same lines. Owner-authored requirements. Note: its statements about integrating into the existing MuseScore application describe the legacy product; for Jubelle Next they are superseded by the owner's 1 Dec 2026 brief (independent application), but the functional requirements stand. -->

## Performance, stability, and reliability

- Improve overall application responsiveness and performance.
- Faster score loading, saving, editing, engraving, scrolling, and playback.
- Better handling of large, complex scores with many instruments and measures.
- Reduce unnecessary engraving recalculations.
- Improve memory management and background processing.
- Fix existing crashes, freezes, and performance problems.
- Ensure saving never corrupts the last valid version of a score.

## 2. Advanced notation and engraving

### Automatic condensing

- Automatically combine compatible instrumental parts onto shared staves.
- Intelligently handle different rhythms, simultaneous notes, rests, and divisi.
- Automatically determine when parts should be combined or separated.
- Display appropriate instrument labels.
- Allow manual overrides when automatic condensing produces undesirable results.

\
**Custom engraving controls**

- More detailed control over note spacing and measure spacing.
- More control over positioning of notation elements.
- Improved collision avoidance.
- Custom rules for beams, ties, slurs, articulations, dynamics, and other markings.
- Save and reuse engraving presets.

\
**Automatic courtesy accidentals**

- Automatically determine when courtesy accidentals should appear.
- Customizable rules for when accidentals are displayed.
- Automatically update courtesy accidentals when notes are edited.
- Option to enable or disable the behavior.
- Integrate the functionality directly into the notation engine rather than relying on a separate plugin.

\
**Built-in chord identification**

- Incorporate chord identification directly into the application.
- No separate plugin installation or management required.
- Recognize standard, extended, altered, and complex jazz chords.
- Improve chord naming accuracy.
- Support customizable chord-symbol conventions.
- Recognize inversions and enharmonic spellings.
- Make the feature accessible through the normal notation workflow.

\
**Advanced articulation playback**

- Adjustable staccato playback duration.
- Adjustable rooftop accent playback duration.
- Adjustable accent intensity.
- Custom playback behavior for individual articulations.
- Instrument-specific articulation playback settings.
- Adjustable falls and glissando playback, including duration, speed, and execution.
- Jazz turns should perform an actual musical ornament during playback.
- Playback behavior should respond appropriately to tempo and note duration.
- Changes to playback behavior must not alter the written notation or visual appearance.



\
**Advanced swing and rhythmic feel engine**

The intended direction is:

- A sophisticated swing playback system.
- Different swing feels and rhythmic interpretations.
- Playback-only processing, leaving written notation unchanged.
- Appropriate handling of different tempos and musical contexts.
- A dedicated Basie Swing option.

We'll research Dorico's actual swing controls and behavior before finalizing this section. I won't lock in the previous 2.5:1–3:1 proposal as the specification.



### Automatic swing marking

- Automatically display a swing indication when swing is enabled.
- Option to display traditional eighth-note equals triplet notation.
- Options for text only, text plus rhythmic equation, or a custom description.
- The marking should communicate the playback feel without changing written notation.

All swing processing should affect playback only. The actual written eighth notes should remain unchanged.

## 5. Repeat and playback controls

- Individual playback repeat toggles for repeated sections.
- Ability to disable playback repeats without removing repeat markings from the printed score.
- Independent control over whether specific repeated sections are played again.

\
**6. Advanced audio export**

### Custom drum-component stem export

MuseScore already supports exporting individual instrument parts. This feature expands that capability by allowing individual components within a single drum-kit part to be exported separately.

Individual components should include:

- Kick
- Snare
- Closed hi-hat
- Open hi-hat
- Hi-hat pedal
- High tom
- Mid tom
- Floor tom
- Ride cymbal
- Crash cymbals
- Tambourine
- Other percussion components where supported.

### Custom stem grouping

- Export individual drum components.
- Combine multiple components into custom export groups.
- Create, rename, and delete groups.
- Move components between groups.
- Save reusable grouping presets.
- Export individual components and grouped components together.

Example export:

| **Exported file** | **Contents**                    |
| ----------------- | ------------------------------- |
| Kick.wav          | Kick drum                       |
| Snare.wav         | Snare drum                      |
| Toms.wav          | All toms                        |
| Cymbals.wav       | Ride and crash cymbals          |
| Percussion.wav    | Tambourine and other percussion |

**Native score-video export**

- Video export must be built directly into the application.
- Accessible through the application's normal menus.
- No separate plugin installation.
- No external video application required for normal exporting.
- Render static score pages synchronized with playback.
- Select page ranges and customize page sequences.
- Handle repeats, D.C., D.S., Coda, and To Coda.
- Customize resolution, frame rate, and audio quality.
- Render in the background.

* \

\
**Composition Timeline and Rehearsal Markers**

Create an integrated composition timeline directly within the application's main interface, inspired by the marker timeline in Pro Tools.

### Timeline appearance and functionality

- Display a horizontal timeline within the main application interface.
- Allow the timeline to be toggled on and off whenever desired.
- The timeline should not require opening a separate window.
- Allow the user to resize the timeline area.
- Display the overall structure and progression of the composition.
- Show measure numbers and marker positions.
- Include a playback playhead that moves in synchronization with the music.

### Rehearsal mark integration

- Automatically use the rehearsal marks entered in the score as timeline markers.
- Each marker must correspond to the exact position of its rehearsal mark in the notation.
- Display the rehearsal mark's name or letter on the timeline.
- Clicking a rehearsal-mark marker must automatically navigate the score to the exact corresponding location.
- The score view should scroll to bring that location into view and make it easy to identify.
- Allow playback to begin from the selected marker.
- Selecting a rehearsal mark in the score should highlight its corresponding timeline marker.
- Adding, deleting, renaming, or moving rehearsal marks in the score should automatically update the timeline.
- Markers must remain correctly positioned when measures are inserted, deleted, or rearranged.

### Custom timeline markers

- Allow users to create additional markers directly on the timeline without adding rehearsal marks to the printed score.
- Keep custom markers separate from actual notation rehearsal marks.
- Allow users to name, rename, move, and delete custom markers.
- Allow users to position custom markers at specific measures or musical locations.
- Clicking a custom marker must automatically navigate the score to its exact corresponding location.
- The score view should scroll to bring the selected location into view.
- Allow playback to begin from a custom marker.
- Custom markers must never appear in the printed score or exported sheet music.
- Visually distinguish custom markers from notation rehearsal marks.
- Preserve custom markers when saving and reopening a project.

### Navigation and customization

- Allow zooming in and out of the timeline.
- Make it easy to navigate between different sections of long compositions.
- Clearly distinguish different sections using rehearsal marks and custom markers.
- Keep the timeline synchronized with score editing and playback.





# Project Organization, Templates, and New Score Setup

## 1. Main Project Folder

The software should automatically create a main project folder on the user's Desktop during initial setup.

The folder should be named after the software, followed by "Projects."

For example:

```
[Software Name] Projects
```

The user should not have to manually create this folder or select a location every time they make a new score.

- The default location should be the Desktop.
- The user should be able to change the main project folder's location through the software's settings.
- The software should remember the selected location.
- The folder should be accessible directly through the software's project library.

## 2. Project Categories

Inside the main project folder, projects should be organized into categories.

Example (as written in the source, reformatted as one tree):

```
Stavelle Projects
│
├── Big Band - Jazz Band
├── Concert Band
├── Orchestra
├── Small Ensembles
└── Other
```

These are examples, not a fixed list. The user should be able to create additional categories as needed.

Category management should be built directly into the software.

Users should be able to:

- Create new categories.
- Rename existing categories.
- Delete categories.
- Organize and rearrange categories.
- Move projects between categories.

The user should not have to open File Explorer or Finder to organize their project categories.

## 3. Individual Project Folders

Whenever a new score is created, the software should automatically create a project folder inside the selected category.

The project folder should use the composition's name.

For example (as written in the source, reformatted as one tree):

```
[Software Name] Projects
│
└── Big Band - Jazz Band
    │
    ├── Song Name 1
    │   ├── Song Name 1.mscz
    │   ├── Backups
    │   ├── PDF Exports
    │   │   ├── Full Score
    │   │   ├── Individual Parts
    │   │   └── Combined Parts
    │   ├── Audio Exports
    │   ├── Video Exports
    │   └── Other Exports
    │
    └── Song Name 2
```

Each project should contain:

- **Main Score File:** The editable notation project.
- **Backups:** Automatically generated backup files.
- **PDF Exports:** Separate folders for full scores, individual parts, and combined parts.
- **Audio Exports:** Rendered audio files and stems.
- **Video Exports:** Rendered score videos.
- **Other Exports:** Other exported file types that do not fit into the above categories.

### Important Export Behavior

The folders should be created when the project is created, but exported files should NOT be generated automatically.

For example:

- Creating a new score should not automatically generate a PDF.
- Exporting the full score as a PDF should place that file in the Full Score folder.
- Exporting individual parts should place them in the Individual Parts folder.
- Exporting combined parts should place the combined PDF in the Combined Parts folder.
- Audio and video files should only appear after the user exports them.

This prevents unnecessary files from being created and avoids having to constantly regenerate exports whenever the score changes.

The Backups folder should receive files as the software creates backups.

### Project Management

The software should also handle normal project organization tasks safely.

- Renaming a composition should update its project folder name and associated project information.
- Projects should be movable between categories without losing their score files or exports.
- Duplicate composition names should not overwrite existing projects.
- The software should remember the project's category and location.
- Moving or renaming a project should not break its internal file references.\
  \
  All new functionality must be integrated directly into the existing MuseScore application, its interface, workflows, file management, and underlying systems wherever appropriate. Existing MuseScore functionality should be retained and extended rather than duplicated or replaced unnecessarily. New features should feel like native parts of the software, not separate tools, plugins, or disconnected systems.



---



## 4. New Score Setup Menu

MuseScore already has a New Score setup dialog, and I want to build on that existing system rather than create an entirely different workflow.

The existing MuseScore functionality should be retained, including:

- Choosing instruments and instrument combinations.
- Selecting existing score templates.
- Entering score information, such as title, subtitle, composer, and other metadata.
- Setting the initial key signature.
- Setting the initial time signature.
- Setting the initial tempo.
- Creating a pickup measure.

The existing ability to create a score from scratch or from a template should also remain.

**The goal is to integrate the new project organization system into this existing setup process.**

### Additional Project Setup Integration

The New Score dialog should also incorporate the following project-related options:

**1. Composition Name**

- Enter the name of the composition.
- Use this name for the project folder and main score file.
- Allow the name to be changed later.

**2. Project Category**

- Select which project category the composition belongs to.
- Display the user's existing categories, such as Big Band - Jazz Band, Concert Band, Orchestra, and any custom categories they have created.
- Allow the user to create a new category without leaving the New Score dialog.
- The selected category determines where the project folder is created.

**3. Template Selection**

- Retain MuseScore's existing template selection functionality.
- Allow the user to choose an appropriate template for the composition.
- Make it easy to find templates associated with the selected project category.
- For example, selecting Big Band - Jazz Band should make the user's big band templates easy to find.

**4. Project Location**

- Automatically use the main project folder configured in the software's settings.
- Create the new composition folder inside the selected category.
- Do not require the user to browse through File Explorer or Finder every time they create a score.

### Instrument Selection Must Remain Flexible

The user should never be forced to select a full ensemble.

They should still be able to:

- Start with just one instrument.
- Create a score with two or more instruments.
- Select a complete ensemble template.
- Create a score from scratch and choose their own instrumentation.

For example, a user might want to create a solo piano score, a single trumpet score, a saxophone quartet, or a full big band arrangement.

All of these should be supported through the same New Score setup process.

### Overall Goal

Keep MuseScore's familiar New Score workflow, but connect it to the new project organization system.

The user should be able to create a score, choose its category and template, configure its instrumentation, and have the software automatically organize the project files.

The process should feel like one cohesive setup experience rather than several disconnected steps.

\
**Defined Linked Musical Passages**

- Allow users to manually select a passage in one instrument and link it to passages in one or more other instruments.
- Linked passages can have different pitches, octaves, transpositions, and instrument assignments.
- When the user edits a linked passage, corresponding edits should propagate to the other linked passages.
- Allow users to define which types of edits synchronize, such as:
  - Note positions and rhythms.
  - Note durations.
  - Articulations.
  - Dynamics and expression markings.
  - Slurs, ties, and other musical markings.
- Allow users to choose whether all changes synchronize or only selected types of changes.
- Users can unlink individual passages without affecting the remaining linked passages.
- Changes to one passage should not unexpectedly overwrite independent musical differences in another passage.
- Linked passages should be visually identifiable in the score.
- Links should remain intact when saving, closing, and reopening a project.
- The system should handle measures being inserted, deleted, or rearranged without breaking links unnecessarily.

**Example:** You write a four-bar trumpet passage, then link it to the second, third, and fourth trumpet parts. If you change the rhythm in the original passage, those changes are reflected in the linked parts while preserving their individual pitches and octave differences.

The goal is to make repetitive arranging work much faster while giving you complete control over what is linked and how it behaves.



## 10. Windows and macOS compatibility

- Develop primarily on Windows.
- Maintain compatibility with macOS.
- Ensure project files work between both operating systems.
- Test both platforms throughout development.
- Avoid platform-specific limitations wherever possible.
