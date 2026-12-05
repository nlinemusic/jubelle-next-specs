# Review R6 of SPEC-002 (Engine runtime), v0.1

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-002-engine-runtime.md`, version 0.1, status Draft (4 Dec 2026) |
| Reviewer | R6, fresh agent, not the author (`sessions/2026-12-04-R6-review-SPEC-002.prompt.md`) |
| Date | 4 Dec 2026 |
| Reviewed against | the commissioning prompts (`sessions/2026-12-01-A-SPEC-002-engine-runtime.prompt.md`, `sessions/2026-12-04-A-SPEC-002-engine-runtime-restart.prompt.md`); all of `inputs/` (in particular the screened feature brief FB §AK, §M, §I, §O, §U, §Y); `FEATURE_INVENTORY.md`; `architecture/ARCHITECTURE.md` v0.3; `architecture/BENCHMARKS-AND-TESTING.md` v0.3; `ROADMAP.md` v0.3 (catalogue); `DECISIONS.md` (D-004, D-009); `DEPENDENCIES.md`; `LEGAL_RISKS.md`; and, for the interfaces, SPEC-001 v0.2, SPEC-010 v0.3 and SPEC-020 v0.3 (all Reviewed (agent)); SPEC-021 v0.3 consulted for the large-edit path only |
| Outcome | **0 Blocker, 13 Major, 24 Minor.** All Major findings applied in SPEC-002 v0.2; five small Minor findings (versions, terminology, cross-references, wording, inventory) were applied as well (§7). Status set to **Reviewed (agent)** |

Public sources relied on in this review (concepts only): ISO/IEC 14882:2020 [intro.races], [atomics.order]; M. M. Michael, "Hazard Pointers: Safe Memory Reclamation for Lock-Free Objects", IEEE TPDS 15(6), 2004; M. M. Michael, M. Wong et al., WG21 paper P0233R0 "Hazard Pointers" (isocpp.org), which places a sequentially consistent fence between setting a hazard pointer and re-reading the source; the Wikipedia article "Hazard pointer" (for the patent history only: a U.S. application filed by IBM in December 2002, reported abandoned in 2010); Boost.Atomic documentation, "Usage examples: reference counting" (release decrement, acquire fence before deletion); L. Sha, R. Rajkumar, J. Lehoczky, "Priority Inheritance Protocols", IEEE TC 39(9), 1990; R. D. Blumofe, C. E. Leiserson, "Scheduling Multithreaded Computations by Work Stealing", JACM 46(5), 1999; R. Bencina, "Real-time audio programming 101" (2011); IEEE 754-2019 and the C/C++ floating-point environment (`<cfenv>`: the environment is per thread); D. Monniaux, "The pitfalls of verifying floating-point computations", TOPLAS 30(3), 2008. No source code of any notation program was consulted.

---

## 1. Summary

SPEC-002 v0.1 is a strong first draft. It covers every topic the prompts name (snapshot publication and acquisition, reclamation, threading model, scheduling and cancellation, the RT boundary, errors, invariant checking, logging and privacy, determinism, resource limits, the single-threaded mode), it is toolkit-independent, it cites public literature for each mechanism, and it explains its reasoning. Clean-room hygiene is good (§4 below).

The Major findings are of four kinds:
1. **Mechanisms that are stated as properties but are not sound as written**: hazard-slot memory ordering (M4), priority inversion through leaf locks (M5), joins that may not run their own children (M6), RT blocks freed while RT still uses them (M8), the floating-point environment leaking from audio rendering into layout jobs (M9).
2. **Contradictions inside the spec or with ARCHITECTURE**: long transactions on E against the E budget (M1); contract-failure containment against the exception rule (M7); determinism class D1 claimed for outputs that carry clocks, random IDs or timing-dependent parts (M10).
3. **Interfaces with SPEC-010 and SPEC-020 left without a context or an order**: which context runs the save and journal notifications and the save-stamp adoption (M2); the order of a close or quit with a save in progress, which as written can delete the journal before a failed save is known (M3).
4. **Testability**: the seeded test executor is under-specified (M11); the log-privacy canary test does not run on the build that ships (M12); 35 requirements have no named test (M13).

No finding is a Blocker: each has a fix inside SPEC-002 that leaves the other specifications as they are, except where §3 asks the other side to align its wording.

---

## 2. Findings

Severity: **Blocker** (the spec cannot be implemented safely or contradicts an approved decision), **Major** (a defect that would cause wrong behaviour, an untestable promise or an interface disagreement), **Minor** (clarity, references, small gaps).

### Major findings

**M1. Long transactions on E have no mechanism, and contradict R-07.** *Location:* R-07, R-49 step (3); ARCH-R-58 items 2 and 4; SPEC-020-R-118, R-126; SPEC-001-R-192, R-193.
R-07 limits every E continuation to 16 ms p99 and 50 ms in every case, and sends anything longer to the large-edit path. But the large-edit path itself ends with "apply it as one transaction" on E (R-49 step 3), and ARCHITECTURE accepts up to **100 ms** on E for 100,000 primitives, SPEC-001 accepts **500 ms** for a whole-score transposition and its undo, and SPEC-020-R-118 says that above SPEC-020-R-126's budget "the document shows the working… state while the move is applied, instead of freezing". No document says *how* E can apply a long transaction without freezing, since SPEC-001-R-170 makes a transaction one unit on the writer. This is exactly the runtime's job.
*Fix (applied, new R-176; R-07 and R-49 amended):* a transaction whose primitive count exceeds a threshold is applied **in slices** across E continuations (≤ 8 ms each) while its document is in the "working…" state (SPEC-020-R-117), so the transaction stays open but no other transaction on that document can start (SPEC-001-R-174 holds); other documents and the UI keep running between slices; the full or incremental validation of the finished working state MAY run on W over an O(1) frozen view of it; the commit and publication are then O(1) on E. Undo, redo and jumps of large steps use the same mechanism. R-07's 50 ms ceiling applies to each slice. The B-BULK benchmark's "longest UI-thread block" measures it.

**M2. Contexts of the SPEC-010 ↔ SPEC-020 notifications and of the save-stamp adoption are not assigned.** *Location:* §5.6, R-63, R-64, R-93; SPEC-010-R-41 steps 1, 8a, 12, SPEC-010-R-72; SPEC-020-R-27, R-60, R-115, R-116, R-132.
SPEC-010 calls `onSaveSnapshot`, `beforeReplace`, `onSaved`, `onSaveFailed`, `onPathChanged`, `onExternalChange` and `onClosed` from its save pipeline, which runs on W and the bulk lane; most of them change the history, the saved node and `isDirty`, which are E-owned state; and step 12 "adopts the save stamps", which **changes the document** (SPEC-020-R-115) and therefore may only happen on E as a commit (R-02, SPEC-001-R-174). SPEC-002 says nothing about any of this, so an implementation could call SPEC-020 from the bulk lane and race with E.
*Fix (applied, new R-177):* a table assigning each interface call its context: `onSaveSnapshot` and the plug-in-state commit (SPEC-020-R-116) run on E; `serialize`, validation and `encodeSubtree` run in W jobs; `beforeReplace` is called from the save job and is a request to the journal lane whose acknowledgement the save job awaits as a dependency (R-64); `onSaved`, `onSaveFailed`, `onPathChanged`, `onExternalChange` and `onClosed` are **posted to E** and run there in the order the save job produced them; the save stamps are applied on E as a commit that is not a history step (SPEC-020-R-115, R-134) and published like any commit; `isDirty`/`onDirtyChanged` are E-only. *Other side:* SPEC-010 should say "posted to the editing context (SPEC-002 E)" in SPEC-010-R-41 step 12 and R-72 (wording only; §3).

**M3. Closing or quitting with a save in progress can delete the journal before a failed save is known.** *Location:* R-41, R-144, R-145; SPEC-010-R-50; SPEC-020-R-62.
R-144 lists, on E, "let a save in progress finish; hand the journal's `Close` to the journal lane; release the cell", and also "E MUST NOT wait". Read literally, `Close` (after which SPEC-020-R-62 deletes the journal) can be handed over while the save is still running; if the save then fails, the only copy of the unsaved work is gone. SPEC-010-R-50 says closing "MUST wait" for the save, but not what happens when it fails.
*Fix (applied, new R-178; R-144 and R-145 amended to refer to it):* close is a **continuation chain**: the document enters a closing state (no new edits), the save's outcome is awaited as a dependency (never a blocking wait on E), and only after `onSaved` (or the user's Don't Save) is `Close` handed to the journal lane; if the save fails, the close is **abandoned**, the document stays open and dirty, and SPEC-010's failure message is shown; quitting stops at that document. The journal folder is deleted only after `Close` is durable. `[owner]` Q-07 asks the owner to confirm the user-visible part (the close is cancelled when the save fails).

**M4. The memory ordering stated in R-16 is not enough for the recommended reclamation scheme.** *Location:* R-16, R-17, R-25, R-26; §10.3.
R-16 asks only for release on publication and acquire on acquisition, and forbids relaxed ordering except for statistics. The hazard-slot protocol of R-17 needs **store-load ordering** between announcing the hazard and re-loading the cell (and between the cell exchange and the reclaimer's scan of the slots); release/acquire does not provide it, on x86-64 (which reorders a store with a later load) nor on arm64 (Michael 2004; P0233R0 places a sequentially consistent fence there). An implementer following R-16 literally would build a protocol with a use-after-free window. Conversely, R-16's ban on relaxed ordering forbids the standard, safe relaxed reference-count *increment*.
*Fix (applied, new R-179):* the hazard announce, the validation re-load, the cell exchange and the reclaimer's scan MUST be sequentially consistent (or separated by sequentially consistent fences); reference-count increments MAY be relaxed when the incrementing thread already holds a reference or a validated hazard; decrements MUST be release, with an acquire fence before the object is reclaimed; R-T02 and R-T05 run on arm64 hardware (macOS CI), not only x86-64, because x86's stronger model hides missing fences.

**M5. Leaf locks shared between E and lower-priority threads allow unbounded priority inversion.** *Location:* R-11, R-71, R-110; RINV-10.
R-11 runs W, bulk IO and LOG at or below normal priority and below E; R-71 lets E take leaf locks that "no context holds for more than 10 µs". Hold time in CPU terms is not hold time in wall-clock terms: a below-normal thread preempted while it holds the lock (by any other normal-priority thread on a busy machine) makes E wait for a scheduler quantum or longer (Sha, Rajkumar and Lehoczky 1990). Windows' slim reader/writer locks and critical sections have no priority inheritance; macOS's unfair lock donates priority, `std::mutex` on macOS does not guarantee it. This is a classic cause of the very freezes the owner reports (REQ "Fix existing crashes, freezes").
*Fix (applied, new R-180):* a lock that E may take MUST be held only by threads of E's priority or higher, or MUST be a primitive with priority inheritance on that platform (provided by `platform`); otherwise the data MUST be exchanged by atomics or messages (R-69). The log queue (R-110) MUST be lock-free for producers on E. Debug builds record which contexts take each E-shared lock.

**M6. The join rule can deadlock or starve, and "never block" is not achievable for joins.** *Location:* R-36 (priority inheritance), R-44, R-152.
R-44 forbids a joining worker from running jobs of a lower class. Nothing requires a join's children to have the joiner's class, so a job may join children submitted at a lower class that it is then forbidden to run, while the pool prefers higher classes: with one worker (Low Resource profile, or two cores) this waits forever if Interactive work keeps arriving. Separately, when every remaining child is already running on another worker, the joiner has nothing it may run and must park; R-44's "MUST NOT block its worker" cannot be met then, and the spec should say what is allowed.
*Fix (applied, new R-181; R-44 amended):* children submitted for a join inherit the joiner's class (and are raised with it); a joiner MAY always run its own unstarted children whatever their class; when all remaining children are running elsewhere, the joiner MAY park until one finishes (this is not a wait on an unstarted job, so it cannot deadlock because the dependency graph is acyclic, R-45); in single-threaded mode the joiner runs its children inline (R-152).

**M7. Containment of contract failures contradicts the exception rule.** *Location:* R-78, R-81, R-82, R-83; ARCH-R-39.
R-81 says a Release build "returns control to the nearest containment boundary", but gives no mechanism. Result values cannot carry a failure detected deep inside a function that returns no result; the only general mechanism is unwinding, which R-78 and ARCH-R-39 forbid across module boundaries, and an exception thrown through a function declared `noexcept` (which R-78 requires for most public functions) terminates the process instead of being contained. As written, R-78, R-81 and R-82 cannot all hold.
*Fix (applied, new R-182; R-78's last-but-one sentence amended):* in Release builds the contract-failure handler, after logging, raises the engine's **single internal unwinding failure**; it and allocation failure are the only two failures that may unwind, and only **within one module**: every public function of an engine module catches both at its boundary and returns them as error results (`internal.E-CONTRACT`, `memory.E-NOMEM`), which is why public functions can all be `noexcept`. The runtime's containment boundaries (transaction runner, job runner, document) act on those results. A failure detected where unwinding is not allowed (destructors, RT, the reclaimer, the scheduler, the logger, callbacks from C libraries) is fatal (R-83, R-86). This keeps ARCH-R-39 ("not across module boundaries") intact.

**M8. RT blocks can be freed while RT still uses them, or leak.** *Location:* R-56 (example), R-57, R-58, R-53(c).
R-56's example says notes started from an old block "are ended by the old block's note-offs", i.e. RT keeps reading the old block after the swap; R-57 lets the non-RT side free a replaced block two callbacks after it was retired. Together they give a use-after-free on RT. R-58 then says RT's return-ring messages may be dropped when the ring is full and that the non-RT side "also frees retired blocks by the epoch rule", which is either a leak (if RT owns the block) or the same use-after-free.
*Fix (applied, new R-183; R-58 amended; R-53(c) reference corrected):* each block is in exactly one of two lifetimes: **borrowed** (RT reads it only within callbacks that start before its retirement plus one; freed by the epoch rule) or **RT-owned** (RT may keep it across callbacks; it is freed only after RT returns it through the return ring). Anything RT must still use after a swap (pending note-offs, voice state) MUST be copied into RT's own pre-allocated state at the swap, or the block MUST be RT-owned. The return ring MUST never drop: the non-RT side hands RT at most as many RT-owned blocks as the return ring has free slots (credit-based), so the ring cannot overflow.

**M9. The floating-point environment set for audio can leak into determinism-class D1 work.** *Location:* R-59, R-61, R-08, R-118.
R-59 sets flush-to-zero and denormals-are-zero "at the start of each callback or render call", and offline rendering runs as a W job (R-61). The floating-point environment is per thread and persists; nothing restores it, so the next job on that worker (a layout job, say) runs with flush-to-zero on, and a D1 result can then depend on which worker ran the job, against R-115 and R-116. R-08 forbids thread-local state that affects results, but the environment is not mentioned.
*Fix (applied, new R-184; R-59 amended):* the audio environment MUST be set by a scoped guard that restores the previous environment at the end of every render call; every job and continuation MUST start in the default environment (round to nearest, no flush-to-zero), which the job runner asserts in Debug and Test builds; D1 code MUST NOT change the environment.

**M10. D1 ("identical everywhere") is claimed for outputs that carry clocks, random identifiers or timing-dependent parts.** *Location:* R-115 table, R-116, R-121, R-122; SPEC-010-R-15 and SPEC-010-INV-08; SPEC-020-R-04, R-41, R-46.
D1 lists "journal records" (which contain wall-clock times and a random session ID, SPEC-020-R-04 item 3, R-41) and "native serialisation bytes" (whose package contains save stamps such as the last-modified date and, by SPEC-010-R-15, a thumbnail that is present only if a layout of that revision happened to be complete, and whose pixels are raster output, D2). R-116 forbids any D1 output from depending on timing, so the claim is false as written, and R-T11 would fail.
*Fix (applied, new R-185; R-115 amended):* D1 is defined over each output's **canonical comparison form**, which excludes a declared, closed list of variable fields: wall-clock times, journal session IDs and other OS-random identifiers (R-121), save stamps (SPEC-020-R-115), and the native package's thumbnail part (SPEC-010-INV-08 already runs its byte-identity tests without it). For native files D1 applies to the content parts and the content digest (SPEC-010-R-14), as SPEC-010-INV-08 states.

**M11. The seeded deterministic test executor is under-specified.** *Location:* R-48 item 3, R-T04.
The prompt asks for testability "including the seeded test executor". R-48 item 3 does not say (a) which pseudo-random generator drives it (without a specified one, a seed does not reproduce across platforms or standard-library versions, since `std::` distributions are implementation-defined); (b) whether E-side events (new commits, publications, supersession and cancellation by a newer revision, posted continuations) are interleaved with jobs, which is where staleness bugs live: as written only the *job* order is permuted; (c) what it cannot find (it runs one thread, so it does not detect data races or ordering bugs, which R-T03 and R-T02 cover); (d) what a failing run must record.
*Fix (applied, new R-186):* the executor draws every choice from SplitMix64 (R-121) seeded by the test; at every job boundary and checkpoint it chooses among: run a runnable job slice, deliver a pending E continuation, apply the next scripted commit (which publishes and triggers supersession), or set a token; it respects only the guarantees of §5.4; it records the seed, the build identifier and the trace of choices; a failing seed is reproduced from that trace and shrunk; its limits are stated.

**M12. The log-privacy canary test does not run on the flavour that ships, and misses some exits.** *Location:* R-T13, R-114, R-85, R-105.
R-T13 runs "the full test suite … with detailed logging on", which is the **Test** flavour; R-114 lets Debug and Test builds contain a clear-text path, so a passing R-T13 says nothing about the Release code. It also does not cover the "Copy details" text of R-85, error descriptions rendered for the user, standard-library exception messages that embed paths (e.g. file-system errors) passing through R-105, the stall detector's records, or Unicode normalisation and JSON `\u` escaping of canaries.
*Fix (applied, R-T13 amended):* run a canary scenario set on the **Release and Release-checked** binaries (detailed logging on) as well as the Test suite with the developer setting off; add those exits; search for NFC and NFD forms, JSON-escaped and UTF-16 forms, and the first 8 characters of every canary (to catch truncation).

**M13. 35 requirements have no named test.** *Location:* §9 (R-T24 requires a link for every requirement but the list does not provide one).
Mechanical check of the brackets in §9: R-01 to R-04, R-08, R-10, R-11, R-21 to R-24, R-31, R-33, R-46, R-49, R-50, R-60, R-62, R-65 to R-69, R-75, R-77, R-80, R-89, R-91 to R-94, R-98, R-113, R-140 and R-158 are not named by any test.
*Fix (applied, new tests R-T25 to R-T29 covering all of them and the requirements added in v0.2).*

### Minor findings

**m1. Header and dependency versions are out of date.** *Location:* header "Depends on", §2, §10.2. SPEC-010 is now v0.3 and SPEC-021 v0.3, both Reviewed (agent); SPEC-002 cites both as v0.2 Draft. The cited SPEC-010 requirements (R-41 step 8a, R-48, R-50, R-52) are unchanged in substance in v0.3, and SPEC-010-R-02 now states that all file operations run off the UI thread, which answers part of C-03. *Fix (applied):* header and §2 updated; C-02 and C-03 marked as partly answered.

**m2. Terminology for E.** *Location:* §4. SPEC-001 says "writer context", SPEC-020 "editing thread", SPEC-010 and ARCHITECTURE "UI thread". §4 names only "writer" and "owner thread". *Fix (applied):* §4 lists all four names as synonyms of E.

**m3. The threading table contradicts R-66 for foreign callbacks.** *Location:* R-02 ("F: allocate: no") against R-66 (only time-critical callbacks may not allocate) and R-04 (F may `post`, which normally allocates). *Fix (open):* "no for time-critical callbacks (MIDI input, audio device); yes otherwise".

**m4. Wrong cross-references.** R-53(c) says "retired under R-56" (should be R-57); R-39 says "holds no lock, R-73" (should be R-70); "SPEC-12x" (crash reporting is SPEC-123 in the ROADMAP catalogue); "a later SPEC" for scripting (SPEC-110); R-170 and R-171 name benchmarks "B-EDIT" and "B-SCROLL", which do not exist (BENCH-T §1.3 has B-EDIT-1 to B-EDIT-3 and B-RENDER-1). *Fix (applied).*

**m5. R-39 inline execution has no depth bound.** Running a higher-priority job inline inside a suspended one can nest repeatedly and overflow the 2 MB worker stack (R-129, R-131). *Fix (open):* bound inline nesting (e.g. depth 4), after which the continuation form is mandatory.

**m6. The bulk lane's wait for the journal is a blocking wait.** *Location:* R-64. It blocks a bulk-lane thread for up to 2 s, delaying exports of other documents, and contradicts the spirit of R-89 and R-152. *Fix (open; partly covered by R-177):* express the wait as a dependency of the replace step on the journal lane's acknowledgement, with a timer.

**m7. SPEC-020's immediate-flush triggers have no runtime mechanism.** SPEC-020-R-52 asks for immediate flushes on focus loss, before loading a plug-in, before a save or export and on OS suspend. SPEC-002 covers only idle (R-04) and OS session end (R-146). *Fix (open):* a non-blocking `requestFlush()` on the journal lane, callable from E and F.

**m8. The first journal base is scheduled too low.** R-36 puts "journal checkpoint serialisation" at Background; but SPEC-020-R-128 holds every record in the queue until a journal's **first** base is durable, so a starved first base widens the window of unprotected edits after opening. *Fix (open):* the first base of a journal (and a fresh base after SPEC-020-R-53's recovery from a write failure) at Preparation.

**m9. Digest records on the journal I/O thread.** SPEC-020-R-59 computes a canonical serialisation of a whole snapshot "on the I/O thread", which would delay journal flushes against R-63's isolation of the journal lane. *Fix (open; other side):* SPEC-020 should say the digest is computed by a Background job and only appended by the journal lane; SPEC-002 should list it in R-36's Background row.

**m10. The stall detector needs a second thread, which single-threaded mode does not have.** R-148 against R-149 and R-T12. *Fix (open):* in single-threaded mode the loop measures each continuation and slice when it returns, and reports after the fact.

**m11. Waiting on a once-cell.** R-21 lets non-E readers wait "with helping (R-44)", but a once-cell computation in progress on another thread is not a job, so there is nothing to help with; and if that computation is cancelled, the waiters must be woken and one of them must compute. *Fix (open):* make "compute it yourself" the rule for every context, or specify wake-up on abandonment.

**m12. Handle-age tracking (R-19) has a cost.** Tracking the age of every handle conflicts with SPEC-001-R-194 (acquisition allocates nothing). *Fix (open):* track the snapshot revision per job and per long-lived holder (cache, view), not per handle.

**m13. Starvation rule (b) of R-37 ignores Preparation and one-worker pools.** With one worker (Low Resource on ≤ 7 logical processors by R-47's formula, or any 2-core machine) rule (b) never applies, and only ageing protects Bulk work. *Fix (open):* state the one-worker bound explicitly and include Preparation in (b).

**m14. Hazard-slot registration.** R-17 assumes "the number of readers is small and known", but the pool is resized at run time (R-47) and IO and LOG threads are readers. *Fix (open):* slots are registered when a runtime thread starts and released when it ends; F contexts cannot acquire (as R-02 already says).

**m15. Revision check of the large-edit path and commits that are not steps.** During the "working…" state a save can commit save stamps (SPEC-020-R-115) and SPEC-020-R-134 allows commits with no step; either makes R-49's "revision still *r*" check fail spuriously. *Fix (open; `[confirm]` SPEC-021 and SPEC-020):* compare against the last revision with a history-visible change, or apply the result as a rebasable transaction (SPEC-001-R-175).

**m16. Provisional ID remapping must be deterministic.** SPEC-021-R-203 promises a result identical to running on E, including IDs (SPEC-021-R-002). This holds only if E replaces provisional IDs in a defined order (e.g. order of first appearance in the primitive list). *Fix (open):* state it in R-49 as a D1 rule.

**m17. "Nested progress state" (R-05) may be read as a nested event loop**, which R-04 forbids. *Fix (applied, in R-178):* it is a UI state driven by continuations, not a nested loop.

**m18. Floating-point formatting and own mathematics functions.** R-120 relies on `to_chars`/`from_chars` semantics; on macOS the standard library's floating-point `to_chars` depends on the deployment target `[confirm]`. If a fallback library is needed (several permissively licensed ones exist), it must be registered in `DEPENDENCIES.md` first. Likewise R-118's own transcendental functions must be written afresh from public numerical methods or come from a registered permissive library, never from copyleft mathematics libraries. *Fix (open):* a sentence in R-118 and R-120.

**m19. Build-time tools are not in the register.** Thread, address and undefined-behaviour sanitizers, the RT-trap tooling (an interposing allocator, or the LLVM project's real-time sanitizer, if chosen) and fuzzers are build-time tools; `DEPENDENCIES.md` policy item 4 asks for them to be recorded as "not shipped". *Fix (open; coordinator's register).*

**m20. Hazard pointers and patents.** For the record: the technique was the subject of a U.S. patent application by IBM filed in December 2002, reported (Wikipedia, "Hazard pointer") as abandoned in 2010; read-copy update's early patents date from the 1990s and are past their 20-year term. Nothing here is a legal conclusion and I could not verify the application's status at the patent office. *Fix (open):* the coordinator may note it in `LEGAL_RISKS.md`; no owner action proposed.

**m21. Inventory claims.** R-102 relies on COM-029 ("signing key never in logs") without claiming it; R-86 is the runtime side of COM-030 (crash detection) and COM-008; R-36's Bulk class schedules PLY-112 (video rendered in the background). *Fix (applied):* added as supporting items in the header.

**m22. Worker cap against the determinism test.** R-47 caps the pool at 16, while R-115 and R-T11 test up to 64 workers. *Fix (open):* say that tests override the cap.

**m23. Stall-detector stack samples.** R-148's stack samples in Release-checked builds should be module plus offset only (COM-031), like crash reports. *Fix (open).*

**m24. Wait-free publication depends on the processor.** An atomic exchange is a single instruction on x86-64 and on arm64 with the large-system extensions (all Apple-silicon Macs); elsewhere it can be a retry loop, which is lock-free but not wait-free. *Fix (open):* note it in R-14; the targets are unaffected.

---

## 3. Interface check with SPEC-001, SPEC-010 and SPEC-020

| Interface | SPEC-002 v0.1 | Other side | Agreement | Which side should change |
|---|---|---|---|---|
| Single writer | one E per process (R-03) | SPEC-001-R-174 (one writer, one open transaction per document); ARCH-R-31 | agrees (SPEC-002 is stricter) | none |
| Snapshot publication before notification | R-13, R-24 | SPEC-001-R-170, R-177 (subscribers get summaries in commit order, with the snapshot) | agrees; coalescing is the subscriber's, which SPEC-001-R-177 allows ("enqueuing") | none |
| Acquisition cost | R-160 ≤ 1 µs uncontended | SPEC-001-R-194 ≤ 1 µs, no allocation | agrees; R-19's handle tracking must not allocate (m12) | SPEC-002 (m12) |
| Reclamation off the writer | R-26, R-27 | SPEC-001-R-185; ARCH-R-32; SPEC-020-R-35 (pruned history freed in the background) | agrees | none |
| Long transactions on E | R-07 (≤ 50 ms) | ARCH-R-58 item 4 (≤ 100 ms), SPEC-001-R-192/193 (≤ 500 ms), SPEC-020-R-118, R-126 ("working…" instead of freezing) | **disagreed** | SPEC-002 (M1, applied) |
| Undo history pins snapshots? | R-33 assumes inverses, not snapshots | SPEC-020-R-04 ("MUST NOT store a full copy"), R-33 (unshared size) | agrees; C-01 can be closed | SPEC-002 (C-01 closed in v0.2) |
| Journal enqueue from E | R-63; §5.6 | SPEC-020-R-51 (E only enqueues), R-52 (serialise and write on the I/O thread), R-54 | agrees | none |
| Journal flush triggers | R-04 idle, R-146 | SPEC-020-R-52 (focus loss, before plug-in load, before save or export, suspend) | gap | SPEC-002 (m7) |
| First base and record hold-back | R-36 Background | SPEC-020-R-128 | gap (priority) | SPEC-002 (m8) |
| Digest records | not mentioned | SPEC-020-R-59 ("I/O thread") | conflicts with R-63's isolation | SPEC-020 wording (m9) |
| `SaveIntent` before replace | R-64 (bulk lane waits ≤ 2 s) | SPEC-010-R-41 step 8a (≤ 2 s); SPEC-020-R-60 step 3 | agrees on order and deadline; mechanism should be a dependency | SPEC-002 (m6) |
| Save notifications and save stamps | not assigned | SPEC-010-R-41 step 12, R-72; SPEC-020-R-27, R-115, R-132 | **gap** | SPEC-002 (M2, applied); SPEC-010 wording: say "posted to E" in R-41 step 12 and R-72 |
| Validator before save | R-93 (on W, in the save job) | SPEC-010-R-41 step 2, R-02, R-48 | agrees; C-03 partly closed | none |
| Close with save in progress | R-41, R-144 | SPEC-010-R-50 (wait); SPEC-020-R-62 (`Close`, then delete) | **order undefined, data-loss risk** | SPEC-002 (M3, applied); SPEC-010-R-50 should add "if the save fails, the close is cancelled" |
| Quit deadline | R-145 (10 s, then journals left for recovery) | SPEC-020-R-62 ("quitting closes every document this way") | agrees once R-178 applies: an unfinished close leaves the journal, which is recoverable | none |
| Crash path never saves | R-86 | SPEC-020-R-98 (≤ 1 s loss), SPEC-010-R-41 | agrees | none |
| Recovery scan at start-up | R-141 step 6 (Preparation job, result to E) | SPEC-020-R-63 (before opening any document), R-95 (≤ 20 ms) | agrees, provided documents passed on the command line wait for the scan's result (a dependency) | SPEC-002 (stated in R-141 as amended) |
| Large edits | R-49 | SPEC-020-R-117 ("working…", Undo off), SPEC-021-R-203, ARCH-R-58 | agrees except m15, m16 | SPEC-002 (m15, m16) |
| OS randomness for identifiers | R-121 (session IDs, temp names, UUIDs) | SPEC-020-R-41, SPEC-001-R-217, SPEC-010-R-27 | agrees; D1 comparison must exclude them | SPEC-002 (M10, applied) |
| Native bytes determinism | R-115 D1 "native serialisation bytes" | SPEC-010-INV-08, R-15 (thumbnail excluded from byte-identity tests) | **disagreed** | SPEC-002 (M10, applied) |
| Journal lock between processes | R-147 | SPEC-020-R-42 | agrees | none |
| Error codes | R-77 namespaced codes (`model.E-STALE`) | SPEC-001-R-179 bare codes (`E-STALE`) | compatible if SPEC-001's codes are the `model.` namespace | none (state the mapping in the registry, R-88) |
| Log privacy of step names | R-103 | SPEC-020-R-15, R-16 (content parameters marked and omitted from logs) | agrees: SPEC-020's "content" parameters map to R-103's sensitive types | none |

---

## 4. Clean-room hygiene (SPEC-000 §4)

- No name, structure or algorithm of MuseScore or any other notation program appears. The terms used (publication cell, hazard slot, once-cell, RT epoch, supersession key, executor, memory governor, E dispatcher) are general computer-science vocabulary or the author's own, each defined in §4 and traced to public literature where it has one.
- The only statements about current Jubelle come through the screened brief and are phrased as requirements or observations (FB §M, §Y).
- Every mechanism carries its reasoning and a public citation (Michael 2004; Fraser 2004; Hart et al. 2007; McKenney and Slingwine 1998; Blumofe and Leiserson 1999; Chase and Lev 2005; Lamport 1983; Sha et al. 1990; Bencina 2011; Steele et al. 2014; Monniaux 2008; IEEE 754; RFC 5424; JSON Lines; WebAssembly and Web Audio).
- No long quotations. `requestIdleCallback` (R-04) is the name of a public W3C browser interface; using the name for an abstract operation is harmless.
- The changes applied in v0.2 introduce no outside material; their sources are listed at the top of this review.

**Clean-room verdict: pass.**

## 5. Licensing (DEPENDENCIES.md)

- SPEC-002 needs no new shipped dependency; everything is implementable with the C++20 standard library (D-01) and the `platform` layer. Logging in JSON Lines can use D-06 (MIT); crash capture is D-27 (Apache-2.0), both already candidates.
- m18: a floating-point formatting fallback or a mathematics library, if needed, must be registered first (permissive licences need no owner approval under the policy; copyleft ones are not allowed).
- m19: build-time tools to be recorded as "not shipped".
- m20: patent note for hazard pointers (no owner action proposed).
- Nothing here needs an owner licensing decision.

## 6. Decisions for the owner

The questions Q-01 to Q-06 of SPEC-002 stand. This review adds one, written into SPEC-002 as **Q-07**: if a save fails while you are closing a score (or quitting), Jubelle cancels the close, keeps the score open with your changes, and shows the save problem (proposed: yes; the alternative, closing anyway, would rely only on the recovery data).

## 7. Disposition

| Finding | Severity | Status | Where in SPEC-002 v0.2 |
|---|---|---|---|
| M1 | Major | applied | R-07, R-49 amended; new R-176 |
| M2 | Major | applied | new R-177 |
| M3 | Major | applied | R-144, R-145 amended; new R-178; Q-07 |
| M4 | Major | applied | R-16 amended; new R-179; R-T02, R-T05 amended |
| M5 | Major | applied | R-71 amended; new R-180 |
| M6 | Major | applied | R-44 amended; new R-181 |
| M7 | Major | applied | R-78 amended; new R-182 |
| M8 | Major | applied | R-53, R-58 amended; new R-183 |
| M9 | Major | applied | R-59 amended; new R-184 |
| M10 | Major | applied | R-115 amended; new R-185 |
| M11 | Major | applied | R-48 amended; new R-186; R-T04 amended |
| M12 | Major | applied | R-T13 amended |
| M13 | Major | applied | new R-T25 to R-T29 |
| m1, m2, m4, m17, m21 | Minor | applied | header, §2, §4, R-39, R-53, R-170, R-171, §1.2, §10.2 |
| m3, m5 to m16, m18 to m20, m22 to m24 | Minor | **open** | listed in SPEC-002 §10.4 for the next revision |

Other-side changes recommended (not made; this review edits no other specification): SPEC-010-R-41 step 12 and R-72 should say that the notifications are posted to the editing context (M2); SPEC-010-R-50 should say that a failed save cancels the close (M3); SPEC-020-R-59 should compute digests in a background job, not on the journal I/O thread (m9).
