# Jubelle Next: progress (only what is actually done and checked)

## 1 Dec 2026

### Legacy preservation (in the legacy repository `nlinemusic/stavelle`, additive only)
- [x] `engine/next` frozen at `1a837389`; freeze marker branch `legacy/engine-next-frozen-2026-12-01` pushed (verified with `git ls-remote`). A local annotated tag exists too; the proxy refused tag pushes.
- [x] Uncommitted working tree (5 modified and 4 untracked files, including the 1,389-line accidentals/shape port) preserved, without touching the working tree, as commit `32384bda` on branch `legacy/engine-next-wip-2026-12-01` (pushed, verified). The working tree still shows the same 9 changes.
- [x] The old stash (25 Nov) preserved as branch `legacy/stash-2026-11-25` (pushed, verified).
- [x] Records of the 19 Nov release preserved on branch `legacy/records-2026-12-01` (commit `5feda186`, pushed): release metadata, `SHA256SUMS`, `SHA256SUMS.sig`, CI run metadata and **full logs** of the build and publish runs, the working-tree diffs and the ref list.
- [x] Installer copies downloaded and checked against `SHA256SUMS` (both OK). They are kept in the session workspace; the GitHub release is untouched.
- [x] Evidence: the Windows build log of the run that made the MSI shows `fdk-aac.lib` built, then `Jubelle.exe` linked, then the MSI generated. The macOS DMG contains FDK strings, and the word "Fraunhofer" is absent.

### Clean-room environment
- [x] Local repositories created: `/home/claude/jubelle-next-specs` (specification) and `/home/claude/jubelle-next` (implementation), both empty of legacy material.
- [ ] Push to GitHub: **blocked**. This session can't create repositories, and the owner has been asked to create them (DN-02).
- [x] `CLEANROOM.md`, `inputs/SCREENING.md` (allowlist), `specs/SPEC-000-process.md`, `DEPENDENCIES.md`, `LEGAL_RISKS.md`, `DECISIONS.md`, `PROVENANCE.md` written.
- [x] The owner's 1 Dec brief and messages stored verbatim in `inputs/user/`.
- [ ] A1 (screening and feature inventory, fresh agent): running.
