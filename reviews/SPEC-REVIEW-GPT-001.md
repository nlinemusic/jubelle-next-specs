# SPEC-REVIEW-GPT-001 · Independent review of SPEC-064 and SPEC-077

## Owner summary

**Keep current milestone work moving. Resolve findings 1–4 before fixing the project format or its validation rules.** Both drafts cover most of the requested workflow. In particular, the drafts keep generated switches out of notation, require checks before routing changes take effect, and leave commercial compatibility unverified. The main risks arise where two rules apply at once.

- **Saved mixes.** The design gives an instrument channel two different identities. A blocked output can also mean either silence or a connection to the master. Those choices affect how a project sounds after reopening and which loops the mixer can detect.
- **Saved profiles.** The draft needs one reproducible way to identify a profile and an explicit answer for which channels or slots share instrument state. Two musicians can otherwise save apparently independent parts that still change each other’s sound.
- **Playback.** A timing rule can change a held note to prepare the next one. The crash recovery procedure can send controls before the restored patch is confirmed. Both need tests that observe what the instrument actually receives.
- **Feedback prevention.** The proposed guard is a sound starting point. Test changes that are safe separately but dangerous if briefly combined, including while smoothing a change or applying only part of a preset.

I found no specific commercial patch data required in the engine and no current claim that an instrument passed testing. Keep the real-instrument and licensing decisions open. A downloaded author’s assertion should never substitute for the owner’s evidence.

This review covers SPEC-064 v0.2, SPEC-077 v0.1, ARTMAP-EARLY-DECISIONS and the three owner requests named in the handoff on main. It assesses the written requirements and tests only. No code, other specifications, vendor sources or instruments were examined. References to other specifications below describe how the reviewed drafts characterize them. A blocker applies to the affected design decision, not the entire project.

## Findings

### Before the project format is fixed

**1. Blocker — SPEC-064 R-69, R-91 · SPEC-077 R-04–05 · ED-08, ED-19**

ED-08 makes an instrument’s mixer state a reference to a project channel, while ED-19 and SPEC-077 give the instrument its own channel feeding a project channel. A single fader could become two processing stages, or a real connection could disappear when the guard treats both ends as one object.

**Direction.** Choose one ownership model and show the serialized IDs, graph nodes and gain stages for a simple instrument, a shared output and a multi-output instrument. Round-trip all three and compare the graph and measured gain.

**2. Blocker — SPEC-077 R-05(2), R-07, R-31, R-33–36 · ED-19–20**

An absent output implies the main mix, but an output removed during load must feed nothing. R-35 also describes the channel as silent while R-34 preserves its other connections, including potentially audible sends. A blocked preset replacement can introduce a further ambiguity if the channel already has a valid output.

**Direction.** Distinguish default, explicit and blocked outputs in the saved model and define what happens to existing sends and the previous output. Extend T-11 and T-23 with audio and graph checks before and after save, removal, repair and undo.

**3. Blocker — SPEC-064 R-23–24, R-60, R-91, R-110, R-127 · ED-05**

The profile contains a digest of its own canonical form without specifying which bytes are excluded. Two editors can also create different content with the same profile ID and revision, a case outside the newer-revision procedure. Independent readers could reject a valid pin or select the wrong content.

**Direction.** Specify the digest input, including treatment of unknown optional fields, and resolve equal-revision conflicts by content without replacing pinned copies. Publish cross-platform fixtures for both cases before the format writer is built.

**4. Blocker — SPEC-064 R-25, R-55, R-62–68, R-91 · ED-04**

State is tracked per slot and group even when channels within a slot are isolated. Conversely, two declared slots can overlap on the same physical route without a rule to merge their state or reject the assignment. T-24 only checks detection and does not establish that simultaneous controls or a seek restore the intended sounds.

**Direction.** Define and persist which routes share each kind of state, defaulting conservatively when isolation is unknown. Exercise overlapping slots and isolated channels through simultaneous attacks, seek, stop and reopen, inspecting the mock’s state for each part.

### Playback and hosting

**5. Major — SPEC-064 R-45–46, R-53–54, R-65–67 · T-05, T-13**

When the minimum lead overlaps a sustained note, R-45 can require sending a switch known to alter it. R-66 instead protects that note, yet its optional voice stealing weakens the owner’s unconditional protection. R-53 can also cut off a different voice on the same pitch. T-13 accepts a warning even if the held sound changes.

**Direction.** Resolve conflicts over the full compensated interval, including release tails, before scheduling a switch or shortening a note. Test a same-pitch second voice with and without an independent route and require the first voice to continue unchanged.

**6. Major — SPEC-064 R-12, R-14, R-30–31, R-82 · ED-16**

A profile can turn an attack technique into a release technique in the intent itself, although that intent must be independent of the selected instrument. Two slots using different trigger timing for the same mark cannot both obey that rule.

**Direction.** Keep the musical mark and its relevant time anchors in the shared intent and choose the action time during mapping. Compare identical intents and different trigger traces for the same tied note on two mock profiles.

**7. Major — SPEC-064 R-17–19, R-29–30, R-55–56, R-62, R-95 · ED-03**

The phase table omits momentary switch starts and ordinary nonzero-length latched switch releases. A zero-length switch’s on and off can have identical sort keys. Because route sorts before phase, a shared-state attack on one channel can also precede its required switch on another. T-28 can pass with a consistently wrong order.

**Direction.** Specify ordering for every action, including a final action index and dependencies across routes sharing state. Assert the mock’s received sequence for coincident actions and for distinct times rounded to one sample or MIDI tick.

**8. Major — SPEC-064 R-20, R-45–47, R-55–58, R-97 · T-15, T-35**

An edit can move a switch before the edited range or change an earlier note’s overlap. Replanning forward to the next switch reset may also miss continuing controller ramps, holds or pending releases. The current speed tests do not establish that incremental output matches a full rebuild.

**Direction.** Define backward dependencies and a stopping condition covering all pending actions. Compare incremental and full plans after changing lead, attack offset, a slur endpoint and a shared controller during playback.

**9. Major — SPEC-064 R-47, R-57–58, R-84, R-95 · INV-03 · ED-10**

A minimal restoration depends on the actual prior state, which can differ between live playback and a fresh export. Identical transmitted restoration events therefore conflict with minimality. An unknown reset or a required lead longer than the pre-roll cap also makes exact restoration impossible in some cases.

**Direction.** Define a common starting state or separate the deterministic target state from the actions needed to reach it. Specify a visible fallback and test warm seek, cold export, loop wrap, unknown reset and over-limit lead against the mock’s received events.

**10. Major — SPEC-064 R-59, R-64, R-84 · SPEC-077 R-19, R-21, R-23**

A mixer output change can be read as a route change requiring all notes to end, although the mixer promises uninterrupted sound. A temporary audition route must be committed under SPEC-077, while SPEC-064 forbids document changes for audition. Testing only the restored switch state misses interrupted sustained notes and history changes.

**Direction.** Distinguish event-route reassignment from a mixer edit and define audition over existing validated paths or an isolated preview. Test a sustained phrase across a bus change, audition and refusal with audio, selection, dirty state and history checks.

**11. Major — SPEC-064 R-63, R-78–81, R-92–94, R-101, R-129 · INV-06 · T-42**

Installing the right plug-in does not establish which patch it loaded. T-42 expects playback after installation, and open and restart require immediate restoration of controls, even when confirmation is absent, state capture failed or the version is out of range.

**Direction.** Apply the same confirmation check before every control burst, including restart, changed patch, audition and export. Require silence on the affected route until confirmed and test a matching plug-in with the wrong patch, followed by successful remapping.

**12. Major — SPEC-064 R-98, R-100–102 · ED-06, ED-17 · T-18**

The recovery procedure covers crashes but leaves a hung host without a detection deadline or recovery trigger. A grouped process can also silence otherwise unrelated instruments, contrary to the broad isolation promise. Successful restart alone does not prove that the audio thread kept its deadlines.

**Direction.** Define the affected process group, timeout, nonblocking fallback and rejection of late audio from an old host. Test a permanent hang, repeated restart failures and a delayed old response while checking unaffected audio, document integrity and buffer deadlines.

**13. Major — SPEC-064 R-29, R-37–40, R-72–73, R-87 · T-02, T-27**

A rule, expression curve and automation lane can all write the same parameter. The controller warning only addresses one kind of collision, and sorting messages does not establish which musical value should win. A crescendo can disappear even when the isolated curve remains monotonic.

**Direction.** Define conflict handling for each shared controller or parameter and restoration after a temporary action. Test competing writers through an attack, a return, a seek and an export, checking the final values received by the mock.

### Mixer guard and acceptance tests

**14. Major — SPEC-077 R-04–05, R-08, R-18 · SPEC-064 R-71 · ED-21**

The graph gives a plug-in one node but also calls for internal edges between ports that are not nodes. A literal mapping creates a self-loop. Ordinary audio feeds to non-sidechain plug-in inputs lack an explicit source-to-instance rule, and an inline insert could be counted twice.

**Direction.** Define how ordinary inputs, sidechains, inserts and multiple outputs collapse into graph nodes. Test a legal insert and a genuine return through a different output, comparing the guard’s graph with the actual processing dependencies.

**15. Major — SPEC-077 R-13–15, R-24–26, R-31 · T-04a, T-16**

For two entirely new reciprocal sends there is no existing return path. Both proposed connections cause the loop, yet the explanation requires an existing path. T-16 checks paths returned without checking whether every required edge was reported.

**Direction.** Find each return path in the final candidate with the selected edge excluded and distinguish proposed from committed segments throughout. Compare the complete set of offending edges with the oracle and revalidate the final partial preset after resolving replacements.

**16. Major — SPEC-077 R-16–19 · INV-02 · T-09, T-13–14**

A worker can pass its freshness check, pause, then publish after a newer worker. Also, swapping from A feeding B to B feeding A can briefly create both directions if smoothing fades individual edges on a shared graph. The existing tests do not force either interleaving.

**Direction.** Make freshness checking and publication indivisible or reject obsolete generations at handoff. Force the race after the last check and reverse a route in one transaction while verifying that smoothing never connects the two graphs or interrupts playback.

**17. Major — SPEC-077 R-04–05, R-22, R-24–25, R-30 · T-02, T-05, T-12 · Q-77-04**

The principal red-path test proposes a master send whose availability remains open, through a UI that must disable unsafe choices. T-05 also asks for recall of a self-looping preset that import must reject. Tests can stop at a disabled control or failed import without exercising playback-time refusal.

**Direction.** Separate disabled-choice feedback from a refusal reached through a stale menu or a valid preset conflicting with the current score. Exercise a supported bus path now and retain an explicit master-output case when its routing capabilities are settled.

**18. Major — SPEC-077 R-28, R-30–31 · SPEC-064 R-25, R-86, R-123–125, R-129 · T-10 of SPEC-077**

The mixer requires checking package connections on import, but the package describes assignments and bus labels without specifying how to represent an internal routing graph or bind destinations to existing channels. An output map alone does not establish a return path. The routing test lacks a reproducible input.

**Direction.** Identify the connections a package can actually declare and how they bind to a score. Provide separate fixtures for an internally invalid package and a valid package that becomes unsafe only when applied, with cancel, partial application and undo checks.

**19. Major — SPEC-077 R-14–15, R-33 · P-01, P-03, P-06 · SPEC-064 R-26, R-124**

A shortest path per proposed edge can require quadratic total output on one long cycle. Rechecking reachability for each loaded edge can likewise exceed the reference mix budget. Per-profile limits do not bound the number of profiles or routing records in a package.

**Direction.** Define aggregate input limits, working memory versus result storage, and how to retrieve every path without blocking editing. Measure long chains, large cyclic batches and many valid package members, including cancellation without partial installation.

### Profile trust, compatibility and rights

**20. Major — SPEC-064 R-04, R-67, R-78, R-87, R-108, R-114–115, R-126–127 · T-45**

The draft distinguishes author claims in the display but does not define which evidence qualifies for automatic matching or channel isolation. An override can change any field, including verification or target identity. T-45 refers back to the same eligibility rule without giving an independent expected outcome.

**Direction.** Bind evidence to exact target versions and effective rule content, protect identity and evidence fields from ordinary overrides, and invalidate affected evidence after edits. Test author-only claims, missing local evidence on a second machine and changed rules with explicit expected decisions.

**21. Major — SPEC-064 R-01–03, R-23, R-29, R-114 · T-31 · ED-14**

The promise that every future library needs only a profile conflicts with ED-14’s allowance for extending the schema when behavior cannot be expressed. A name scan and one invented profile cannot exclude special cases keyed by identifiers or fixed behavior. No current compatibility claim was found.

**Direction.** Define the behaviors supported by the current schema and report unsupported behavior explicitly. Randomize identifiers and mappings, swap rules while holding identities fixed, and keep public claims limited to tested instrument versions and capabilities.

**22. Minor — SPEC-064 R-60, R-91, R-108, R-111, R-117–118, R-122–126, R-130 · Q-64-07**

The publisher’s download and naming decisions are explicitly reserved for the owner. A separate distribution path remains easy to miss when someone shares a project containing embedded mapping data and opaque plug-in state, even though standalone profile exports exclude state.

**Direction.** Include project and template sharing alongside downloads in the owner’s rights review. Distinguish permission to test from permission to distribute, keep opaque state uninterpreted and retain the current publication restrictions pending that decision.
