# GPT task CONTROLS-GPT-002: new independent calibration controls (SPEC-906 v0.10 R-145 D2)
**Run this in a brand-new GPT chat with no Jubelle history** (not the chat that did CONTROLS-GPT-001, not the UI-design chat, and not a chat that has seen any scan material). Give it only this file. It reads exactly one file in the repository, named below. Do not open anything else.

You are writing **honest re-implementations** for a similarity-scanner calibration. You may read only `tests/tools/simscan/calibration/negative/reimpl/DESCRIPTIONS.md` in `nlinemusic/jubelle-next` on branch `impl/m01-t04r-cal008`. **Never open any other file under `tests/tools/simscan/`, any other branch, or any other program's source code.**

Write one C++17 function file per description **1 to 30**, named `hNN_<short_name>.cpp` (two-digit NN), each written only from its description, the way you would naturally write it. Do not try to make it look different from anything, and do not try to make it look like anything. Each file must compile with `g++ -std=c++17 -fsyntax-only`. Together the files must have **at least 300 non-blank, non-comment lines**; state the total.

Return the files to the owner as text or an archive; **do not push**. The coordinator commits them to `negative/reimpl-gpt2/` with a provenance record naming this chat as the author.
