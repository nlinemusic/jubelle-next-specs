# SPEC-906 v0.11 independent revision review

31 Dec 2026 · R-906v011 · fresh ENV-A reviewer · [commission](../sessions/2026-12-31-R-906v011.prompt.md)

## Scope

I compared the proposal at `215892de16a8009a2b3eb4caf7ed6c1b8671525e` with v0.10 at its branch ancestor `20105b9850e7c98c1648f447dd7a8cc021b51252`. I read CLEANROOM and SPEC-000 first, then checked the changed requirements, their surrounding rules, schema, tests and traceability against the A-906v11 and Astra-906v011 commissions, the Q-T2 clarification and OD-941 and OD-950 in DECISIONS. This is a specification review. I did not execute a scanner, calibration, gate or blind exercise.

## Findings on the initial draft

1. **Major, incomplete evidence mapping.** R-137 requires an ordinary loop, optional technique or optional library call to count. R-138 needs counts by kind, and Appendix B has only a through g. An ordinary loop need not be an unusual construct. A reviewer could agree on the class and still produce incompatible counts. Specify the kind and test the totals in T-906-41.
2. **Major, sealed reproducibility.** R-139(1) substitutes a fingerprint while Appendix A.2 admits an integer or null seed. A fingerprint alone cannot satisfy R-44 regeneration. D1 and T-906-30 require seeds and R-110 requires evidence that must stay hidden from remaining operators. Define the committed and sealed records, who verifies regeneration before unlock and how unlock is checked. Exercise both states.
3. **Minor, stale ceiling language.** C-906-22 and T-906-CAL still describe the provisional ceiling. Align them with R-136 and the decision recorded in OD-950.
4. **Minor, concurrent referrals.** T-906-34 includes (l) and (n) together. R-140 preserves both private codes. Appendix B accepts one ground. Specify a repeatable outward mapping that never discloses a private code or a reviewer's blind inputs.

## Checks on the revision

- **Completeness.** The SPEC-000 sections remain present. Appendix D indexes W6 and the additional commission. T-906-33 through 40 follow the eight decisions in order. T-906-41 and 42 address the remaining decisions and regression. The examples are specification test obligations, with execution still pending.
- **Gate behavior.** Under R-139(2) one F3 among two honest controls yields a private rate of 1/2 even after review. It triggers independent review alone. A missed plant triggers the discrepancy, investigation, review of that operator's entire low-class population and independent confirmation before clearance. R-146 separates synthetic findings from product rewrites. R-145 D4 and PV-16 exclude rehearsal records even at a matching commit.
- **Classification.** Restoring two excluded names together with one counted decision can raise F2 to F3 through CT-4(c). Trigger (l) survives validation. A 0.9 baseline excludes OC-2(iv). Seven short shared words can count at CT-3 without meeting CT-4(a). The text must independently reach eight words or 50 characters. Smallest enclosing complete blocks constrain inventory and coverage for all three roles, with uncertainty referred. Span, exact stretch and deletion remain separate.
- **Feasibility.** A literal include operand is distinguishable from ordinary comparisons without macro expansion. The restricted comment grammar gives nine tokens in T-906-38. At 2,000 lines, 32 and 33 candidates yield 16 and 16.5 per thousand, bracketing 16.4. The separate control (b) and pooled limits remain operative. The L-HASH exception is limited to the two investigated matches. The three-column comparison preserves adjacent losses and keeps fresh calibration separate. The two-family limitation is explicit.
- **Clean room.** The delta uses specification and decision records, synthetic examples and general reasoning. I found no use of notation program internals or derived code as design input, unsupported black-box claims or new external quotations requiring citation. I did not access implementation, competitor or legacy materials, operator reviews, answers or blind data. I did not author the normative changes.

## Recheck and disposition

I checked the author's corrections at `84beffb7195482265e67f31a769a7270555caa5f` against the initial proposal.

1. **Closed.** T-906-41 now records two (d), one (g) and one (b) for four independent decisions. A technique alone does not imply a defect. T-906-39 also checks the optional call and CT-5 eligibility.
2. **Closed.** Appendix A.2 distinguishes sealed assets, R-44 and PV-08 require actual regeneration and a verified attestation, and R-110 and D1 specify the private and committed records through both locks. T-906-07, 30 and 42 reject stale or missing checks, premature release and mismatch.
3. **Closed.** C-906-22 and T-906-CAL agree with R-136. In the revised example 33/2,000 exceeds (a) while 33/8,000 passes pooled. For 20 and 25 each component passes while 45/8,000 exceeds pooled.
4. **Closed.** R-140(5) and T-906-34 preserve both obligations and counters while deterministically projecting one role and ground into the validated report. Blind packets retain only the permitted requester grounds.

**Reviewed (agent)** for v0.11. No open revision findings. Author corrections precede this review record. My only specification edits are the status and reviewer header entries. Owner approval remains pending and v0.10 remains the approved baseline. This review does not clear a gate or certify implementation, calibration or regression results.
