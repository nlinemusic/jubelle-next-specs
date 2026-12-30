# Jubelle Next: Begin the Independent Development Process

I've reviewed the Phase 1 Clean-Room Audit and made my decisions. I want to move forward with the development of **Jubelle Next**, a completely independent, proprietary music notation application.

I cannot currently afford to hire a lawyer. That means we need to take a careful, documented approach using the information and resources available to us. Do not stop the project waiting for legal representation. However, do not pretend that our process guarantees legal clearance. Flag legal uncertainties, use conservative licensing decisions, and maintain detailed provenance records so that the project can be reviewed professionally when that becomes financially possible.

I want you to begin the process now.

## 1. The overall goal

The new Jubelle must eventually include:

- Every meaningful feature available in the current Jubelle build.
- Every feature already planned for Jubelle.
- All previously identified fixes, improvements, and outstanding bugs.
- A completely independent music notation engine.
- A completely independent application interface.
- A professional engraving and layout system.
- A complete playback and audio system.
- Live condensing.
- VST3 support.
- Windows and macOS support.
- A professional commercial-ready experience.

**Do not reduce the scope to make the first version easier.** We can develop features in stages, but the final goal is a complete replacement and substantial improvement over the current application.

The current Jubelle and Jubelle Next must remain separate products during development.

## 2. Clean-room requirements

The new application must be independently implemented.

Do not copy, port, translate, adapt, or reuse MuseScore source code, MuseScore-derived code, or questionable AI-generated code from the existing project.

The previous `engine/next` work must remain frozen as historical legacy work. Do not cherry-pick from it or use it as an implementation foundation.

The existing stable Jubelle source code must also remain separate.

Establish two distinct environments:

**A. Specification environment**

This environment defines what Jubelle should do. It may use:

- My written requirements.
- Publicly available music notation standards.
- Publicly available engraving literature and documentation.
- Independently written technical specifications.
- Black-box observations of the current Jubelle application's behavior.
- Black-box comparisons of output files, PDFs, MIDI, audio, and other observable results.

It must not inspect MuseScore source code or use source-derived implementation details.

**B. Implementation environment**

This must be a new, separate, private repository and development environment.

It may receive only approved specifications, independently selected dependencies, and other permitted materials.

Do not bring over legacy implementation code, source-derived technical notes, or implementation details from the old project.

If you are uncertain whether a dependency, reference, or piece of material is suitable, flag it before using it.

## 3. Complete feature inventory

Before implementation, create a comprehensive feature inventory for the entire Jubelle product.

I do not want us to forget features that already exist.

Use black-box inspection of the current application, its available documentation, existing release notes, and my established requirements to identify what the new application must support.

Organize the inventory into:

1. Features already available in current Jubelle.
2. Features that are partially implemented or need improvement.
3. Previously planned features.
4. Known bugs and fixes.
5. New features required for a professional commercial notation application.

Include, but do not limit the inventory to:

### Music notation and editing
- Note entry and editing.
- Rhythms, rests, ties, tuplets, beams, and articulations.
- Clefs, key signatures, time signatures, and transposition.
- Chords, lyrics, text, dynamics, and expression markings.
- Instrument changes and transposing instruments.
- Multiple voices.
- Repeats, endings, navigation, and score structure.
- Multi-measure rests.
- Drum notation and percussion.
- Guitar notation, tablature, and chord diagrams.
- Orchestral, jazz, and contemporary notation.
- Custom notation symbols and palettes.
- Selection, copying, pasting, undo, and redo.
- Properties and inspector controls.

### Engraving and layout
- Professional automatic engraving.
- Page and system layout.
- Staff spacing and collision avoidance.
- Beam, slur, tie, and articulation placement.
- Text and symbol positioning.
- Manual layout adjustments.
- Page templates and custom paper sizes.
- Part extraction and linked parts.
- Professional PDF and print output.
- Music fonts and SMuFL support.
- Live condensing.

### Playback and audio
- Playback engine.
- Mixer and instrument controls.
- SoundFont and supported sound-library support where feasible.
- VST3 plugin hosting.
- MIDI input and output.
- Audio export.
- WAV and FLAC export.
- MP3 export where licensing permits.
- Tempo, dynamics, articulation, and expression playback.
- Audio synchronization and video export where feasible.

### File handling
- Native Jubelle project format.
- MusicXML import and export.
- MIDI import and export.
- PDF export.
- Audio export.
- Reliable save, autosave, recovery, and backup.
- Compatibility testing with real-world scores.

### Application experience
- Complete independent user interface.
- Menus, toolbars, palettes, and inspector.
- Score canvas and navigation.
- Keyboard shortcuts.
- Customizable workspaces.
- Workflow profiles.
- Project management.
- Templates.
- Preferences and settings.
- Accessibility.
- Help system and Learning Center.
- Report a Bug functionality.

### Workflow profiles

Jubelle should eventually support configurable workflows inspired by different notation applications:

- Jubelle's default workflow.
- MuseScore Studio-style workflow.
- Finale-style workflow.
- Noteflight-style workflow.

These should be independently implemented customization profiles, not copied application interfaces or source code.

## 4. Previously planned Jubelle features

Include all established development goals, particularly:

- A fully independent engine and application.
- Live condensing, with appropriate controls and the ability to disable it.
- VST3 plugin support.
- Big Band Harmony functionality.
- Customizable workflow profiles.
- Professional score templates.
- A polished Learning Center.
- Report a Bug with screenshot support.
- Reliable crash recovery and autosave.
- Improved performance across large and small scores.
- A professional updater and installation experience.
- Commercial licensing and activation infrastructure.

Big Band Harmony should support non-AI harmonization from melody and chord symbols, using independently developed arranging rules. Preserve the established requirements for close voicings, trumpet ranges, saxophone voicings, and the existing arranging preferences in the project requirements. Do not assume that any old implementation code can be reused.

## 5. Existing issues and fixes

Create a separate backlog for the current Jubelle issues and make sure their intended fixes are included in the new application's requirements.

This includes:

- Previously identified swing-related issues.
- Symbol-related issues.
- Report a Bug improvements.
- Template corrections.
- Big Band template requirements.
- Playback and audio-export improvements.
- Other outstanding bugs and usability issues.

The Big Band template must support the established configuration:

- Five saxophones.
- Four trumpets.
- Four trombones, including bass trombone.
- Rhythm section.
- Landscape 11 × 17 page format.

Do not silently omit any previously established requirements. If you cannot recover a specific requirement from available documentation or the user's written instructions, mark it as needing confirmation.

## 6. November 19 release and FDK AAC issue

The November 19 release needs its own legacy remediation task.

The existing release reportedly included FDK AAC components without the appropriate accompanying licensing notice.

Do not assume that simply removing FDK AAC resolves all obligations from previous distributions.

Prepare a careful remediation plan:

1. Preserve the original release assets, checksums, metadata, and build records.
2. Investigate the Windows MSI contents.
3. Determine exactly which components were distributed.
4. Document the issue and its uncertainty.
5. Prepare a corrected Stable Jubelle build without FDK AAC, using an appropriately licensed alternative where possible.
6. Test all affected audio export functionality.
7. Use a new release version rather than silently replacing the original assets.
8. Keep a record of what was changed and why.

Do not delete historical releases, rewrite Git history, or destroy evidence.

Do not make public legal claims that the previous distribution was compliant or noncompliant without sufficient evidence.

Keep this remediation separate from the new proprietary application.

## 7. Development architecture and roadmap

Design the new application as a complete product, not just an engine.

The architecture must include:

**Independent engine**
- Score data model.
- File reading and writing.
- Editing operations.
- Undo and redo.
- Autosave and recovery.
- Engraving and layout.
- Rendering.
- Playback and audio.
- Live condensing.

**Independent application**
- Window and document management.
- Score canvas.
- Note entry and editing interface.
- Menus, shortcuts, and toolbars.
- Palettes.
- Inspector and properties.
- Playback controls and mixer.
- Import and export interface.
- Workflow profiles.
- Templates and project management.
- Accessibility and customization.

**Commercial product infrastructure**
- Windows and macOS installers.
- Updating.
- Activation and licensing.
- Subscription and lifetime license support.
- Crash reporting and diagnostics.
- Documentation and onboarding.

Do not build the entire application as one enormous implementation task. Break it into independently testable milestones with clear dependencies.

Prioritize a strong underlying score model because file handling, editing, engraving, and the rest of the application depend on it.

## 8. Performance and quality requirements

Jubelle Next must not simply achieve feature parity. It should aim to outperform the current Jubelle build.

Establish repeatable benchmarks for:

- Opening scores.
- Saving scores.
- Note entry.
- Editing.
- Undo and redo.
- Engraving and layout.
- Rendering.
- Playback startup.
- Memory usage.
- Large orchestral scores.
- Large Big Band scores.
- Complex scores with many systems and pages.

Do not claim performance improvements using comparisons that are not equivalent. Compare the same documents, operations, and output requirements.

Maintain a regression test suite and a representative score corpus.

## 9. Provenance and documentation

Every new component must have a record of:

- Its originating approved specification.
- Its authoring environment.
- Its dependencies.
- Its license.
- Its implementation history.
- Its tests.
- Any external references used.

Maintain a dependency and license register.

Use only dependencies whose licenses have been reviewed and are compatible with the intended proprietary distribution. Prefer permissive, clearly documented licenses where practical.

Do not use the fact that AI generated code as evidence that the code is automatically owned by us or legally safe.

Document AI involvement and meaningful human contributions. Keep records of requirements, design decisions, reviews, and implementation changes.

## 10. Working without a lawyer right now

We cannot afford professional legal review at this stage.

Continue with conservative development practices while keeping a list of questions that will eventually need professional review.

Investigate legitimate free or low-cost resources, such as:
- Small-business legal clinics.
- University intellectual-property clinics.
- Pro bono legal assistance.
- Public copyright and licensing guidance.

Do not spend money or sign up for paid services without asking me.

Do not present legal conclusions as guaranteed. Keep a clearly labeled legal-risk register.

## 11. What I want you to do now

Begin the actual process.

**Phase 1: Establish the new project foundation.**

1. Preserve the existing legacy work and its history.
2. Confirm that `engine/next` remains frozen.
3. Do not delete or discard the uncommitted 1,389 lines or any other uncommitted work. Preserve and document the complete working tree first.
4. Establish the separate clean-room specification environment.
5. Establish a new private repository for Jubelle Next, without importing legacy code or history.
6. Create the complete product feature inventory.
7. Create the initial independent architecture proposal.
8. Create the development roadmap and milestone dependencies.
9. Create the dependency and license register.
10. Create the provenance documentation structure.
11. Create the legal-risk register.
12. Identify any decisions that require my approval.

**Phase 2: Begin independent specifications.**

Start with the independent score data model specification. Define the concepts, relationships, operations, and invariants required for a professional notation application.

Then proceed through file handling, editing, undo/redo, engraving, playback, and application architecture.

Do not begin implementation of a component until its specification has been documented and reviewed.

You may continue through specifications without waiting for me after each minor detail, but stop for major architectural decisions or decisions that materially affect the product's scope.

**Phase 3: Begin implementation when the foundation is ready.**

Once the clean-room environment, initial specifications, and architecture are established, begin implementing the new application in its separate repository.

Do not wait indefinitely for legal representation. Continue to document risks and use conservative choices.

## 12. Strict restrictions

- Do not reuse MuseScore source code.
- Do not reuse questionable legacy engine code.
- Do not copy the existing MuseScore-based interface.
- Do not merge `engine/next` into the new repository.
- Do not delete historical branches, tags, releases, or uncommitted work.
- Do not overwrite the November 19 release.
- Do not introduce dependencies with unclear licensing.
- Do not sacrifice the final feature set to simplify the first milestone.
- Do not start by building a minimal demo and treating it as the final architecture.
- Do not make irreversible changes without my approval.
- Do not purchase services, licenses, or subscriptions without my approval.

## Final objective

I want Jubelle to become a complete, professional, independent music notation application that we own and can eventually distribute commercially.

It should combine the capabilities of the current Jubelle build with all of our planned features, fix the existing shortcomings, and provide a substantially better experience.

The clean-room process is not an excuse to leave features behind. We are rebuilding the foundation, not abandoning the product vision.

**Begin Phase 1 now.** Report what you have established, what has been preserved, what remains incomplete, and what decisions you need from me. Do not simply give me another plan: carry out the safe, reversible setup work and begin the actual specification process.