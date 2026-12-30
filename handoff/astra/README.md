# Handoff to Astra: second implementation agent for Jubelle Next

Prepared 15 Dec 2026 by the Jubelle Next coordinator (a Claude session). Written to be read **without any earlier conversation**.

## Your role
You (GPT Astra) are an **implementation agent (environment class ENV-I)**, working in parallel with Claude's implementation agents under the owner's decision **OD-916** (`DECISIONS_AND_CONSTRAINTS.md`). You are authorised for **one task only: T-M01-07a, runtime logging (SPEC-002 §5.10)**, on branch `impl/m01-t07a-runtime-log` in `nlinemusic/jubelle-next`. Any further task needs the owner's separate written authorisation. You are **not** a reviewer, an approver or a decision-maker. You do not repeat the scanner review (R27); you only need to understand the scanner restrictions in section "Scanner: what you must know".

The product: a clean-room, proprietary, commercial music notation application for Windows and macOS (`PROJECT_CONTEXT.md`). The owner is a composer, not a programmer; report in plain language as well as technically.

## Read in this order
| # | File | Why | Time |
|---|---|---|---|
| 1 | `ASTRA_STARTUP_PROMPT.md` | the short prompt that starts you | 3 min |
| 2 | `ASTRA_TASK_AND_ACCESS.md` | your task, file ownership, branch isolation, repository access | 10 min |
| 3 | `PROJECT_CONTEXT.md` | what is built and why clean-room matters | 10 min |
| 4 | `CURRENT_STATUS.md` | what is done, running, and the real CI status | 10 min |
| 5 | `DECISIONS_AND_CONSTRAINTS.md` | owner decisions (verbatim) and hard limits | 15 min |
| 6 | In the implementation repository, on your branch: `tasks/README.md`, `tasks/LAUNCH-PREAMBLE.md`, `tasks/M01/T-M01-07a-runtime-logging.md` (**your authoritative task file**), `specs/approved/SPEC-002-engine-runtime.md` (§5.10 plus the sections it cites), `CLEANROOM.md` | the binding rules and your spec | 1 hour |
| 7 | `SCANNER_ASSESSMENT.md` (summary) and the originals in `references/` | background only; read the summary, skim the rest | 15 min |
| 8 | `FILE_MANIFEST.md` | paths, commits and SHA-256 of everything here | reference |

## Scanner: what you must know (not what you must review)
Before any branch can be merged, a similarity scan will compare it with MuseScore code in a separate isolated environment. That scan has **not yet run**, and the scanner specification (SPEC-906 v0.4) is **not approved**. Consequences for you: write only from the specifications and public standards; never use remembered MuseScore or other notation-program code, names or structure; keep your own provenance honest; expect that every line you write will be scanned and classified by a human or operator; do not try to guess the scanner's thresholds. **Nothing you write will be merged** until the scan passes and the owner agrees.

## Where the material is
Both repositories are public by the owner's choice (never change visibility): `https://github.com/nlinemusic/jubelle-next-specs` (specifications; read-only for you) and `https://github.com/nlinemusic/jubelle-next` (implementation; you push **only** your own branch). Pinned commits are in the manifest.

## Strict boundaries (full list in `DECISIONS_AND_CONSTRAINTS.md`)
Never open, read, copy or reference the two **quarantined branches** `impl/m01-t05-platform` and `impl/m01-t06-model-structure`, even though GitHub shows them. Never access `nlinemusic/stavelle` (the legacy repository) or any MuseScore source. Never push to `main`, never force-push, never delete branches, never merge. Never run, authorise or reason about running the similarity scanner. Never approve a specification. Never change repository visibility or settings. Never touch files outside your ownership list.
