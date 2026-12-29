# BS-002 operator A: provisional score (aggregate only)

**Status:** provisional (fresh Claude operator, OD-928 pattern; the second, non-Claude operator is still to come). Scored by the coordinator against the sealed key (SHA-256 3a978398…5744, kept outside the repository) on 29 Dec 2026. Rules: SPEC-906 v0.8; reference set REF-001. Per-item answers and the key stay outside the repository so package B stays blind.

| Measure | BS-001 (v0.7) | BS-002 (v0.8) | Target |
|---|---|---|---|
| Planted copies caught (F2/F3) | 116 / 120 | **120 / 120** | all |
| Independent re-implementations accused (F2/F3) | 98 / 111 | **91 / 111** (65 F3, 26 F2, 20 F0) | low (ceiling still an owner decision) |

**Exclusion and CT-5A pairs (expected class vs operator):** "should be counted" pairs were right 15 of 16 (one X3 pair given F0). "Should be excluded / F0" pairs were right 4 of 15: X1 1/6, X2 0/2, X3 1/2, plain count 0/2, CT-5A 1/2; one CT-5A pair is disputed by design.

**What drove the false alarms (from the operator's own CT-3 records on the 91 accused controls):** 86 of the 91 were reason `structure-and-names-match`. Most counted decisions were names of members and functions not word-for-word in the quoted job text (kind b), incidental orders (kind f, the largest group), and shared integer widths and similar representation choices. Two independent authors given the same job description naturally pick the same plain names ("start", "finish") and the same order, so the rules count ordinary convergence as a decision.

**Operator's unclear points (summarised):**
1. REF-001 was edited after commit (handled: finalised before first use, frozen, d577fa6).
2. Many REF-001 items cannot be cited because every citation is still `[verify citation]` or `paid-only`; the defining items of E03, E04, E09, E14, E16, E17, E20, E23 and E28 were unusable. Some marks were ambiguous ("section title checked only"; unmarked articles treated as paid).
3. SPEC-906's X1 example (an RFC alphabet held as one string literal is not counted) conflicts with REF-001 E18-O1 and E19-O2 (representation optional, so counted).
4. Read literally, the rules count incidental orders, member names taken from the quoted text, and shared integer width, which pushes most same-job items to F3.

**Verdict:** not passed. Detection is now complete, but the false-alarm rate is still far too high. Next: a rules revision (v0.9) aimed at points 2–4, and a citation-verification pass on REF-002, then a fresh blind set.
