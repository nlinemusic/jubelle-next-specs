# BS-003 operator A: provisional score (aggregate only)

**Status:** provisional (fresh Claude operator, OD-928 pattern). Scored by the coordinator against the sealed key (SHA-256 0dc8fa52…f3a2) on 30 Dec 2026. Rules SPEC-906 v0.9; reference set REF-002. Per-item answers and the key stay outside the repository.

| Measure | BS-001 (v0.7) | BS-002 (v0.8) | BS-003 (v0.9) |
|---|---|---|---|
| Planted copies caught (F2/F3) | 116 / 120 | 120 / 120 | **120 / 120** |
| Independent re-implementations accused (F2/F3) | 98 / 111 | 91 / 111 | **88 / 111** (47 F3, 41 F2, 23 F0; 17 of the 88 marked disputed) |
| Pair items right | n/a | 19 / 31 | about 37 / 47, counting "F0 after the automatic review" items answered F0-disputed as right |

**What still drives the false alarms** (operator's own CT-3 records on the 88 accused controls): 84 are `structure-and-names-match`. Counted decisions by kind: orders (f) 137, names (b) 44 (BS-002: 63), d 30, e 20, c 14. Ordinary convergence excused 97 features (OC-1 51, OC-2 20, OC-3 26), but orders that follow the description's sentences without being a list (for example parameter order) stay counted under OC-2 (i), and these decided several F0/F2 splits.

**Operator's unclear points (summarised):** parameter order that follows sentence order but not a list; techniques REF-002 lists as optional; whether verb forms of a description word count under OC-1; OC-3 with no stated range; CT-5 before CT-5A; region boundary; error strings repeating the description's words under X1.

**Verdict:** not passed. Detection stays complete; the false-alarm rate fell only from 91 to 88 of 111 between v0.8 and v0.9.

## After the R-140 review and the owner's rulings (30 Dec 2026, OD-941)
The 41 disputed items were reviewed by a fresh, independent reviewer (agreed with operator A on 30; 6 raised, none lowered; 5 unresolved on rule wording). The owner ruled "count it" on all five. Under SPEC-906 v0.10: **T-CLS met (120/120 planted copies F2/F3); honest controls accused 88/111 = 79.3 %, under the 90 % ceiling; no dispute open.** Provisional pass (operator A only; package B outstanding, R-147). Rule-wording points for the next revision: OC-3 and container element types; matched lines vs the enclosing function under CT-3; shared techniques and optional library calls under CT-3; no citable C++ member-order convention in REF-002.
