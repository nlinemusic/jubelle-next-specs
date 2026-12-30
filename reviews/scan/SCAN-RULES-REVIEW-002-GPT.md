# SCAN-RULES-REVIEW-002 — Independent review of SPEC-906 v0.6

**Jubelle Next · OD-926 · December 23, 2026**  
**Reviewer** — Astra (GPT), fresh-context independent review  
**Recommendation** — Revise before approval

## Summary for the owner

Keep the evidence requirements in v0.6. Asking reviewers to document why two programmers might independently make the same choice improves consistency. The remaining risk is that a textbook can show one way to solve a problem without explaining why two programmers would independently choose every detail of that solution.

Three changes matter most. Narrow the exclusions for textbook examples and conventions. Define how to count repeated choices. Require independent review when uncertainty could change the outcome. Otherwise a reviewer could dismiss an edited copy as a standard solution or count a single repeated error code as several signs of clear copying.

Validate the changes against both fresh blind examples and previously caught copies. The scanner can flag every planted copy while the reviewer dismisses some of them. Measure both stages.

Keep detection parameters, targets, ceilings and first-scan safeguards unchanged. INV-001 was a non-blind investigation. It cannot establish a calibration pass or justify activating the proposed 13.99 ceiling.

## 1. Do X1, X2 and X3 distinguish convergence from copying?

**Verdict — Partly.** Each exclusion needs a clearer boundary between required content and optional implementation choices.

### X1 — Required by the specification or a standard

A requirement to represent musical accidentals explains the concept. A glossary entry alone cannot dictate the internal member name `accidental`, its spelling or its position in a record. Similarly, RFC 4648 fixes alphabet characters and sequence. An operator must separately account for any matching table layout, sentinel, literal subdivision or variable name.

**Proposed R-137 wording**

> Exclude only the exact feature required by the quoted text or a mandatory provision of the applicable standard, or entailed without a further choice. A term of art explains the term itself. It does not by itself prescribe an identifier, spelling variant, representation, placement or surrounding wording.

### X2 — Textbook algorithm

A textbook presents binary search using an inclusive upper bound, a helper returning a pair and a particular failure result. A membership test on a sorted list leaves all three decisions open. The citation establishes that the author of the textbook chose them. It does not establish that the algorithm requires them.

**Proposed R-137 wording**

> Identify the algorithm and cite the presentation in every case. If the requirement does not name the algorithm, record why the cited method is standard for this exact task. Exclude only the method’s defining operations and dependencies. Count optional names, values, helper interfaces, layouts, ordering and error policies separately. Appearance in a presentation alone is insufficient.

### X3 — Conventional order or idiom

A requirement mentions duration, voice and staff in that sequence. Two implementations store fields in the same order. The prose may explain the coincidence, but it does not establish a conventional data layout.

**Proposed R-137 wording**

> Exclude an order expressly required by the quoted text or independently established as conventional for these items in this context. Incidental order of mention is insufficient. The source must establish the convention. Apply the R-143 bound to an idiom however sourced. An ordinary construct excuses its syntax only.

Keep CT-5’s stronger order test for regions longer than 4t. Distinguish necessary and incidental choices in shorter regions too.

## 2. Can honest operators apply the rules consistently?

**Verdict — Improved, but reasonable disagreements can still change the class.**

| Invented case | Operator A | Operator B |
|---|---|---|
| Same unspecified error code at three sites | One policy | Multiple choices per site |
| Same named helper and signature | One helper | Name, boundary, parameters and return form |
| Lower convex-hull chain before upper | Textbook order | Optional order because another text reverses it |
| Mathematical term used as a member name | X1 exclusion | Counted identifier |
| Ordinary loop within a larger routine | X3 covers the routine | X3 covers only the loop syntax |

CT-4(c) can produce F3 when three choices accompany matching code. The unit of counting therefore matters.

**Proposed R-137 and R-138 wording**

> Record one entry for each independently variable shared decision, with all occurrences and applicable kinds. Count that decision once toward CT-4(c). If alleged choices cannot vary independently while satisfying the task, explain and group them. Record both the unique decision total and counts by kind.

If a requirement mandates rejection through a numeric return code, choosing the value `-2` is one decision. If both the mechanism and value are optional, two decisions may be justified. Repeated uses of the same policy do not add independent choices.

Validate grouping under R-135 before adoption. Until validated, require review whenever grouping lowers the existing class. For CT-5, map each matched group to its supporting quotation and explain materially different ordinary implementations considered. A citation alone cannot establish that the observed structure was very likely.

## 3. Can an exclusion let a real copy through?

**Verdict — Yes.** An edited copy can reach zero counted choices and then F0 through CT-5.

In an invented 68-token L-TOK binary-search match, the longest identical stretch is 24 tokens after local names change. The copy retains the same optional boundary convention, test order and update pattern. A teaching example includes all three. No other independent CT-4 sign remains.

An operator could exclude all three under X2 and X3, then use CT-5 to dismiss the familiar structure. At t = 40, the 24-token stretch falls below mandatory type-1 review. CT-6’s short-match restriction does not block the CT-5 route. R-142 provides a further check at the first real gate, but later gates use sampling.

**Proposed R-137 wording**

> CT-2 requires a source admitted under R-76(b) or R-76(e) covering every matched element. An X1 citation outside that set, an X2 presentation or an X3 convention does not confer CT-2 eligibility. If the source fixes the content but leaves a matched representation free, CT-2 is no.

**Proposed R-140 wording**

> Where an L-TOK or L-HASH candidate would reach F0 through CT-5 only because X2 or X3 removes the last otherwise countable choice, require independent blind review regardless of the longest type-1 stretch. Record which exclusion changed eligibility.

Require review of any proposed exclusion that would suppress a shared defect or redundant step. Retain independent CT-4 signs, type-1 review and existing re-checks.

### Measure classification sensitivity under R-135

The following hypothetical comparison illustrates why meeting the target alone can conceal a loss.

| Type-3 plants | Previous rules | Revised rules |
|---|---:|---:|
| Scanner detections | 20/20 | 20/20 |
| Correct F2 or F3 classifications | 20/20 | 19/20 |
| Classification sensitivity | 100% | 95% |
| Meets proposed 95% target | Yes | Yes |

> Evaluate classification changes against the previous rules on a sealed regression set in addition to fresh R-144 blind calibration. Investigate each previously caught plant newly dismissed. Do not allow improvements elsewhere to conceal a loss.

A copied implementation consisting entirely of prescribed elements may be indistinguishable from an independent one. F0 indicates insufficient evidence of copying from the match. Provenance records remain essential to assessing authorship.

## 4. Is counted-in-doubt with unsure the right default?

**Verdict — Yes for gating. Make review mandatory when uncertainty matters.**

Imagine two clear free choices and a disputed case order. Counting the order crosses CT-4(c)’s threshold. One operator records F3 while another opens a dispute on identical evidence.

**Proposed wording**

> Count every unsupported exclusion. Where the rule clearly requires counting, record the applicable reason. Where genuine uncertainty remains over applicability, scope, grouping or source meaning, record `counted-in-doubt`. If resolving that uncertainty differently could change the class, make F0 available or remove mandatory review, the operator MUST answer `unsure` and refer the candidate under R-140. Otherwise record the uncertainty without changing the decision.

Define the outcome if a reviewer also remains unsure or the operator supplied no definitive class. Keep the candidate pending and treated as F2 for gating until documented resolution. This temporary treatment does not establish probable copying. Record both provisional alternatives and the final rationale. Track uncertainty and disagreements separately without imposing quotas.

## 5. What is missing?

**Verdict — Reviewers need reproducible evidence and direct tests of the exclusions.**

Two reviewers examining an interval-merging routine might cite the same textbook title and chapter while using editions that differ on equal endpoints. One dismisses the match and the other proposes F2. Reusing that dismissal later could preserve an obsolete interpretation.

1. **Give reviewers equivalent references.** Under R-138 and R-140, provide the same permitted, versioned material inside the verification environment. Keep the first reviewer’s selections hidden during independent classification. Record edition, section, proposition, applicability and scope. An unverifiable citation cannot support an exclusion.
2. **Expire stale dismissals.** Under R-94, re-examine affected remembered decisions when relevant requirement pins, cited sources, approved interpretations or classification rules change.
3. **Test one choice at a time.** Add blind pairs for fixed alphabets and optional layouts, prescribed algorithms and optional helpers, technical terms and chosen identifiers, required and incidental ordering, stated and unspecified tolerances, and repeated choices. Test both sides of t and 4t. Include edited copies without an identical stretch of t.
4. **Measure agreement.** Have two independent operators classify the same fresh blind set before seeing each other’s decisions. Compare feature inventories, exclusions, counts, decisive tests and final classes. Separate missed copies from false accusations. Retain difficult same-model controls and add other model families or human controls where available.
5. **Rehearse the full procedure.** Retain the sealed key under R-139, fresh plants under R-144 and prerequisites under R-145. Exercise disputed exclusions, unavailable citations, material count disagreements and unresolved reviews. Verify automated span and longest type-1 measurements and R-143 enforcement.

## Implications for INV-001

| Non-blind investigation outcome | Candidates |
|---|---:|
| F0 | 41 |
| Pending automatic review | 7 |
| Unsure | 4 |
| F2 | 1 |
| F3 | 0 |
| **Total** | **53** |

Keep the unspecified `1e-12` tolerance in NC-017 counted on the reported facts. If correct blind application again produces F2 for an independent control, preserve the evidence and apply R-139’s failure and revision process. Avoid a special exemption for that value.

Reassess the four uncertain cases blind and retain all seven automatic reviews. Check public-standard admission separately from exact coverage of surrounding tables. The reported split-files-edited result of 75% against 90% and the tooling gaps need separate resolution. Revising classification wording cannot repair them.

## Recommended owner decision

Return v0.6 for a targeted v0.7 revision and blind validation. Retain CT-1 through CT-7 and the X1 through X3 framework with the clarifications above. Keep detection thresholds, targets, ceilings and first-scan safeguards unchanged. Calibration remains unpassed. Scanner work can stay separate from ongoing implementation.

## Scope and reviewed documents

The independent reviewer worked in a fresh context. The review covered written rules and investigation records only. No program source was examined, no scanner was run and no repository was changed. All hypothetical cases are illustrative.

- [SCAN-RULES-REVIEW-002 handoff](https://github.com/nlinemusic/jubelle-next-specs/blob/main/handoff/astra/SCAN-RULES-REVIEW-002.md)
- [SPEC-906 v0.6 at review time](https://github.com/nlinemusic/jubelle-next-specs/blob/main/specs/SPEC-906-provenance-and-similarity-scan.md)
- [INV-001 operator investigation](https://github.com/nlinemusic/jubelle-next-specs/blob/main/reviews/scan/INV-001-operator-investigation-CAL-001-002.md)
- [R27 independent rigor assessment](https://github.com/nlinemusic/jubelle-next-specs/blob/main/reviews/SPEC-906-v0.4-rigor-assessment-R27.md)
