# GPT task CONTROLS-GPT-001: independent calibration controls (OD-926)
**Run this in a brand-new GPT chat with no Jubelle history.** Give it only this file and the descriptions file named below. Do not open anything else in the repository.

You are writing **honest re-implementations** for a similarity-scanner calibration. You may read only `tests/tools/simscan/calibration/negative/reimpl/DESCRIPTIONS.md` in `nlinemusic/jubelle-next` on branch `impl/m01-t04h-split-canary`. **Never open any other file under `tests/tools/simscan/calibration/`** (the invented "foreign" code you must not see) and never read the scanner source.

Write one C++17 function file per description **14 to 71**, named `gNN_<short_name>.cpp`, each written only from its description, the way you would naturally write it. Do not try to make it look different from anything. Each file must compile with `g++ -std=c++17 -fsyntax-only`. Count non-blank lines.

Return the files to the owner (as text or an archive); **do not push**. The coordinator commits them to `negative/reimpl-gpt/` with a provenance record naming this chat as the author.
