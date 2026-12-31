# WP-SCANNER-COMPLETION-001: finish the similarity scanner (Astra)

**Owner decision OD-949, 31 Dec 2026.** Astra does the remaining scanner **engineering**. Claude does acceptance review. Independent operators do every classification. Astra does not certify, classify, calibrate-as-passed or run the real scan.

## 1. Start here
| | |
|---|---|
| Repository | `nlinemusic/jubelle-next` |
| Base commit | `bbf7ce4` (tip of `impl/m01-t04t-d4-fixes`, reviewed and accepted; Linux CI green) |
| Your branch | `impl/m01-t04u-gate-tooling`, created from `bbf7ce4` |
| Rules in force | SPEC-906 **v0.10**, approved (OD-940): `specs/approved/SPEC-906-provenance-and-similarity-scan.md` on that branch |
| Reference set | REF-002: `reference-set/REF-002/` (frozen) |
| Scanner code hash in force | `454fae0a…` (`tool_sha256` in CAL-009) |

Clone this one branch only, and leave the blind sets out of your checkout:
`git clone --single-branch --branch impl/m01-t04t-d4-fixes --no-checkout …`, then a sparse checkout that excludes `tests/tools/simscan/blind/`. Tests that need that folder (`test_ssblind*.py`) run in CI, not in your copy.

| Location | What it is |
|---|---|
| `tools/simscan/` | the scanner: `calibrate`, `index`, `scan`, `validate` |
| `tools/simscan-dryrun/` | rehearsal kit 2.0, independent recount, calibration-record builders |
| `tools/blindset/` | blind-set builders |
| `tests/tools/simscan/calibration/` | invented calibration corpus, controls, records CAL-001 to CAL-009 |
| `tests/tools/simscan/dryrun-records/2026-12-30/` | rehearsal records and `FIXES.md` |

## 2. Done
- All scan lanes, canary, split canary, index-integrity and self-recall checks, report validator.
- **Detection:** CAL-009 meets every recall, localisation and canary target on every seed.
- **R-145 D2 met** (7,079 control lines; 846 never used before). **D3 met** (at least 24 planted copies per band).
- **Blind results so far (one provisional operator, aggregate only):** BS-003: 120 of 120 planted copies caught; 88 of 111 honest controls accused (79.3 %, ceiling 90 %). BS-004m: 11 of 11 caught; 7 of 7 honest controls accused, 4 of them under review.
- First D4 rehearsal run; its 17 procedure problems are fixed or written up as rule questions.

## 3. Outstanding engineering (yours)
In priority order. W1 to W3 block the first real scan.

**W1. Real-gate tooling.** `tools/simscan` can index, scan and validate, but the steps around a real run exist only in the rehearsal kit, which accepts calibration material only. Needed for §7.3: the operator's queue with calibration items mixed in (R-139 items 2 and 3), review packets (R-140 items 2 and 3), the F0 re-check (R-142), the review-or-rewrite cycle (R-146), every-candidate review under a provisional calibration (R-147), and the gate status (R-97). Reuse the rehearsal kit where that is sound.

**W2. Provisional-calibration support.** The scanner and report have no notion of it. R-147, R-97, Appendix B `calibration.result`, PV-16 behaviour and test T-906-32.

**W3. Next calibration record (CAL-010).** A builder that produces a record complete under R-110, and accepts sealed per-item results as input without publishing them while any operator is still outstanding. Include the R-139 item 5 regression comparison and the BS-004m result fields. The coordinator supplies the sealed inputs and runs the final build.

**W4. Seal the blind-set seeds (defect, see 4.1).**

**W5. Performance (T-SCAN-1).** Unmeasured. Measure time and peak memory on **synthetic** corpora up to 1,000,000 subject lines against the 8-hour target, and fix what misses it without changing any result.

**W6. Rule questions.** `FIXES.md` lists Q-P6, Q-P15, Q-P16, Q-P17, Q-T1, Q-T2, Q-LOC; SPEC-906 has Q-906-23. **Do not decide or implement these yet.** Claude will have them settled in SPEC-906 v0.11 and tell you what changes.

## 4. Known defects and calibration issues
1. **Published seeds can rebuild sealed answer keys.** The builders are public and each set's seed is committed in its `SEALED.md`. The coordinator confirmed that a committed seed reproduces a sealed key exactly. Operators were confined to their package folders, but the seal rests on instructions, not on secrecy. Future sets must commit only a fingerprint of the seed until every operator has finished. **Never run a builder with a committed seed.**
2. **False-alarm tripwires (R-136).** L-TOK on honest controls: 13.84 per 1,000 lines against a provisional 5.0. L-HASH: 2 matches against a ceiling of zero, which counts as the hard cap. The independent investigation found ordinary convergence and no fault; the owner set the ceilings (section 7). Do not change settings to reduce these numbers (R-135).
3. **Any edit to a `.py` file in `tools/simscan/` changes the tool hash and voids the calibration in force** (R-109). Prefer a separate folder. Where a scanner edit is unavoidable, batch such edits into one commit and say so.
4. `cal009.py` adds the newest control set to the scanner's table at run time rather than by editing the scanner. Accepted as a stopgap.
5. The provenance ledger (`provenance/sessions.json`) does not exist yet, so checks PV-05, PV-17 and PV-18 are skipped. Not part of this package.
6. Earlier blind packages can only be handed over with the SPEC-906 version they were built for.

## 5. Acceptance (Claude reviews; nothing is self-certified)
- CI green on the exact commit; `python3 tools/cleanroom_guard.py` prints clean; `python3 tools/provenance/provenance.py check --tier pr` has 0 failures.
- `python3 -m unittest discover -s tests/tools/simscan` and `-s tests/tools/provenance` pass. No test removed, skipped or loosened.
- **Detection unchanged:** the calibration pipeline reproduces every CAL-009 recall, localisation, canary and split-canary figure on every seed. If the tool hash changed, show this with a full rerun.
- `recount.py` still shares no code with the scanner and agrees with it.
- W1 and W2: tests that show a gate **cannot** pass with an open flag, a missing review, an unmet R-145 precondition or an unlabelled provisional calibration.
- W4: a test that no committed file lets a sealed key be rebuilt.
- W5: before and after figures, with identical scan output.

After acceptance, people or sessions other than Astra do the rest: repeat the affected rehearsal cases, classify, review, and run the real scan.

## 6. Owner decisions that bind this work
OD-926 (keep detection sensitivity; fresh independent control authors) · OD-930 (free public sources only) · OD-939 and OD-940 (v0.10: calibration passes on detection; every F2/F3 reviewed or rewritten; merging allowed after the first real scan once every flag is reviewed) · OD-941 (five ambiguous items counted) · OD-944 (rehearsal rulings) · OD-949 (this reassignment). Full text: `DECISIONS.md` in `nlinemusic/jubelle-next-specs`.

## 7. Decisions (updated 31 Dec, OD-950)
| Decision | Result |
|---|---|
| L-TOK false-alarm ceiling | 16.4 per 1,000 lines for control (a); the provisional 5.0 has ended |
| L-HASH | ceiling stays zero; the two investigated matches are accepted, any other reopens the question |
| BS-004m | no dispute open; the coordinator supplies the result for CAL-010 |
| Second operator (R-139 item 6) | a GPT operator is allowed, only in a fresh chat with no Jubelle history |
| Rule questions in W6 | still open, through SPEC-906 v0.11 |

CAL-010 (W3) records these ceilings and cites OD-950 and the R-136 investigation. No detection setting changes.

## 8. Isolation rules
**Never open, fetch or ask for:** `tests/tools/simscan/blind/` in any commit; any `blind/*` branch; answer keys, operator answers or reviews; the quarantined branches `impl/m01-t05-platform` and `impl/m01-t06-model-structure`; the repository `nlinemusic/stavelle`; any MuseScore source or other notation program's source; any real comparison corpus or real scan output. If you see any of these by accident, stop and tell the owner.

**Never change:** lanes, parameters, thresholds, filters, targets, controls, plants, earlier records, blind sets or reference sets. If a change to one looks necessary, write up the evidence and stop (R-135).

**Never act as** operator, reviewer, re-checker, or author of controls or plants. Working on this package disqualifies this chat, and any chat that shares its history or memory, from those roles (R-140 item 2, R-145 D2). The GPT chat that classifies package B must be a separate, fresh one.

**Never use** code from the web other than documentation of a registered dependency. The scanner is standard-library Python only; adding a dependency needs the owner.

## 9. Commits and hand-back
Small commits, pushed to your branch only. No merges, no force-push, no deletions.
Trailers in the last paragraph: `Implements: SPEC-906-R-…`, `Authored-In: ENV-I`, `AI-Agent: GPT`, `AI-Involvement: ai-authored (GPT)`, `Jubelle-Session: WP-SCANNER-COMPLETION-001`, `Co-Authored-By: Astra (GPT) <noreply@openai.com>`. Update the `PROVENANCE.json` of each unit you touch.

Hand back W1 to W5 separately as each is ready. For each: commit, requirement IDs, tests run and results, whether the tool hash changed, `[confirm]` items, and web pages opened (or "no web access").
