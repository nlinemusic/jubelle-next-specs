# Review R11 of SPEC-906 (provenance records and the similarity scan), v0.1 Draft

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-906-provenance-and-similarity-scan.md` v0.1 (Draft, 5 Dec 2026, session A-SPEC-906) |
| Reviewer | R11, fresh specification agent (ENV-A); prompt `sessions/2026-12-06-R11-review-SPEC-906.prompt.md` |
| Date | 6 Dec 2026 |
| Read | the specification in full; its commissioning prompt `sessions/2026-12-05-A-SPEC-906-provenance-similarity-scan.prompt.md` (with its additional clean-room rule); `CLEANROOM.md`; `PROVENANCE.md`; `LEGAL_RISKS.md` (LR-03 in particular); `DEPENDENCIES.md`; `DECISIONS.md`; `architecture/ARCHITECTURE.md` §8.12 (ARCH-R-59, ARCH-R-60), P8 and §15; `architecture/BENCHMARKS-AND-TESTING.md` §4; `ROADMAP.md` (§1 item 7, M01, the COM row of §7a); `FEATURE_INVENTORY.md` (COM items); `inputs/` (the brief's §2, §9, §10, §12; the owner's messages of 1 Dec); `specs/SPEC-000-process.md`; `specs/SPEC-901-test-strategy.md` (now v0.3: §5.1, §5.19, §5.22, §5.23, R-137, R-138, R-154, R-156, R-160 to R-162); the provenance-related requirements of SPEC-002 (R-115 to R-121, R-185) and SPEC-900 (R-18 to R-26) |
| Not read | anything outside `/home/claude/jubelle-next-specs`; the implementation repository and its guard script; any notation program's code. No web page was fetched: licence facts below are as the specification states them or from general knowledge, and are marked `[confirm]` |
| Outcome | **1 Blocker, 11 Major, 21 Minor.** The Blocker and all Majors are applied in SPEC-906 v0.2 (new IDs R-123 to R-134, PV-17, PV-18, INV-11, INV-12, T-906-19 to T-906-24, Q-906-13, Q-906-14, C-906-19 to C-906-21; existing numbers kept). One Minor (m5) applied; the other Minors are open. Status set to **Reviewed (agent)** (no Blocker remains). |

## 1. Summary

SPEC-906 is a careful, well-reasoned draft. It covers everything the commissioning prompt asked for: per-unit provenance records with spec pins by SHA-256, a session ledger, commit trailers, generated-asset fields with generator and seed, CI checks PV-01 to PV-16, the `specs/approved/` hash check, specification-level provenance, a multi-lane similarity scan with a report boundary enforced by a validator, triage classes, remediation by deletion and fresh rewrite, a taint register, a self-test with invented planted copies and a per-run canary, candidate techniques from the literature and candidate tools with their licences, all without choosing a tool or obtaining any corpus. Its clean-room hygiene is good: it contains no foreign code, its worked example is invented, and it names other programs only as projects.

The weaknesses are in the **clean-room argument at its edges** and in a few **checks that, as written, could never pass**:
- the VE's isolation is defined for storage and credentials but not for the **AI platform context** an AI operator works in (memory, cross-conversation search, shared projects), and it lets the **commissioning coordinator** be the operator, which either stops all commissioning (R-63 bans it from writing prompts afterwards) or opens a channel from foreign text into every later prompt (B1);
- the **prompts** written by the coordinator, the only channel from a contaminated class into implementation sessions, are excluded from the scan and have no content rule (M1);
- the taint register does not catch **reviewers and other sessions that saw a flagged region** before it was flagged (M2);
- the **canary** proves the pipeline but not that the real corpus index was searched, and T-906-10 contradicts the mechanism (M3);
- the coordinator can **commit on an agent's behalf** without any check that the committed bytes are the agent's (M4);
- implementation sessions' **web access** is unrecorded, and code from Q&A sites or blogs is not addressed (M5);
- PV-05, PV-06, PV-11 and PV-14 each have a case with **no way to pass** under "fail closed, no waivers" (M6, M7, M8);
- the **legacy Jubelle code** (G2) needs a defined scope (secrets, the owner's private material, owner-specified text that legitimately recurs) (M9);
- the **calibration** and the **VE operation** are heavier than a one-person, low-budget project can carry at M01 and assume the owner can run things (M10);
- pins record the status at copy time but not whether **that exact version** was reviewed (relevant now: consistency revisions bumped reviewed specifications without a new review) (M11).

## 2. Findings

Severity: **Blocker** (the clean-room argument or the process fails as written), **Major** (a real gap, inconsistency or impracticality that must be fixed before implementation relies on it), **Minor** (clarity, consistency or polish).

### Blocker

**B1. The VE is not isolated at the level where an AI operator actually works, and the commissioning coordinator may be the operator.** *Location:* R-21 (ENV-V, last sentence), R-61 items 4 and 7, R-63, R-112, Q-906-02; P5.
- R-61 isolates storage, credentials and network, and item 7 says an operator's transcript "is not shared with any" session. But the AI service this project uses offers **cross-session features**: account or project memory, search over past conversations, project knowledge files shared by every session in a project, and shared cloud workspaces. An AI operator that reads foreign code inside such a context leaves that text (or a summary) where later specification, implementation or coordinating sessions in the same account or project can reach it, without anyone "sharing" a transcript. Nothing in the specification forbids running the operator in the same context as authoring sessions, and that is the path of least effort.
- R-21 and R-63 allow ENV-C and ENV-C2 to operate the VE (following ARCH-R-60's example). But R-63 also says an operator must never afterwards write "authoring prompts" (other than the rewrite template). The coordinator is the only role that writes prompts and commissions sessions (`CLEANROOM.md` §3). So either the coordinator operates once and the project can no longer commission anything, or the rule is quietly broken and every later prompt is written by a session that has read the matched foreign text, which is exactly the channel P5 and R-92 try to close.
- An AI operator necessarily sends what it triages (our code and the corpus side) to the AI service, which contradicts R-112 ("no … triage step MAY send our code … or any part of the corpus to a service outside the VE") and R-61 item 4 ("during a scan, [no network]"). The specification does not say whether an AI operator is allowed at all.

*Why Blocker:* as written, the most natural deployment (the coordinator operating the VE in its usual project) breaks the separation that the whole scan exists to evidence, and the rules that would prevent it contradict each other.

*Fix (applied):* new **R-123** (separate AI context for any AI operator: its own account, workspace or project, memory and conversation search unreachable from and to every other session, no shared files; recorded in the ledger by identifier only; the AI-service exception to R-112 and R-61 item 4 named and subject to the owner's approval); new **R-124** (the operator is a dedicated ENV-V session or person, never a session that commissions sessions or writes prompts; a coordinator session that has operated stops coordinating); authoring prompts forbid consulting past conversations or memory (R-123); R-21, R-61 item 7, R-63 and R-112 amended to refer to them; new INV-11; new owner question **Q-906-13** (who operates, in which context; whether the AI-service exception is accepted). ARCH-R-60's example ("for example the coordinator") is still satisfied in substance: ENV-V is excluded from authorship exactly as the coordinator is. **Other documents:** ARCH-R-60's example should be reworded at its next revision to "a dedicated verification session (never the session that commissions agents)"; `PROVENANCE.md` should record the context separation when ENV-V is added (C-906-02).

### Major

**M1. The coordinator's prompts are an unscanned, unconstrained channel into implementation sessions.** *Location:* R-23, R-55 (exceptions), R-92 (only rewrite prompts are templated), §5.3 table.
The coordinator classes (ENV-C read MuseScore source; ENV-C2 is treated alike) write every ENV-I prompt. `CLEANROOM.md` §3 keeps them out of normative specification text, but a prompt can carry code, pseudo-code, identifier names or "do it like this" design hints, and those reach implementation sessions directly. R-55 excludes the provenance files, and therefore `provenance/prompts/`, from the scan subject, and no rule limits what a prompt may contain. The same holds for process documents of kind `process`.
*Fix (applied):* new **R-125** (content rule for prompts written by a coordinator class: task, pins, requirement IDs, permitted inputs and limits, procedures and locations only; no code, pseudo-code or design guidance) with check **PV-17** (code-like content in stored prompts fails unless an untainted ENV-I or ENV-A reviewer records that it is not design content); R-55 amended so stored prompts and process documents are part of the scan subject (all lanes that apply); T-906-19.

**M2. Sessions that saw a flagged region before it was flagged are not tainted; rewriter and reviewer freshness is not checkable.** *Location:* R-88 items 3 and 4, R-89, R-91, INV-06.
R-89 marks only the original author (`authored-flagged-region`) and people who look in the VE. A code reviewer who reviewed the original commit, a reviser who later edited the same function, or any session that read the file between its introduction and its deletion has seen the flagged text, yet may be chosen as the "untainted" reviewer of step 4. "Fresh" in step 3 is asserted, not checked.
*Fix (applied):* new **R-126**: when an F2 or F3 finding is decided, every session with a history entry on the unit between the commit that introduced the region and the deletion commit is recorded as `viewed-flagged-region` automatically; the rewriter and the step-4 reviewer MUST be ledger entries created after the deletion commit with no earlier history on the unit; PV-05 checks both. R-88 and R-89 refer to it; T-906-20.

**M3. The canary does not prove that the real corpus was searched; T-906-10 contradicts the mechanism.** *Location:* R-106, R-97, T-906-10, T-CAN.
The canary's twin is inserted into a copy of the corpus index, so a run against an empty, truncated or wrong index (only G1 loaded, a group missing, a stale corpus version) still finds the canary and can report "no match". T-906-10 expects a run with "the corpus copy's index deliberately emptied" to end `error`, but the twin is inserted into that same copy, so the canary is detected and the run would not end `error`.
*Fix (applied):* new **R-127**: inside the VE, every run checks index integrity (per corpus item, the fingerprint count and an index digest recorded when the corpus version was indexed) and a **corpus self-recall** sample (randomly chosen corpus files, transformed by the R-103 transformations, scanned against the index must be found); results leave only as pass or fail and counts; failure makes the run `error`. R-97, R-106 and T-906-10 amended; T-906-21; target T-IDX in §8.

**M4. The coordinator may commit on an agent's behalf with no check that the bytes are the agent's.** *Location:* R-24, R-25, PV-06; the current convention "the coordinator commits" (`CLEANROOM.md`, session prompts).
A coordinator-class session that resolves a conflict, adjusts a line or "tidies" before committing becomes an unrecorded author of code, which Table 2 forbids, and PV-06 cannot see it because the trailer names the agent.
*Fix (applied):* new **R-128**: every authoring session's hand-back lists each file it created, changed or deleted with the resulting SHA-256; a commit carrying `Jubelle-Committed-By` MUST change exactly those files to exactly those bytes; conflict resolution is done by an ENV-I session; check **PV-18**; INV-12; T-906-22.

**M5. Implementation sessions' web access is unrecorded, and code from outside sources other than the corpus is not addressed.** *Location:* R-12, R-14, R-21 (ENV-I permitted inputs), R-60 ("SHOULD be given").
An ENV-I session that searches the web may open a notation project's source page, or copy a snippet from a Q&A site or blog (often under a share-alike licence such as CC BY-SA, or under no stated licence). The only detection is self-reporting (R-14) and, for GPL notation code only, the scan. The deny-list is only a SHOULD in prompts.
*Fix (applied):* R-60 changed to MUST be included in every authoring prompt; new **R-129**: hand-backs list every URL fetched and every web search made; PV-18 checks them against the deny-list; no code is copied from any web source except examples in the documentation of a registered dependency used under that dependency's licence; any other external code is a third-party component that goes through the register (R-36). T-906-23.

**M6. Fail-closed checks with no way to pass after an honest mistake or an F2/F3 finding.** *Location:* Table 3 (PV-05 row), R-27, R-24/PV-06 at MILESTONE, R-14 (deviation review undefined), R-49, R-51.
(a) The PV-05 row fails when "a unit has history from a session with … a taint entry for that unit". After any F2 or F3 finding the original author's (pre-taint) history entry stays in the append-only history, so the unit fails PV-05 for ever, even after remediation. R-89 and INV-06 say "later" / "after that entry"; the table does not. (b) An attribution mistake that reaches the main branch (a missing trailer, a wrong class in a ledger entry) can never be corrected: R-27 freezes the fields, history is not rewritten without the owner, and there are no waivers; PV-06 at MILESTONE then fails for ever. (c) PV-05 fails on an "unreviewed input deviation", but nothing says who reviews a deviation or which outcomes let it pass.
*Fix (applied):* PV-05 row aligned with R-89 and INV-06; new **R-130** (correction entries: appended, never edited, written by the coordinator, each naming the commit or field corrected, the corrected value and the reviewer; checks read the corrected value; a correction may never change a class to a permitted one for content already authored, which instead goes to R-88-style review); new **R-131** (a deviation is reviewed by the owner or an untainted ENV-A or ENV-I reviewer named in the ledger, with outcome `no-effect` or `remediate`; `remediate` triggers a re-authoring of the affected units by R-88's steps 2 to 5). T-906-24.

**M7. PV-11 fails on the project's own process files.** *Location:* R-41, R-60, PV-11.
The deny-list required by R-60 consists of the deny-listed addresses, and R-60 asks for it to be copied into prompts stored in `provenance/prompts/`: PV-11 item 4 would fail on both. Process documents and prompts that discuss licence policy contain phrases of the GNU licences' notices (item 2). These are tracked files outside R-41's exclusions, so the check could never pass.
*Fix (applied):* R-41 amended: items 2 and 4 do not apply to units of kind `process` and `provenance` (which the scan now examines, M1); the deny-list file is named in R-60 and is of kind `provenance`.

**M8. PV-14 can never pass: the committed report contains per-run results.** *Location:* R-19, PV-14.
R-19 puts "tests with latest results per platform" and "open scan findings" into the committed `provenance/REPORT.md`, and PV-14 fails when the committed report differs from a fresh generation. The results of the run that checks the change are not known when the change is committed, so the report is always one run behind.
*Fix (applied):* R-19 amended: the committed report holds only facts derived from committed files; results per platform and scan status are added in a report generated per CI run as an artefact (not committed), and PV-14 compares only the committed part.

**M9. The legacy Jubelle code (G2) is added to the corpus without a defined scope or handling.** *Location:* R-56 (G2), R-59, R-76, Appendix B (`group`, reason vocabulary).
The legacy repository is not only MuseScore-derived code: it may hold credentials or CI secrets, the owner's own scores and documents (private material that SPEC-901-R-121 keeps on the owner's machine or an owner-approved place), and user-visible text the owner wrote in requirements (menu labels, messages) which our product must legitimately reproduce, so L-TXT would flag it at every gate. G2 also overlaps G1, but a finding carries a single group. The credentials used to read the legacy repository are not constrained.
*Fix (applied):* new **R-132** (G2 scope: source code, build files and the legacy implementation notes only; no secrets, signing material, CI secrets, owner scores or other private files; read-only access used only in a set-up window and not kept; the owner's approval names the branches and paths); R-76 gains source (e) text the owner wrote in `inputs/` and text of the approved specifications (owner-specified wording); reason code `owner-specified-text`; Appendix B `group` may list several groups.

**M10. Practicality for a one-person, low-budget project: the M01 calibration is large, and the VE options assume someone the owner does not have.** *Location:* R-62, R-96 item 1, R-102, R-104, §8.
Before any engine code is merged (R-96), R-102 and R-104 require a 20,000-line invented pseudo-foreign code base, 30 independent re-implementations by different sessions and 1,000 synthetic validator reports; this is a substantial amount of AI usage on a project that has repeatedly hit usage limits, spent on throwaway code before the first useful line. R-62's option (a) "a virtual machine on a computer the owner controls" needs someone to install and run it, and the owner does not run commands (SPEC-901-R-156, FB §U); none of the options says what the owner must actually do.
*Fix (applied):* new **R-133** (staged calibration: an M01 minimum of at least 5,000 lines with at least 60 % C++, 10 independent re-implementations and 200 synthetic validator reports, with the same targets; the full sizes of R-102 and R-104 by the first Testing release; the owner may bring them forward); R-102, R-104 and R-107 refer to it; R-62 amended: each option states who does the work and what the owner does, and the owner's part is limited to decisions, approvals and, where the VE is on the owner's machine, permission for an agent to operate there (as SPEC-901-R-156 (B)); Q-906-02 reworded.

**M11. Pins record the status at copy time, not whether that exact version was reviewed.** *Location:* R-28, R-30, R-118, §7.2.
Specifications in `Reviewed (agent)` status are being revised by later sessions without a new review (for example consistency revisions such as A-XREF-1, which moved SPEC-901 to v0.3 and kept the status). A pin then cites "Reviewed (agent)" for text no reviewer has seen, which weakens the evidence that implementation follows reviewed specifications. Whether such revisions may keep the status is a process decision, not this specification's; but the fact must be recorded and visible.
*Fix (applied):* new **R-134**: each pin records `reviewed_version` (the last version a review covered, with the review file) and, if the pinned version is later, the revising sessions; PV-03 reports such pins (warning at PR; at MILESTONE and RELEASE a failure unless the owner's answer to **Q-906-14** allows consistency revisions, or a review covers the version); the specification ledger (R-117) carries the same field.

### Minor

**m1. Outdated versions of companion specifications.** *Location:* header "Depends on", §2. SPEC-901 is now v0.3, SPEC-001 v0.3, SPEC-010 v0.4 and SPEC-900 v0.3 (consistency revision A-XREF-1, running in parallel). *Fix:* cite the current versions at the next revision, and recheck the cited requirement numbers. Open.

**m2. SPEC-901 has two requirements numbered R-162** (linked-passage overlays, added in 0.3, and "claims cite runs"). SPEC-906 cites R-162 for "claims cite runs" (R-48, R-99), which is now ambiguous. *Fix:* cite "SPEC-901-R-162 (claims cite runs)" until SPEC-901 renumbers. **Other document:** SPEC-901 should give the overlays requirement a new number (for example R-163). Open.

**m3. BENCH-T §4 item 3 says the scan must report "no unreviewed match";** SPEC-901-R-138 and SPEC-906 R-97/R-98 require "no match" (every F2/F3 closed, not merely reviewed). SPEC-906 is right and consistent with SPEC-901. **Other document:** BENCH-T §4 item 3 should say "reports 'no match' (SPEC-906 R-97)". Open.

**m4. ENV-C2 is described as having read MuseScore source.** *Location:* R-22 reasoning ("the coordinator classes read MuseScore source in the past"). `PROVENANCE.md` says ENV-C2 is "not known to be contaminated, but treated like ENV-C". *Fix:* "ENV-C read MuseScore source; ENV-C2 is treated alike". Open.

**m5. Appendix C token count.** The normalised stream has **25** tokens (the closing brace is the 25th), giving **21** five-token k-grams, not 24 and 20. The winnowing walk-through over the 20 illustrative hashes is otherwise correct (checked window by window). *Fix (applied):* the counts corrected and the illustration said to use the first 20 k-gram hashes.

**m6. Merge and squash commits.** *Location:* R-24, PV-06. Merge commits have no content of their own; squash merges on a hosting service may drop or rewrite trailers. *Fix:* state that merge commits without content changes are exempt, and that squash merging is either disabled or required to keep every trailer of the squashed commits. Open.

**m7. Full git history in CI.** *Location:* R-31, PV-03, PV-06 at MILESTONE. CI checkouts are often shallow by default, so history-dependent checks would end `error`. *Fix:* require a full-history checkout for those jobs. Open.

**m8. One finding may match several groups** (G2 contains MuseScore-derived code that is also in G1). *Fix (applied with M9):* Appendix B `group` became a list. Closed through M9.

**m9. PV-13 false positives.** The claims list will meet ordinary words ("a clean checkout" is R-43 item 4's own wording for the `command` field; "original" in "original author session"). *Fix:* apply PV-13 only to the free-text fields (`human_contribution`, `notes`, report prose) and keep the phrase list versioned with examples of accepted and rejected wording. Open.

**m10. The licence identifier before Q-906-08 is answered.** R-10 makes `licence` mandatory and points to a notice the owner has not chosen. *Fix:* state that `LicenseRef-JubelleNext-Proprietary` is used from the start with a placeholder notice text marked "pending the owner's decision Q-906-08", so PV-02 can pass. Open.

**m11. Runtimes of candidate tools and of our own checker.** The checker is a Python script (Python: PSF-2.0, which is permissive but not on `DEPENDENCIES.md`'s allowed list, so it falls into a gap of the policy; SPEC-901 review R7 m12 raised the same point); Dolos runs on Node.js (MIT `[confirm]`); PMD CPD and JPlag need a Java runtime (OpenJDK is published under GPL-2.0 with the Classpath Exception `[confirm]`), which under the conservative policy needs the owner's approval even when only used in the VE. *Fix:* add these runtimes to Table 5 and to the VE registration rule (R-113); the coordinator classifies PSF-2.0 in the policy. New item **C-906-19** (applied as a confirm item only).

**m12. Tool licence facts.** As stated in Table 5: Dolos MIT, JPlag GPL-3.0, SCANOSS engine GPL-2.0 (pages read by the author); PMD "BSD-style" and jscpd MIT (not fetched). From general knowledge only (not verified, no page fetched by this reviewer): Dolos lists C and C++ among its supported languages `[confirm]`; SourcererCC has been published under GPL-3.0 `[confirm]`; PMD's licence file is a BSD-style licence with some Apache-2.0 parts `[confirm]`. None of these changes a policy status in Table 5 except SourcererCC (would become "owner's approval" if GPL). *Fix:* keep all `[confirm]`; re-verify each against the exact version before registration (policy item 1). Open (C-906-10 stands).

**m13. The canary pool and the calibration corpus are inside the subject.** Both are `data` units of the implementation repository, so the canary twin added to the corpus copy also matches the canary pool's own file in the subject, and the calibration corpus is scanned against the real corpus at every gate. *Fix:* the validator removes every candidate whose subject side lies in the canary pool when it removes the canary finding; the calibration corpus stays in the subject (it should be scanned, being written by AI sessions). Open.

**m14. Specification text deserves a SHOULD, not a MAY.** *Location:* R-122. Specifications are the only input to code and are written by AI sessions; scanning them (and the stored prompts in `sessions/`) with L-TXT, L-ID and L-TOK at RELEASE gates is cheap once the scan exists. *Fix:* R-122 to SHOULD at RELEASE gates. Open (prompts in the implementation repository are now in the subject through M1).

**m15. Interface names in the rewrite template.** *Location:* R-92. The names and signatures "the remaining code expects" may themselves be identifiers that L-ID flagged as distinctive foreign identifiers. *Fix:* identifiers flagged by L-ID in the finding are replaced by neutral names (by a tool, in the remaining code) before the template is filled. Open.

**m16. The deleted text stays in git history and in hosting-service discussions.** *Location:* R-83, R-88 item 3, Q-906-11. For F3 findings the reproduced text remains reachable by any later session with full history, and pull-request discussions on the hosting service may quote it. *Fix:* extend Q-906-11 to F3 findings; tell every ENV-I session not to inspect the history of finding regions or their review discussions; record that a rewriter's checkout is history-less and that its prompt forbids fetching history. Open.

**m17. The owner as the deciding human.** *Location:* R-86. The owner is a composer, not a programmer, and cannot judge token similarity from report fields; "deciding" will in practice mean accepting the operator's proposal. *Fix:* make it explicit that an F2 or F3 proposal goes to remediation without waiting for the owner (remediation is cheap and safe), and that the owner's decision is needed only to downgrade a proposal or to accept a batch of F0/F1 proposals; ask the owner to confirm (extends Q-906-05). Open.

**m18. A single unparseable file makes the whole gate "not run".** *Location:* R-69, R-70. *Fix:* when the language tokenizer fails on a file, the generic tokenizer is used for L-TOK and the file is listed with reason `parser-failure`; only a file that no lane examined makes the run "not run". Open.

**m19. INV-04 (corpus confinement) has no test.** *Fix:* map INV-04 to the operator's set-up checklist (recorded per set-up window) and to L-HASH whole-file matches in the scan; add it to T-906-16. Open.

**m20. Hand-backs as evidence.** R-20 item 10 stores the hand-back "where stored"; with M4 and M5 the hand-back carries the file manifest and URL list, so storing it becomes mandatory for authoring sessions (applied as part of R-128 and R-129). The remaining point, that the platform session identifier (R-20 item 7) is the strongest independent evidence that a session existed, deserves a SHOULD. Open.

**m21. Records outside this specification still to be updated** (no edit made here): `PROVENANCE.md` session log shows A-SPEC-906 as "running"; `FEATURE_INVENTORY.md` COM-013, COM-015, COM-047, COM-048 still show `M?` (C-906-17); SPEC-901 R-137 item 8 and §10's SPEC-906 row (C-906-16). Open, for the coordinator.

## 3. Checks requested by the prompt

1. **Completeness against the prompt.** All four items are covered (records §5.1 to §5.8; scan §5.9 to §5.15; techniques and tools §5.16 and §5.17, nothing chosen; spec-level provenance and the `specs/approved/` check §5.5 and §5.18). Gaps: the AI-platform context of the VE (B1), prompts as a channel (M1), the coordinator's commits (M4), web access (M5), G2 scope (M9), reviewed-version of pins (M11). All applied.
2. **Soundness of the clean-room argument.** With B1, M1 to M5 and M9 applied, the records and the scan give a reviewer a checkable chain: every file belongs to a unit; every unit cites the exact reviewed text it implements; every authoring session has a stored prompt whose content is limited and scanned, a hand-back listing what it wrote and what it read on the web, and a ledger entry with a class allowed to author; every commit matches a hand-back; foreign code exists only in a VE whose operator never commissions or authors and works in a separate AI context; a match is remediated by sessions created after the deletion and never exposed to the region. Remaining limits, correctly stated by R-54: the scan sees text, not ideas, and only the chosen corpus; the trailer and hand-back still rest on the coordinator's honesty and the AI service's session records (m20); deleted F3 text remains in history (m16).
3. **Practicality.** Every cost, sign-up, tool, hosting and corpus choice is an `[owner]` question (Q-906-01 to Q-906-03, Q-906-13). Every check now has a defined way to pass (M6 to M8). The M01 load is reduced (M10). The owner's role is decisions only (M10, m17).
4. **Licensing.** Table 5 is consistent with `DEPENDENCIES.md`'s conservative policy (GPL tools need the owner even in the VE; permissive tools need verified licence files; MOSS excluded). Unverified facts stay `[confirm]` (m11, m12).
5. **Consistency.** With SPEC-901: gates and statuses agree (R-97/R-98 with R-133, R-138); R-137 item 8 is a subset of PV-01, PV-04, PV-07 (C-906-16). Version and numbering drift: m1, m2. BENCH-T §4 wording: m3. `PROVENANCE.md` classes: ENV-I and ENV-V proposed (C-906-02); ENV-C2 wording m4. Existing conventions: coordinator commits (M4), "guard clean" on copies (PV-03 covers it), prompts in `sessions/` (R-116).
6. **Testability.** Every requirement now maps to a test (T-906-01 to T-906-24) or a recorded check; the canary test was wrong and is corrected (M3); INV-04 needs a test (m19).
7. **Hygiene.** No foreign code, identifiers, structures or file names appear; Appendix C is invented; other programs are named only as projects for the corpus list; G2's description repeats only what `CLEANROOM.md` §2 already names. Clean.

## 4. Disposition

| Finding | Severity | Status | Where in SPEC-906 v0.2 |
|---|---|---|---|
| B1 | Blocker | **Applied** | R-123, R-124; R-21, R-61 items 4 and 7, R-62, R-63, R-112; INV-11; §7.6; Q-906-13; C-906-21 |
| M1 | Major | **Applied** | R-125, PV-17; R-23, R-41, R-55; T-906-19; C-906-20 |
| M2 | Major | **Applied** | R-126; R-88 items 3 and 4, R-89; PV-05 row; §7.4; T-906-20 |
| M3 | Major | **Applied** | R-127; R-97, R-106; §7.3, §7.6; Appendix B `index_check`, `self_recall`; T-IDX; T-906-10 (corrected), T-906-21 |
| M4 | Major | **Applied** | R-128, PV-18, INV-12; R-24; `provenance/handbacks/`; T-906-22 |
| M5 | Major | **Applied** | R-129; R-60 (SHOULD → MUST); `provenance/deny-list.json`; T-906-23 |
| M6 | Major | **Applied** | R-130, R-131; R-14, R-27; PV-05 and PV-06 rows; `provenance/corrections.json`; T-906-24 |
| M7 | Major | **Applied** | R-41 (items 2 and 4 not applied to `process` and `provenance` units); PV-11 row |
| M8 | Major | **Applied** | R-19 (committed and per-run parts); PV-14 row |
| M9 | Major | **Applied** | R-132; R-56 (G2 row); R-76 (e); Appendix B `group` list, reason `owner-specified-text` |
| M10 | Major | **Applied** | R-133; R-62, R-102, R-104, R-107; Q-906-02; owner summary |
| M11 | Major | **Applied** | R-134; R-28, R-30; PV-03 row; Q-906-14 |
| m5 | Minor | **Applied** | Appendix C |
| m8 | Minor | Closed through M9 | Appendix B |
| m1–m4, m6, m7, m9–m21 | Minor | Open | C-906-19 records m11 |

## 5. Changes needed in other documents (not edited by this review)

- **`architecture/ARCHITECTURE.md` ARCH-R-60:** replace the example "for example the coordinator" by "a dedicated verification session or person, never the session that commissions agents or writes prompts, working in an AI context separate from all other sessions" (B1).
- **`PROVENANCE.md` (both repositories):** add ENV-I and ENV-V (C-906-02), with ENV-V's separate-context and dedicated-operator rules (B1); correct the A-SPEC-906 row ("running"); add R11.
- **`architecture/BENCHMARKS-AND-TESTING.md` §4 item 3:** "reports 'no match' (SPEC-906 R-97)" instead of "no unreviewed match" (m3).
- **`specs/SPEC-901-test-strategy.md`:** renumber one of the two R-162s (m2); R-137 item 8 to cite PV-01 to PV-18 and R-138 to cite SPEC-906 R-97 (C-906-16); §10 SPEC-906 row to "Reviewed (agent), v0.2".
- **`DECISIONS.md`:** new owner items for Q-906-13 (who operates the VE and in which AI context; may cost money or need a sign-up) and Q-906-14 (consistency revisions of reviewed specifications), alongside the existing Q-906-01 to Q-906-12.
- **`DEPENDENCIES.md`:** classify PSF-2.0 (Python) in the policy; add the tool runtimes when a tool is chosen (C-906-19).
- **`FEATURE_INVENTORY.md`:** COM-013, COM-015, COM-047, COM-048 milestone "M01 and every gate" (C-906-17).
- **Prompt templates (`sessions/COMMON-PREAMBLE.md` and future implementation prompts):** add the rule against consulting past conversations, memory or project files not listed (R-123), and, for implementation sessions, the deny-list and the web-access record (R-129).

## 6. Decisions that need the owner

Unchanged from v0.1: Q-906-01 (which scanner), Q-906-02 (where the sealed environment lives; cost), Q-906-03 (what goes in the comparison collection, including the legacy code), Q-906-04 to Q-906-12. New: **Q-906-13** (who operates the sealed environment, in a separate AI context, and whether an AI operator may send compared code to the AI service; possible sign-up or cost) and **Q-906-14** (whether consistency revisions keep "Reviewed (agent)" without a re-review). Nothing was chosen, bought or signed up for in this review.
