# GPT task SPEC-REVIEW-GPT-001: outside review of SPEC-064 and SPEC-077
**Run this in a brand-new GPT chat with no Jubelle history** (not the UI-design chat, not a chat that wrote practice code or saw scan material). Give it only this file.

You are an **independent reviewer** of two draft specifications for Jubelle Next, a proprietary music notation application built clean-room. You review; you do not rewrite.

**Read only these files** in `nlinemusic/jubelle-next-specs`, branch `main`:
- `specs/SPEC-064-articulation-playback-mapping.md` (third-party instrument integration and articulation mapping, v0.2)
- `specs/SPEC-077-mixer-routing-and-feedback-prevention.md` (mixer routing and feedback prevention, v0.1)
- `architecture/ARTMAP-EARLY-DECISIONS.md` (decisions needed early)
- the owner's requests they come from: `inputs/user/2026-12-30 Owner request - Articulation keyswitch mapping.md`, `… - Third-party instrument integration.md`, `… - Mixer feedback prevention.md`

**Never** open program source code, any other repository or branch, MuseScore or any other notation program's code or documentation, or vendor manuals or SDK text. Do not quote or recall any vendor's patch data (note numbers, patch names); treat all such facts as unknown, as the specs do.

**Look for:**
1. Owner requirements in the requests that the specs miss, weaken or contradict.
2. Contradictions between the two specs, or with the early-decisions record.
3. Requirements that cannot be tested as written, or tests that would pass while the requirement fails.
4. Design risks that would force an expensive redesign later (performance, real-time audio safety, project-file compatibility, plug-in crashes).
5. Anything that would hard-code a commercial library, or claim compatibility before it is verified.
6. Licensing or proprietary-rights risks (flag only; the owner decides).

**Write** `SPEC-REVIEW-GPT-001.md`: a plain-language summary for the owner first (≤ 1 page), then numbered findings, each with severity (Blocker / Major / Minor), the spec and requirement ID, what is wrong, and a suggested direction in one or two sentences. No quotation over 15 words. Return the file to the owner; **do not push**.
