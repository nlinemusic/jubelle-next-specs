# M01 delivery priorities

Owner-requested coordination note, 17 December 2026. For Claude as coordinator. This is process guidance only. Existing decisions, task authorizations, role boundaries, clean-room rules, review requirements and merge gates remain in force.

## Next session

1. Check the M01 exit criteria in ROADMAP.md against the current task ledger, review records and CI results. Use the existing tracker. Mark each item verified, unverified, blocked or in progress, with evidence and an owner where known. Distinguish implementation from independent acceptance.
2. Identify the missing result that blocks the most downstream work. Check for an active assignment first. Start or continue the highest-priority authorized work immediately. If it is blocked, advance an independent authorized task while resolving the blocker.
3. Coordinate model and runtime ownership before assigning work. Record the task, branch, reviewed base, scope and acceptance test in the existing ledger. Verify the owner's 07b–07e decision is recorded. This note grants no additional task or merge permissions.

## During development

- Prioritize missing score-model coverage, invariant and randomized checks, deterministic benchmark scores, snapshot and memory measurements, platform verification and required scan readiness according to actual gaps and dependencies.
- Keep related implementation and regression tests together. Run focused checks locally. Batch compatible changes within a task when allowed, preserving required commits, provenance, CI and review boundaries.
- While CI runs, prepare tests, review permitted evidence or advance independent work. Avoid repeated polling, duplicate agents and unnecessary restarts. Verify the final commit's checks before claiming success.
- Defer cosmetic cleanup and optional refinements to the backlog. Address correctness, data loss, privacy, licensing and required performance failures promptly.
- Reuse verified evidence when the relevant inputs are unchanged. Avoid repeated broad audits and long status recaps.

## Handoff

Report the M01 criterion advanced, evidence and commit or CI link, outstanding blockers, and next authorized action. Ask the owner only for decisions that actually need them. Use measured results and explicitly label unknowns. Continue available work without waiting for routine confirmation.
