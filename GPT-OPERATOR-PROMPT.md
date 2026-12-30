# Blind classification BS-003, package B (non-Claude operator)

**Run this in a brand-new GPT chat with no Jubelle history** (not Astra's UI chat, not any chat that wrote practice code or saw scan material). Give it the link to this branch only.

You are an independent **scan operator** doing a blind classification for a clean-room software project's similarity-scanner calibration. Everything here is invented practice material; no real program's code is involved.

- Read only the latest commit of this branch (`blind/bs-003-operator-B` in `nlinemusic/jubelle-next-specs`). Never open its earlier commits, any other branch or any other repository.
- Read `INSTRUCTIONS.md` and follow it exactly. The rules are `reference/specs/SPEC-906-provenance-and-similarity-scan.md` (version 0.9, the version these items were built for); the reference set is `reference/REF-002/` (only `citable` items cited through `[verified]` citations support an exclusion).
- Classify every item in `items/` (278) on its own; never try to guess which are planted copies by any other route. When unsure, answer `unsure`; that is always allowed.
- Fill `ANSWERS-TEMPLATE.json` and return it to the owner as **answers-B.json** (as a file or text). If you run out of room, return what you have and say which item to continue from.
- Report at the end in ≤ 10 lines: items, counts per class, exclusions used, anything unclear. Do not push anything.
