# SPEC-010: Native project format and file handling

| Field | Value |
|---|---|
| ID | SPEC-010 |
| Title | Native project format and file handling: score file container and encoding, versioning, crash-safe saving, integrity, backups, autosave and recovery entry points, project folders and library on disk, pictures, rename and move, cross-platform paths, interchange hooks |
| Status | **Draft** |
| Version | 0.1 |
| Date | 1 Dec 2026 |
| Authoring session | `sessions/2026-12-01-A-SPEC-010-native-project-format.prompt.md`, fresh specification agent, environment ENV-A |
| Reviewers | none yet (an agent review is required before "Reviewed (agent)") |
| Inventory items covered | **FIL:** FIL-003, FIL-014, FIL-015 (the file side; the journal is SPEC-020), FIL-016 (entry points), FIL-017, FIL-018 (format corpus), FIL-020 (destination folders only), FIL-024, FIL-025 (hook only), FIL-026, FIL-027 (correct after rename and move), FIL-028 (shared import-report hook), FIL-029 (how stored), FIL-033 (the native-format equivalent: graceful degradation of newer data), FIL-037, FIL-049, FIL-052 and FIL-053 (shared hooks only). **APP:** APP-012 (file and folder engine), APP-052, APP-053, APP-054, APP-055, APP-056 (the folder side of New Score), APP-058, APP-059, APP-064 (own folders only), APP-091, APP-092 (storage of tags), APP-093, APP-047 and APP-157 (messages for file failures). **NOT-057** (hook only). **COM-024** (the uninstaller must never touch what this spec stores in user folders). |

**Numbering note (coordinator, 1 Dec):** this specification **also covers the roadmap's SPEC-011 ("project folders and library")**: the folder structure, categories, the library metadata and the file-system operations on projects are defined here (§5.9–§5.13). The *user interface* of the library remains SPEC-095. Cross-references used throughout: **SPEC-020** = transactions, undo and redo, the autosave journal and crash recovery (one combined specification, which also replaces the roadmap's SPEC-022); **SPEC-021** = editing operations; **SPEC-012** = MusicXML; **SPEC-013** = MIDI files. Where this spec relies on SPEC-020 or SPEC-021, which are being written in parallel, the assumed interface is stated and marked `[confirm]`.

---

## 0. Summary for the owner (plain language)

This document decides **how Jubelle Next keeps your work on disk**, and how it makes sure a save can never destroy a score.

1. **Your folders, as you described them.** Jubelle creates "Jubelle Projects" on your Desktop at first start (you can move it in Settings). Inside are your categories (Big Band - Jazz Band, Concert Band, Orchestra, Small Ensembles, Other, plus any you create). Each composition gets its own folder named after it, holding the score file and the folders Backups, PDF Exports (Full Score, Individual Parts, Combined Parts), Audio Exports, Video Exports and Other Exports. The export folders start empty: nothing is ever exported unless you ask.
2. **One score = one file.** The score is a single file (a compressed package, like a `.zip`). It contains everything the score needs, including pictures on title pages, so you can copy it, e-mail it or move it between Windows and Mac and it still opens.
3. **A save can never damage the last good version.** Jubelle writes the new version to a separate temporary file beside the old one, forces it onto the disk, reads it back and checks it, and only then swaps it in with one indivisible step. If the power fails at any moment, you have either the old version or the new one, complete, never a half-written file.
4. **Backups.** Every save first keeps the previous version in the project's Backups folder (by default the last 10 saves plus one per day for two weeks; your choice).
5. **Autosave doesn't touch your score file.** Every edit is recorded within about a second in a separate recovery record on your computer. After a crash, Jubelle offers to bring back your unsaved changes. Your actual score file changes only when you press Save (unless you choose otherwise, question O-03).
6. **Damaged files.** Every file carries fingerprints of its contents. If a file was damaged (for example by a failing USB stick), Jubelle tells you plainly, offers the newest good backup, or opens what it can and lists exactly what it had to repair. It never overwrites the damaged file silently.
7. **Future versions.** A score saved by a newer Jubelle opens in an older one when possible; anything the older version doesn't understand is kept untouched and passed on, and you're told. Every score saved by any released Jubelle Next will open in all later versions, forever.
8. **Renaming and moving** a composition renames its folder and score file together, safely, even if the computer crashes halfway. Two compositions with the same name never overwrite each other: the second gets "(2)".

Questions for you are in §11.

---

## 1. Scope and non-goals

### 1.1 Scope
- The **native score file**: container, part layout, encoding of the SPEC-001 model, manifest, digests, determinism.
- **Schema and versioning policy**: forward and backward compatibility, feature flags, migrations, preservation of unknown data.
- The **save pipeline**: crash-safe saving, verification, error handling, concurrent edits during a save, external changes.
- **Open and integrity checks**, damaged-file handling, repair reports.
- **Backups**: creation, naming, rotation, restore.
- **Autosave and recovery**: the division of work with SPEC-020, and the user-facing recovery entry points.
- **Project folders and library on disk** (the roadmap's SPEC-011): the main folder, categories, project folders and subfolders, project metadata, library metadata and index, project creation, rename, move, duplicate, delete, duplicate-name handling, "Add to Projects", external changes.
- **Pictures**: project card images, the Pictures folder, images embedded in scores.
- **Cross-platform paths**: Unicode, normalisation, case sensitivity, reserved names, long paths, cloud-synced folders, removable and network drives.
- **Export destinations** (where exports go; never automatic) and **shared interchange hooks** for SPEC-012 (MusicXML) and SPEC-013 (MIDI).
- Performance targets and test obligations, including round trips.

### 1.2 Non-goals (and where they go)
| Not defined here | Belongs to |
|---|---|
| The model's content and invariants | SPEC-001 (used here by requirement ID) |
| Undo history, the journal's record format, checkpoint timing, replay, the recovery dialog's mechanics | SPEC-020 (this spec supplies the file-side interface, §5.8) |
| Editing operations (including the printed-title edit offered at rename) | SPEC-021 |
| MusicXML and MIDI mapping | SPEC-012, SPEC-013 |
| The library and New Score **user interface** (cards, search, dialogs) | SPEC-095 and the New Score specification |
| Templates, engraving presets, workflow profiles, preferences **as file formats** | SPEC-09x (they MAY reuse the encoding rules of §5.3; templates reuse the container, §5.2.7) |
| PDF, audio, video export content | SPEC-05x, SPEC-07x (this spec defines only where files go and how they are written, §5.14) |
| MuseScore-format import (DN-04) | not designed; optional SPEC-014 |
| Real-time collaboration, cloud storage service | not planned |

---

## 2. Inputs used

**Owner requirements:**
- `inputs/user/2026-11-14 Requirements (authoritative).md` [REQ]: "Performance, stability, and reliability" ("Ensure saving never corrupts the last valid version of a score"; faster loading and saving; large scores); "Project Organization, Templates, and New Score Setup" §1 (main project folder), §2 (categories), §3 (individual project folders, "Important Export Behavior", "Project Management"); §4 (New Score: composition name, category, project location); "Defined Linked Musical Passages" ("Links should remain intact when saving, closing, and reopening"); "Custom timeline markers" ("Preserve custom markers when saving and reopening"); §10 Windows and macOS ("Ensure project files work between both operating systems").
- `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` [BR]: §3 "File handling" (native format; reliable save, autosave, recovery and backup; compatibility testing); §4 (reliable crash recovery and autosave); §7 (file reading and writing; autosave and recovery); §8 (benchmarks for opening and saving; large scores).
- `inputs/user/2026-12-01 Owner messages (verbatim).md` [OM]: 17:31 ("Make a copy of it so you do not ruin my I just might score": the owner values copies that never alter an original).

**Screened inputs:** `inputs/screened/feature-brief.md` [FB] §G (projects, pictures, Add to Projects), §M (performance; "saving never corrupts" implemented in current Jubelle), §U (offline; plain language; never weaken tests), §V (recorded tempo survives save and reopen), §X (project pictures "stored beside the project, never inside the score file; survives restart, rename and move"; missing font never silently replaced in the saved score), §Y (Add to Projects copies, asks once, duplicates by path and fingerprint), §AF (Projects page: Recent, categories with counts, delete refused while non-empty, tags, a score in several categories, card image, rename; New Score project row; "Done creates the project folder and all subfolders, then saves the score into it with a crash-safe save. If creation fails, the empty folder is removed"; accented file names), §AI (open, edit, save, close, reopen; save over an existing file).

**Architecture and registers:** `architecture/ARCHITECTURE.md` (ARCH) §3 P2, P4, P6; §5.3 (ARCH-R-16 to ARCH-R-21); §5.4 (ARCH-R-22, ARCH-R-23); §8.2 (ARCH-R-38 to ARCH-R-40); §8.4 (ARCH-R-42); §9.2 budgets; §11 (ARCH-R-47 to ARCH-R-56, container options, folder structure). `architecture/BENCHMARKS-AND-TESTING.md` (BENCH-T) §1.3 (B-OPEN, B-SAVE, B-RECOVER), §2 (corpus tiers C1–C6), §3.5, §3.6. `DECISIONS.md` (D-006; DN-16 file extension and backup retention). `DEPENDENCIES.md` (D-04 zlib, D-06 JSON). `LEGAL_RISKS.md` (LR-09 trademarks: the product and extension names). `FEATURE_INVENTORY.md`. `specs/SPEC-001-score-data-model.md`.

**Public standards and documentation (concepts only, restated in our own words):**
- PKWARE, *APPNOTE.TXT — .ZIP File Format Specification* (version 6.3.x): local headers, central directory, the UTF-8 name flag (general-purpose bit 11), ZIP64, "stored" and "deflate" methods.
- P. Deutsch, RFC 1951 *DEFLATE*; RFC 1950 *ZLIB*.
- OASIS *OpenDocument* packaging and W3C/IDPF *EPUB Open Container Format*: the practice of an uncompressed `mimetype` first entry in a ZIP so that the file type can be recognised from fixed bytes. Only the idea is used.
- T. Bray (ed.), RFC 8259 *The JavaScript Object Notation (JSON) Data Interchange Format* (including §6 on the interoperable integer range).
- A. Rundgren et al., RFC 8785 *JSON Canonicalization Scheme*: the ideas of sorted members and a single number form. We define our own, stricter profile.
- NIST FIPS 180-4 (SHA-256); the CRC-32C (Castagnoli) polynomial, RFC 3720 Appendix B.
- RFC 4122 / RFC 9562 (UUIDs); ISO 8601 / RFC 3339 (timestamps).
- Unicode Standard Annex #15 (*Unicode Normalization Forms*) and the default case folding of the Unicode Standard (ch. 3 and 5).
- Microsoft Learn: *Naming Files, Paths, and Namespaces* (forbidden characters, reserved device names, trailing dots and spaces); *Maximum Path Length Limitation* (MAX_PATH, the `\\?\` prefix, the LongPathsEnabled opt-in); *ReplaceFileW*, *MoveFileExW* (MOVEFILE_REPLACE_EXISTING, MOVEFILE_WRITE_THROUGH), *FlushFileBuffers*; the Known Folders API (the Desktop folder may be redirected).
- Apple: *fsync(2)* man page (fsync does not guarantee the drive has written its cache; `F_FULLFSYNC` asks the drive to flush); *rename(2)*; *Apple File System Guide* FAQ (APFS case and normalisation behaviour).
- The SQLite project's articles "SQLite As An Application File Format" and "Atomic Commit In SQLite" (reasoning about crash-safe single-file documents; cited by ARCH).
- T. S. Pillai et al., "All File Systems Are Not Created Equal: On the Complexity of Crafting Crash-Consistent Applications", OSDI 2014: the need for a file **and directory** flush around rename, and the method of testing crash consistency by recording and re-ordering writes.
- The Linux ext2/3/4 on-disk "compatible / read-only-compatible / incompatible feature" flags, as publicly documented, as the model for §5.4.3.

**Black-box statements** are marked "(black-box)". No source code of any notation program, and no description of any program's internal file format or file-reading code, was used. The REQ example tree shows a `.mscz` file name; that is the legacy product's extension and is superseded by D-006: nothing about that format is used here.

---

## 3. Design principles and the reasoning behind the main choices

**F1. Never lose work; never damage the last good version** [REQ Perf; ARCH P2]. A save is a *replacement* of one complete, verified file by another, never an edit in place. Unsaved work is protected separately by the journal (SPEC-020), so the save path can be simple and strict.

**F2. One score, one self-contained file** [ARCH-R-48, ARCH-R-54; REQ §10]. A score must survive being copied by Explorer or Finder, synced by OneDrive or iCloud, attached to an e-mail or put on a USB stick. A multi-file bundle or a live database with side files can be caught half-copied or half-synced. Therefore everything the score needs (including embedded images and plug-in states) is inside one file, and nothing inside refers to a path outside it.

**F3. The project folder is ordinary, visible, and repairable by hand.** The owner wants to work in Jubelle rather than Explorer [REQ §2], but folders will still be touched outside Jubelle. So every fact Jubelle needs to recognise a project travels **inside the project folder** (small metadata file, §5.10), the library index is only a rebuildable cache, and Jubelle copes with folders renamed or moved by hand.

**F4. Store choices, not results** [SPEC-001 P4, SPEC-001-R-187]. The file holds the model only. The single derived item allowed is an optional thumbnail (ARCH-R-56), which is excluded from all content identity.

**F5. Old files must look the same forever.** Built-in defaults will be improved over the years. A score must not change its appearance because the defaults changed. Therefore the full style is written explicitly (§5.3.5), and a setting added later has a recorded "value for older files" (§5.4.5).

**F6. Newer data is kept, not discarded** [FIL-026; SPEC-001-R-167]. An older Jubelle preserves what it doesn't understand, says so, and flags it so that the newer Jubelle checks it again (§5.4.4).

**F7. Determinism** [ARCH P4, ARCH-R-53]. The same model gives the same content bytes on every run and on both platforms. This makes integrity checks, duplicate detection, backups de-duplication and tests simple.

**F8. Plain-language outcomes** [FB U; APP-047; APP-157]. Every failure in this spec has a stated message and a way forward. No message contains IDs, codes or paths in raw form beyond the file or folder name the user knows.

### 3.1 Container: why a ZIP package
Options weighed (from ARCH §11.2): (A) ZIP package; (B) single-file SQLite database; (C) folder bundle; and, added here, (D) one uncompressed text or binary stream.
- (C) fails F2. (B) gives transactional writes, but its side files (rollback journal or WAL) and locking are risky in cloud-synced folders and network drives; we already get crash safety from the journal plus atomic replace (F1). (D) is simplest, but cannot read parts in parallel, cannot store images and plug-in blobs efficiently, and a single huge text stream is slow to parse for RD-3.
- (A) is a single file; it is universally readable by standard tools (useful for support and forensics); it allows parts to be compressed, hashed and parsed **in parallel**; images and binary blobs are stored as-is without text encoding; and a whole-file rewrite of a few MB per save fits the budget (§8). **Chosen: A**, restricted to a small, strictly validated subset of the ZIP specification (§5.2.2).

### 3.2 Encoding of parts: why canonical JSON (provisional, with a benchmark gate)
- Candidates (ARCH §11.2): canonical JSON vs a tagged binary encoding.
- JSON is a public standard [RFC 8259]; unknown members are naturally skippable and preservable (F6); a reader needs no schema compiler; diffs of two versions are readable in support work; a JSON library is already a candidate dependency (D-06).
- Cost estimate for RD-1 (≈ 80 000 notes, 60 000 events, 40 000 attachments, 8 000 spanners; SPEC-001-R-189): with compact member names, roughly 40–60 bytes per object gives **≈ 10 MB** of JSON before compression. Inflating and parsing 10 MB split into ~40 parts on several cores is in the order of tens of milliseconds; compressing it with deflate at a moderate level, in parallel, likewise. This estimate is unmeasured `[confirm]`.
- **Decision:** format 1 uses canonical JSON (§5.3) for every model part. **Gate:** before format 1.0 is frozen (milestone M03), B-OPEN-1 and B-SAVE-1 are run on RD-1 and RD-3; if the JSON encoding misses §8's budgets after reasonable optimisation, the tagged binary alternative is adopted *before* the freeze and this section is revised (SPEC-010-R-16). After the freeze, a change of encoding is a major format change.

### 3.3 Integrity: why two levels of checksums
ZIP already stores a CRC-32 per entry, which detects accidental damage of an entry. We add a **SHA-256 per part over its uncompressed bytes**, listed in a manifest, and a **content digest** over the whole document (§5.2.5). Reasons: the SHA-256 makes the document's identity independent of the compressor and its version (F7); it gives a reliable fingerprint for duplicate detection ("Add to Projects", backups), for the journal's base-file check (SPEC-020), and for detecting external modification. SHA-256 costs ~20–40 ms for 10 MB on one core; acceptable.

### 3.4 Crash safety: why "temporary file + flush + verify + atomic replace + directory flush"
On mainstream file systems, a rename within one directory replaces the target name in one step, but **only data that has been flushed** is guaranteed to be on disk, and the rename itself must be flushed (Pillai et al., 2014; Apple *fsync(2)*: plain fsync may leave data in the drive cache, hence `F_FULLFSYNC`). The order "write temp → flush temp → replace → flush directory" makes every crash point leave either the old complete file or the new complete file. Volumes that do not offer an atomic replace (some FAT/exFAT drivers, some network shares) get a two-step procedure whose leftovers are recognised and repaired at the next start (§5.5.4).

---

## 4. Concepts and definitions

| Term | Definition |
|---|---|
| **Score file** | One native Jubelle Next file holding one SPEC-001 document. Extension `[owner]` (O-01); written `.<ext>` below, with `.jubelle` as the working placeholder. |
| **Part** | One entry of the ZIP package (e.g. one staff's music in one flow). |
| **Manifest** | The part `META/manifest.json`: format version, feature flags, writer stamp, the list of parts with sizes and SHA-256 digests, and the content digest. |
| **Part digest** | SHA-256 of a part's **uncompressed** bytes. |
| **Content digest** | SHA-256 over the sorted list of (part name, part digest) of all **content** parts (§5.2.5). Identifies the document's content independent of compression, writer stamp and thumbnail. |
| **Writer stamp** | Save time (UTC), app version, format version written. Lives in the manifest only. |
| **Format version** | `major.minor` of the on-disk schema (ARCH-R-50). It is the serialised form of SPEC-001's schema version (SPEC-001-R-006; ARCH-R-11). |
| **Feature flag** | A named capability used by a file, in one of three classes: compatible, read-only, incompatible (§5.4.3). |
| **Save** | Replacing the score file at its path with a verified new file made from one snapshot (SPEC-001-R-182). |
| **Clean revision** | The revision last saved (or opened) at this path; the document is "dirty" when its current revision differs. |
| **Backup** | A complete, verified score file in the project's Backups folder holding an earlier saved version. |
| **Recovery data** | The journal and checkpoints of SPEC-020, kept in local application data, never in the project folder. |
| **Main folder** | "[Product] Projects" (default "Jubelle Projects" on the Desktop) [REQ Proj §1]. |
| **Category** | A first-level folder in the main folder [REQ Proj §2]. |
| **Project** | A second-level folder (main folder › category › project) holding one main score file, its project metadata and its subfolders [REQ Proj §3]. |
| **Project metadata** | The hidden folder `.jubelle/` in a project: `project.json`, the card image (§5.10). |
| **Library metadata** | `.jubelle-library.json` in the main folder: categories, their order and display names (§5.9). |
| **Library index** | A rebuildable cache in application data for fast browsing (§5.9.4). |
| **Display name / folder name** | The name the user typed (any Unicode text) / the file-system name derived from it (§5.15). |
| **Name key** | The comparison form of a name: NFC, then Unicode default case folding (§5.15.3). Two names with equal keys are "the same name". |
| **Intent log** | A small crash-safe record of a multi-step file-system operation (rename, move…) in application data, used to complete or undo it after a crash (§5.12). |
| **Repair report** | A plain-language list of what was repaired or left out when opening a damaged or invalid file. |

---

## 5. Normative requirements

Conventions: MUST / SHOULD / MAY as in RFC 2119. Names of files, members and folders in this section are normative unless marked illustrative.

### 5.1 General

**SPEC-010-R-01** The native score file MUST store exactly one SPEC-001 document (SPEC-001-R-006) and nothing that SPEC-001-R-187 lists as derived, except the optional thumbnail (§5.2.6). (ARCH-R-56)

**SPEC-010-R-02** All file operations of this spec MUST run off the UI thread (ARCH §6 I/O thread or worker pool). The UI thread's cost of starting a save MUST be only taking the snapshot and enqueuing the job (§8). Saving, backup and export MUST read only snapshots (SPEC-001-R-186).

**SPEC-010-R-03** Every failure MUST be reported as a value with a stable code, a plain-language message and a recovery action (ARCH-R-38). The messages of §7 are normative in meaning; their wording may be refined by the UI specification. Logs MUST follow ARCH-R-42: no titles, file names or full paths; paths as tokens.

**SPEC-010-R-04** No file inside the main folder, a project folder or next to a score file MAY be created, changed or deleted except by an explicit user action, a save, a backup rotation (§5.7), project creation (§5.11) or a file-system operation the user started (§5.12). In particular, **exports MUST never be generated automatically** [REQ Proj §3 "Important Export Behavior"; APP-054].

### 5.2 Container

#### 5.2.1 Recognition
**SPEC-010-R-05** A score file MUST be a ZIP package whose **first entry** is named `mimetype`, stored without compression and without extra fields, containing exactly the ASCII bytes of the media type `application/vnd.jubelle.score+zip` (working name; registration and final name `[confirm]` with the product name, LR-09). A reader MUST recognise a score file by these bytes at their fixed offset, not by the extension. A template file uses the same container with role `template` in the manifest (§5.2.7).

#### 5.2.2 Allowed ZIP subset
**SPEC-010-R-06** Writers MUST produce, and readers MUST accept only, this subset of APPNOTE: methods 0 (stored) and 8 (deflate); no encryption; no multi-disk archives; no data descriptors (sizes and CRC in the local header); entry names in UTF-8 with general-purpose bit 11 set; ZIP64 records only when a size, offset or entry count exceeds the 32-bit or 16-bit limits; no extra fields other than ZIP64; DOS date/time fixed at 1980-01-01 00:00:00; external attributes 0; no comments. Readers MUST tolerate (ignore) extra fields and an archive comment written by other tools (e.g. a user re-zipping by hand), but MUST reject encryption and unsupported methods with the "damaged or unsupported" outcome (§5.6).

**SPEC-010-R-07** Readers MUST defend against hostile or broken packages, rejecting the package (§5.6, outcome D3) when: an entry name is absolute, contains `..`, a backslash, a drive letter, a control character or an empty segment; two entries have the same name key; local and central headers disagree; entries overlap; the entry count exceeds 200 000; any part's declared uncompressed size exceeds 1 GiB, the total exceeds 4 GiB, or the actual inflated size exceeds the declared size; a deflate stream's expansion ratio exceeds 1 000:1 for a part over 1 MiB. Limits are `[confirm]` against RD-3 measurements and MUST be at least 4× the largest corpus file's figures.

#### 5.2.3 Part layout
**SPEC-010-R-08** The package MUST contain these parts (names normative; `<id>` is the decimal SPEC-001 ID):

| Part | Content | Required | Compression |
|---|---|---|---|
| `mimetype` | media type (§5.2.1) | yes | stored |
| `score/score.json` | the Score root: document UUID, ID allocator state, metadata (SPEC-001-R-007), project metadata (SPEC-001-R-008), players, instruments, staves (§5.5 of SPEC-001), libraries (drum kits, tunings, swing feels, chord-symbol conventions, text styles), style and engraving rules (SPEC-001-R-143 to R-146), playback settings and setups (SPEC-001-R-134 to R-139, R-152, R-153), proofread dismissals (SPEC-001-R-142), the ordered list of flow IDs and layout IDs, the Score's extension store | yes | deflate |
| `score/flows/<flowId>/flow.json` | one flow except its per-staff content: header, bar map, meter and key maps, tempo map, recorded tempo, swing map, structure, system attachments, instrument changes, spanners, timeline markers, linked-passage groups, playback passages, generation records (SPEC-001-R-010) | one per flow | deflate |
| `score/flows/<flowId>/staves/<staffId>.json` | one staff's timeline in that flow: clefs, local meters and keys, staff attachments, cells → voices → items → events → notes (SPEC-001 §5.7) | one per (flow, staff) with content; absent = no cells (all bar rests) | deflate |
| `score/layouts/<layoutId>.json` | one layout (SPEC-001 §5.13, §5.14): settings, style overrides, page setup, breaks, locks, spacers, staff and element overrides, frames, page templates, condensing settings, groups and changes | one per layout | deflate |
| `assets/<sha256>.<ext>` | an embedded image (§5.13.4) | as referenced | stored |
| `blobs/<sha256>.bin` | an opaque binary value, e.g. a plug-in state (SPEC-001-R-152) | as referenced | deflate, or stored if not smaller |
| `ext/<namespace>/<name>` | a part of a kind this version does not know, preserved (§5.4.4) | as present | as found |
| `META/thumbnail.png` | optional first-page thumbnail (§5.2.6) | no | stored |
| `META/manifest.json` | the manifest (§5.2.4) | yes, **last entry** | deflate |

*Reasoning:* splitting by flow and by staff gives natural units for parallel compression, hashing and parsing (RD-1: 40 staff parts; RD-3: 100) and keeps any damage local (a damaged staff part loses one staff of one flow, not the score, §5.6). The manifest is written last so a writer can stream parts and compute digests in one pass.

**SPEC-010-R-09** Entries other than `mimetype` MUST appear in this order: `score/score.json`; for each flow in score order, `flow.json` then its staff parts in score staff order; layouts in score order; assets and blobs by name; `ext/` parts by name; thumbnail; manifest. (Determinism, F7.)

**SPEC-010-R-10** Binary values (plug-in states, any opaque bytes of SPEC-001) MUST be stored as `blobs/` parts and referenced from JSON by digest (`"blob": "sha256:<hex>"`), never embedded as base64. Identical values MUST be stored once. *Reasoning:* base64 costs a third more space and parse time, and plug-in states can be several MB.

#### 5.2.4 The manifest
**SPEC-010-R-11** `META/manifest.json` MUST contain (member names normative):
```json
{
  "format": "jubelle-score",
  "formatVersion": [1, 0],
  "role": "score",
  "documentId": "0f8e3c5a-…-uuid",
  "features": { "incompatible": [], "readOnly": [], "compatible": [], "unverified": [] },
  "writer": { "app": "Jubelle", "appVersion": "1.0.0", "formatVersion": [1, 0], "savedAt": "2027-03-01T14:32:05Z" },
  "contentDigest": "sha256:<64 hex>",
  "parts": [
    { "name": "score/score.json", "kind": "score", "encoding": "json", "required": true, "size": 18234, "sha256": "<64 hex>" }
  ]
}
```
- `role` is `score`, `template`, `checkpoint` (written only by SPEC-020 into application data) or `backup-of` information is **not** stored (a backup is a byte copy of a saved file).
- Every part except `mimetype` and the manifest MUST be listed, with `kind` (`score`, `flow`, `staff`, `layout`, `asset`, `blob`, `extension`, `thumbnail`), `encoding` (`json`, `binary`, `png`, `jpeg`…), `required`, uncompressed `size` and `sha256`.
- Each feature entry is `{ "name": "...", "since": [major, minor] }`.
- The manifest MUST NOT contain the OS, user name, machine name or any path (ARCH-R-54; privacy).

**SPEC-010-R-12** Entries present in the package but not listed in the manifest are **foreign**. Readers MUST ignore them, record them in the repair report only if the user asks for details, and MUST NOT write them back. (Newer Jubelle versions always list their parts, so foreign entries are never Jubelle data.)

#### 5.2.5 Content digest
**SPEC-010-R-13** `contentDigest` MUST be the SHA-256 of the UTF-8 text formed by, for every listed part whose kind is not `thumbnail`, sorted by part name in byte order, the line `<name>\t<sha256 hex>\n`. It MUST be identical for two files whose content parts have identical uncompressed bytes, whatever the compression, writer stamp or thumbnail. It is the document's **fingerprint** for: the journal's base-file check (SPEC-020), backup de-duplication (§5.7), external-change detection (§5.5.6) and duplicate detection on Add to Projects (§5.12.6).

#### 5.2.6 Thumbnail
**SPEC-010-R-14** A writer MAY include `META/thumbnail.png` (first page of the full score, at most 512 px on its long side) taken from the most recent completed layout; it MUST NOT delay the save to produce one (if none is ready, omit it or reuse the previous one only if the content digest is unchanged). Readers MUST NOT require it. It is excluded from the content digest.

#### 5.2.7 Templates
**SPEC-010-R-15** A template file MUST use this container and encoding with `role: "template"`. Creating a score from a template MUST assign a new document UUID and reset metadata dates; the template file is never modified [FB X "supplied templates never overwritten"]. Template libraries and their folders are SPEC-099.

### 5.3 Encoding of model parts (canonical JSON, format 1)

**SPEC-010-R-16** Format 1 encodes every model part as JSON text (RFC 8259) under the canonical profile of this section. This choice is **provisional until the M03 benchmark gate** (§3.2): if, on the reference machine, RD-1 misses the save or open budget of §8 by more than 25% after optimisation, a tagged binary encoding MUST be specified and adopted before format 1.0 is frozen, and this section revised. The decision and measurements MUST be recorded in `DECISIONS.md`.

#### 5.3.1 Canonical form
**SPEC-010-R-17** A writer MUST produce, and the round-trip tests check, this canonical form:
1. UTF-8 without byte-order mark; no insignificant whitespace; a single trailing `\n`.
2. Object members sorted by member name in Unicode code-point order; no duplicate names. (Readers MUST reject duplicate member names as damage.)
3. Strings: only `"` `\` and U+0000–U+001F escaped, the latter as `\u00XX` except `\b \f \n \r \t`; every other character written literally. Lone surrogates and invalid UTF-8 MUST NOT occur (a writer finding one in the model has found a bug: SPEC-010-R-35 applies).
4. Integers within ±(2⁵³ − 1) written as JSON numbers without fraction or exponent; integers outside that range written as decimal **strings** (RFC 8259 §6 interoperability). Readers MUST accept both forms for any integer member.
5. Non-integer numbers (only where SPEC-001 permits non-musical real values, e.g. offsets in staff spaces, dB) written in the shortest form that reads back to the same IEEE-754 double (the "shortest round-trip" form also used by RFC 8785); `-0` written as `0`; NaN and infinities MUST NOT occur.
6. Members whose value equals the schema default MUST be omitted (sparse), **except** in the style dictionary (§5.3.5).
7. Ordered lists in model order; unordered sets (SPEC-001 sets such as ID sets) sorted ascending.

*Reasoning:* sorting members and fixing number forms makes the bytes a function of the model alone (F7) without a hand-maintained member order; sparse defaults keep RD-1 small.

#### 5.3.2 Mapping SPEC-001 objects
**SPEC-010-R-18** Each SPEC-001 object MUST be written as a JSON object containing `id` (its SPEC-001 ID, SPEC-001-R-155), `kind` (a stable schema name of its object kind, e.g. `note`, `slur`, `timelineMarker`), its stored properties, its owned children (as arrays in SPEC-001 order or as keyed objects), and `ext` (its extension store, SPEC-001-R-167) when non-empty. Schema names are fixed by the format schema (SPEC-010-R-22) and never reused for a different meaning.

**SPEC-010-R-19** **IDs MUST be written verbatim** (no renumbering on save), and the allocator counter (SPEC-001-R-156) MUST be written in `score.json`. *Answers SPEC-001 Q-11 (IDs). Reasoning:* journal records, recovery checkpoints and backups refer to IDs; keeping them makes replay against the saved base exact, makes diffs between versions meaningful and keeps determinism (SPEC-001-R-157). IDs reach 2⁵³ only after ~9×10¹⁵ allocations, so in practice they are JSON numbers; rule 4 covers the rest.

**SPEC-010-R-20** **References** (SPEC-001-R-159) MUST be written as members whose names end in `Id` (one reference, an integer or null) or `Ids` (an array of integers). No other member name may end in `Id`/`Ids`. *Reasoning:* this makes references recognisable **without knowing the object kind**, which an older reader needs to preserve unknown objects safely (§5.4.4).

**SPEC-010-R-21** Value types MUST be encoded as:
| SPEC-001 type | JSON form | Example |
|---|---|---|
| Rational (SPEC-001-R-001) | `[n, d]`, normalised, `d > 0` | `[3, 8]` |
| Position (SPEC-001 §5.6.4) | `{"barId": b, "at": [n, d]}` plus `"grace": g` when non-zero | `{"at":[1,4],"barId":812}` |
| Spelled pitch (R-003) | `{"step": "E", "alter": [-1,1], "oct": 5}` (+ `"cents"` when set) | |
| Spelled interval (R-004) | `{"steps": 8, "semis": [14,1]}` | |
| Colour (R-005) | `"#RRGGBBAA"` | `"#E600A9FF"` |
| Date-time | RFC 3339 UTC string | `"2027-03-01T14:32:05Z"` |
| Enumerations | stable lower-camel strings | `"laissezVibrer"` |
| UUID | lower-case canonical string | |
| Rich text (SPEC-001 §5.8.4) | an array of runs `{"t": "text", …style}` with field tokens as `{"field": "title"}` | |

**SPEC-010-R-22** The complete member-level schema for each format version MUST be maintained as a machine-readable JSON Schema document (draft 2020-12) in the implementation repository, generated from or checked against the model's declarations, and versioned with the format. This specification fixes the rules; the schema fixes the names. A schema change without a format-version change MUST fail the build. `[confirm]` that the schema is reviewed as an annex to this spec before format 1.0.

#### 5.3.3 Metadata save stamps
**SPEC-010-R-23** SPEC-001-R-007's **last-modified date** and **application version that last saved it** MUST be treated as *save stamps*: on save the writer fills them from the writer stamp in the serialised output without creating a transaction, and on open the reader sets them from the manifest. Likewise the **composition name** of SPEC-001-R-008 is refreshed at save from the project metadata when the score is a project's main score (§5.12.2). *Reasoning:* a save must not create an undo step or dirty the document. `[confirm]` with the SPEC-001 review and SPEC-020 that these fields are excluded from undo and from the "dirty" test.

#### 5.3.4 Document UUID on copies
**SPEC-010-R-24** Save As, Duplicate Project (§5.12.5), Save as Template and New from Template MUST give the resulting file a **new document UUID** (SPEC-001-R-006), as a save stamp. Ordinary Save and backups keep it. *Reasoning:* the UUID keys recovery data (SPEC-020) and cross-document paste; two different files with one UUID would confuse both. `[confirm]` SPEC-001 ("kept for the file's life" is then read as "for this file and its backups").

#### 5.3.5 Style written in full
**SPEC-010-R-25** The style dictionary (SPEC-001-R-143) MUST be written **in full**: every setting the writing version knows, with its value, including values equal to the built-in defaults. *Answers SPEC-001 Q-11 (style). Reasoning:* F5: improving a default in a later version must not change the look of existing scores. Cost: a few hundred values per score and layout, negligible.

**SPEC-010-R-26** Engraving rules, swing feels, articulation-playback overrides and other sparse parameter maps of SPEC-001 MUST be written sparse (only what the user set), each with the schema version of its parameter set (SPEC-001 Q-17), because their absent entries mean "inherit" by definition, not "default".

### 5.4 Schema and versioning policy

#### 5.4.1 Versions
**SPEC-010-R-27** The format version is `major.minor` (ARCH-R-50). A **minor** increment adds optional members, object kinds, parts or compatible features that an older reader of the same major can skip and preserve. A **major** increment is any change an older reader cannot handle safely (changed meaning of an existing member, removed member, new required encoding). Format 1.0 is the first released version; pre-release files (0.x) carry no compatibility promise and MUST be refused by released versions with a plain message.

**SPEC-010-R-28** Every released format version MUST remain readable by every later Jubelle Next version, forever (ARCH-R-52). The format-history corpus (BENCH-T C5) MUST hold at least three files per released format version, made by the release that introduced it, including RD-2-sized and feature-rich ones.

#### 5.4.2 Reading older files (backward compatibility)
**SPEC-010-R-29** A reader MUST upgrade an older file **in memory** through a chain of pure, tested migration steps (`1.0 → 1.1 → … → current`), each a function on the JSON trees of the parts, before building the model. Opening MUST NOT modify the file on disk.

**SPEC-010-R-30** The first save of a file whose format version is older than the writer's MUST first keep the original as a **pinned backup** named "… (before update to Jubelle <version>)" (§5.7.4), and SHOULD tell the user once, in plain words, that the score will afterwards need this version of Jubelle or later. `[owner]` O-07 (whether to offer "save in the older format").

#### 5.4.3 Feature flags
**SPEC-010-R-31** A writer MUST list in `features` every named feature the file uses that was introduced after format 1.0, in one class:
- **compatible:** an older reader may open, edit and save, preserving the data (§5.4.4);
- **readOnly:** an older reader may open to view, play, print and export, but MUST NOT save the native file (it offers "Save a copy as MusicXML/PDF" only), because its edits could make the data inconsistent;
- **incompatible:** an older reader MUST refuse to open.
A newer **major** version implies all its new features are incompatible. *Reasoning:* finer than major/minor alone; the classification follows the public ext2/3/4 feature-flag model.

**SPEC-010-R-32** On open, a reader MUST compare the file against what it knows:
| Situation | Behaviour and message (meaning) |
|---|---|
| newer major, or any unknown incompatible feature | refuse: "*Song* was saved by a newer version of Jubelle (version X). Please update Jubelle to open it." The file is untouched. |
| unknown readOnly feature | open read-only with a banner: "This score uses features from a newer Jubelle. You can view, play and export it here, but saving needs version X or later." |
| newer minor or unknown compatible feature | open normally with a quiet notice: "Some parts of this score come from a newer Jubelle. They are kept when you save, but can't be shown or edited here." |
| older version | upgrade in memory (R-29); no message until first save (R-30) |

#### 5.4.4 Preservation of unknown data (forward compatibility)
**SPEC-010-R-33** A reader MUST preserve, through editing and saving, every piece of well-formed data it does not understand:
1. **Unknown members of a known object** go into that object's extension store (SPEC-001-R-167) under the key `json:<memberName>` with the raw JSON value, and are written back as the original member on save. They are deleted only if the object is deleted.
2. **Unknown objects inside a known child list or keyed slot** (an unknown `kind`) are kept as **opaque records** in the parent's extension store, with their `id`, their raw JSON and their position (the ID of the preceding known sibling, or "first"). Their IDs and the IDs of their descendants MUST be reserved in the allocator and in the uniqueness check (SPEC-001-INV-001), so new objects never collide with them. They are deleted with their parent.
3. **Unknown parts** listed in the manifest with kind `extension` (or any unknown kind) are kept byte-for-byte and written back under the same name, with the same digest.
4. **References held by preserved data** are recognised by the `Id`/`Ids` naming rule (SPEC-010-R-20). If an edit deletes an object referred to by preserved data, the reader MUST NOT try to repair the preserved data (it does not know the deletion policy) but MUST record the feature or member as **unverified** (next requirement).

**SPEC-010-R-34** When a writer saves a file containing preserved unknown data (any of items 1–3 of R-33), it MUST copy all unknown feature names to `features.unverified` (and add the generic entry `unknownData` if some unknown data has no feature name). A reader that **does** understand an unverified feature MUST, on open, re-validate that feature's data with the full validator (SPEC-001-R-181), repair dangling references with the feature's own deletion policies (SPEC-001-R-161), list any repair in the repair report, and remove the feature from `unverified` at its next save. *Reasoning:* the older version keeps the data but cannot keep it consistent with edits; it leaves an explicit note so the newer version cleans up, instead of trusting stale data.

#### 5.4.5 Settings added later
**SPEC-010-R-35a** Every style setting and every member with a non-trivial default added in format `1.n` MUST define a **value for files older than 1.n**, chosen to reproduce the older behaviour exactly (normally "off" for a new layout feature). The migration (R-29) inserts it. *Reasoning:* F5: an old score looks the same in a new version unless the user changes it.

### 5.5 Saving

#### 5.5.1 The save pipeline
**SPEC-010-R-35** A save of document *D* at revision *r* to path *P* MUST perform these steps, in order:
1. **Snapshot** *S = snapshot(r)* on the UI thread (≤ 1 µs, SPEC-001-R-194) and enqueue the job. Editing continues.
2. **Validate** *S* with the full validator (SPEC-001-R-181). If it fails, nothing is written to *P* (see R-41).
3. **Serialise** all parts from *S* (in parallel), computing each part digest and the content digest.
4. **Check for external change** of *P* (§5.5.6).
5. **Back up** the current file at *P* if required (§5.7.2).
6. **Write a temporary file** *T* in **the same folder** as *P*, created exclusively (fails if it exists), named `.~<random 8 hex>.<ext>.tmp`, and marked hidden on Windows. Write the whole package.
7. **Flush** *T* to stable storage: `FlushFileBuffers` on Windows; `fcntl(F_FULLFSYNC)` on macOS, falling back to `fsync` where the volume does not support it.
8. **Verify** *T* (R-36).
9. **Replace** *P* by *T* atomically (R-37), or by the two-step procedure on volumes without atomic replace (§5.5.4).
10. **Flush the folder** (macOS: `fsync` on the folder's descriptor; Windows: write-through replace, R-37).
11. **Confirm**: re-open *P*, read the manifest, and check its content digest equals the expected one.
12. **Report success**: mark revision *r* clean (§5.5.3), tell SPEC-020 (`onSaved`, §5.8), update the library index and Recent list (FIL-027), then rotate backups (§5.7.3).
If any step from 3 to 11 fails, *T* MUST be deleted if it exists, *P* MUST still hold its previous complete content, and the document stays dirty.

**SPEC-010-R-36** Verification of *T* (step 8) MUST at least: read *T* back through the normal reader's container layer, check the ZIP structure (R-06, R-07), and recompute and compare every part digest and the content digest. It SHOULD also fully decode *T* into a model and compare it for structural equality with *S* (SPEC-001-R-172's notion of equality); this full check MUST run on the first save of each session for each document and on every save after a format upgrade, and SHOULD run on every save while the measured total save time stays within §8. Test builds MUST always run the full check.

**SPEC-010-R-37** On Windows the replace MUST use `ReplaceFileW` when *P* exists (it keeps the file's identity, attributes and security settings, which helps sync clients and Explorer), falling back to `MoveFileExW` with `MOVEFILE_REPLACE_EXISTING | MOVEFILE_WRITE_THROUGH`. Each documented failure code of these calls MUST be mapped so that afterwards either *P* holds the old content or *P* holds the new content; this mapping MUST be covered by fault-injection tests `[confirm]` in the implementation's platform layer. On macOS the replace MUST be `rename(T, P)` followed by the folder flush, and SHOULD first copy to *T* the user-visible metadata of *P* (permissions, Finder tags and colour labels, creation date) so that a save does not lose them.

#### 5.5.2 Retries, locks and failures
**SPEC-010-R-38** Transient failures caused by other programs holding the file (sync clients, antivirus, search indexers: Windows sharing violations and access-denied on an existing file) MUST be retried with growing delays (about 50 ms doubling to 1.6 s) for up to **5 s** in total, without blocking the UI. After that the user gets: "Jubelle couldn't save *Song* because another program is using the file (often a sync or antivirus program). Your changes are safe. [Try again] [Save a copy elsewhere…]". (ARCH-R-48)

**SPEC-010-R-39** Other failures MUST give these outcomes (the document stays dirty; the journal still protects the changes; the old file is untouched):
| Failure | Message (meaning) | Actions |
|---|---|---|
| disk full | "There isn't enough free space on the drive to save *Song*." | Try again · Save a copy elsewhere… |
| folder read-only / no permission | "Jubelle isn't allowed to save in this folder." | Save a copy elsewhere… |
| folder or drive gone (unplugged, network lost) | "The folder of *Song* can't be reached right now." | Try again · Save a copy elsewhere… |
| verification failed (R-36) | "The saved copy didn't check out, so your previous version was kept. Please try again; if it happens again, save a copy elsewhere and report it." | Try again · Save a copy elsewhere… · Report a Bug |
| path too long, name invalid | §5.15 messages | Rename… · Save a copy elsewhere… |

**SPEC-010-R-40** "Save a copy elsewhere…" MUST be a Save As that defaults to the user's Documents folder, and MUST NOT change which file the open document is bound to unless the user chooses Save As.

**SPEC-010-R-41** If pre-save validation (step 2) fails, the writer MUST NOT replace *P*. It MUST instead write the snapshot, unvalidated, as a separate file in the project's Backups folder (or the recovery area for files outside Projects) named "*Song* (unverified copy <date>)", tell the user "Jubelle found a problem in this score and didn't overwrite your saved version. A copy of your current work was kept. Please report this.", and offer Report a Bug. *Reasoning:* an invariant failure is a programming error (ARCH-R-40); the last valid file must win, but the user's work must not be lost either.

#### 5.5.3 Saving while editing; queueing; closing
**SPEC-010-R-42** At most one save per document MUST be in progress. A save requested during a save MUST be queued as one follow-up save of the latest revision at the moment it starts (requests coalesce). The document is clean after a save of revision *r* only if the current revision is still *r* (edits during the save leave it dirty).

**SPEC-010-R-43** Closing a dirty document MUST offer Save / Don't Save / Cancel. Closing or quitting while a save is in progress MUST wait for it, showing progress if it takes more than 0.5 s. "Don't Save" hands the recovery data to SPEC-020's discard policy (O-04).

**SPEC-010-R-44** Save MUST NOT run a licence check and MUST work when the licence is missing or expired (ARCH-R-46).

#### 5.5.4 Volumes without atomic replace
**SPEC-010-R-45** The platform layer MUST classify the target volume (local fixed, removable, network, cloud-provider placeholder volume) and whether replace-by-rename is atomic there. Where it is not known to be atomic (FAT32, exFAT, some network shares `[confirm]` list), step 9 MUST be: (a) rename *P* to `.~<random>.<ext>.old` in the same folder; (b) rename *T* to *P*; (c) flush the folder; (d) delete the `.old` file after step 11 succeeds. At start-up and before opening a file, Jubelle MUST look for `.~*.old` and `.~*.tmp` files beside the file or in project folders it opens: an `.old` whose name partner *P* is missing or fails verification MUST be restored to *P*; leftover `.tmp` files MUST be deleted only after verifying they are not the only copy of a newer version (if a `.tmp` verifies and *P* is missing, it is restored as *P*).

#### 5.5.5 Files on cloud-synced folders
**SPEC-010-R-46** The default main folder is the Desktop [REQ Proj §1], which is often synced (OneDrive "Desktop backup", iCloud "Desktop & Documents"). Jubelle MUST: resolve the Desktop through the OS's known-folder service (so redirected Desktops work); never keep a score file open between operations (open, read, close; write *T*, close, replace); tolerate on-demand placeholders (opening triggers a download; show progress after 0.5 s; allow Cancel; time-out message "*Song* is still downloading from your cloud storage"); and not rely on file locks for correctness. It SHOULD detect conflict copies created by sync clients (a second score file in a project folder with the same document UUID) and show them in the library as "conflicting copy" with Open and "Keep both as separate projects" `[confirm]`.

#### 5.5.6 External changes and the same file opened twice
**SPEC-010-R-47** Jubelle MUST remember, for each open document, the size, modification time and content digest of *P* as last opened or saved. Before step 5, if size or time differ, it MUST re-read the manifest digest; if the content digest differs, the file was changed outside this window. It MUST then ask: "*Song* was changed by another program or computer since you opened it. [Save as a copy…] [Replace it with my version] [Cancel]". Replacing still backs up the external version first (§5.7.2).

**SPEC-010-R-48** Opening a path already open in this Jubelle MUST bring that window forward instead of opening a second copy. Opening a different file whose document UUID equals an open document's UUID MUST open it as a separate document; SPEC-020 keys recovery data by (UUID, path) `[confirm]`.

### 5.6 Opening and integrity

**SPEC-010-R-49** Opening MUST proceed: recognise (R-05) → structural checks (R-06, R-07) → read manifest → version and feature check (R-32) → verify every listed part's size and digest, and the content digest → decode parts (in parallel) → migrate (R-29) → build the model (SPEC-001-R-197) → full validator (SPEC-001-R-181) → look for recovery data for this document (§5.8, R-62). Verification MAY overlap decoding; the model MUST NOT be shown as editable before validation completes (it MAY be shown read-only, e.g. the first page, earlier; §8).

**SPEC-010-R-50** Outcomes (FIL-049; ARCH-R-49):
| Code | Situation | Behaviour |
|---|---|---|
| **D0** | everything verifies | open normally |
| **D1** | only non-required parts damaged (thumbnail) | open normally; drop them silently; log |
| **D2** | some required parts damaged or missing, or invalid by the validator, but `score.json` and the manifest are readable | offer, in this order: (1) "Open the newest backup that is intact (saved <date>)" if one exists (§5.7); (2) recovery data if present (§5.8); (3) "Open what can be read": damaged staff parts become empty bars (rests), damaged flow parts lose their spanners/markers but keep bars from the layouts' references where possible `[confirm]`, damaged layouts are rebuilt from defaults, missing assets become a visible placeholder, missing blobs reset the plug-in to its default state; validator failures are repaired by the documented repair passes (R-52). A **repair report** lists every item in plain language ("Bar 12–40 of Trumpet 2 couldn't be read and are empty"). |
| **D3** | manifest or `score.json` unreadable, or the package is not a valid ZIP | try salvage: scan local headers to find parts when the central directory is damaged; if `score.json` is found and verifies against nothing (no manifest), treat as D2 with "unverified" warning; otherwise offer backups and recovery data only. Message: "*Song* is damaged and can't be opened. Jubelle found these earlier versions: …" |
| **D4** | not a Jubelle file, or encrypted/unsupported | "This file isn't a Jubelle score." (If it is MusicXML or MIDI by content, offer Import, §5.16.) |

**SPEC-010-R-51** A document opened from D2 or D3 MUST open as **unsaved**, titled "*Song* (repaired)", with Save behaving as Save As by default (suggesting "*Song* (repaired)" in the same folder). The damaged original MUST NOT be overwritten or deleted by Jubelle; when the user does save over it explicitly, the damaged file is first kept as a **pinned backup** "… (damaged)". Never silent data loss.

**SPEC-010-R-52** The repair passes MUST be a fixed, documented, tested list, each producing report lines: drop references to missing objects using SPEC-001-R-161 policies; pad or truncate voices to the bar duration with spaces (SPEC-001-INV-014); remove duplicate IDs (keep the first in document order, re-ID the rest); re-create the hidden default tempo mark (INV-038); re-create the full-score and missing part layouts (INV-042); clamp out-of-range values to the nearest valid value. A pass MUST NOT invent musical content.

**SPEC-010-R-53** A missing music or text font MUST NOT be treated as damage: the file opens, the font is substituted for display only, a notice says which font is missing, and the style setting is kept unchanged in the saved file (SPEC-001-R-144; FB X).

### 5.7 Backups

#### 5.7.1 Location and naming
**SPEC-010-R-54** For a project's main score, backups MUST be written to the project's `Backups` folder [REQ Proj §3; FIL-017]. For a score outside the Projects library, backups MUST be written to the application-data backup area, in a folder per document UUID, never beside the user's file `[owner]` O-05. Backup file names MUST be `<folder name of the score> <YYYY-MM-DD> <HH-MM-SS>.<ext>` in **local** time (readable for the owner), with " (2)" etc. on collision; pinned backups append a reason in parentheses ("before update to Jubelle 1.3", "damaged", "before restore"). The order of backups MUST be taken from the writer stamp inside each file, not from names or file times.

#### 5.7.2 Creation
**SPEC-010-R-55** At each save (step 5), if *P* exists and its content digest is not already the digest of the newest backup of this score, Jubelle MUST copy *P* into the backup location crash-safely (write a temporary file in the Backups folder, flush, verify its content digest equals *P*'s, rename into place). A failure to back up MUST NOT block the save, but MUST be reported once per session ("Jubelle couldn't make a backup of *Song*: …") and logged. *Reasoning:* the backup holds the previous version (ARCH-R-20); de-duplication by digest avoids identical backups when the user saves repeatedly without changes.

**SPEC-010-R-56** Backups are complete, ordinary score files. They MUST open on their own, and the library MUST NOT list them as projects.

#### 5.7.3 Rotation
**SPEC-010-R-57** After a successful save, Jubelle MUST delete unpinned backups of that score beyond the retention policy. Default policy (ARCH-R-20) `[owner]` O-02: keep the **10 most recent**, plus the **newest backup of each calendar day for the last 14 days**, plus pinned backups. Retention is a preference (count 1–100; days 0–365; "Keep all"). Rotation MUST never delete: the newest backup; pinned backups; any backup whose digest is not verified to exist elsewhere when it is the only copy of a version still referred to by recovery data. Rotation MUST delete only files it can identify as backups of this score (by name pattern **and** document UUID in the manifest); unknown files in Backups are never touched.

**SPEC-010-R-58** Jubelle SHOULD warn once when a project's Backups folder exceeds 1 GB `[owner]` (large embedded images or plug-in states), offering to reduce retention for that project.

#### 5.7.4 Pinned backups and restore
**SPEC-010-R-59** Pinned backups (format upgrade R-30, damaged original R-51, before restore R-60, and backups the user marks "Keep this version") MUST never be deleted by rotation. "Keep this version" with a user-given label is the hook for version history (FIL-025, owner decision pending).

**SPEC-010-R-60** "Restore this version" MUST open the backup as an unsaved document titled "*Song* (restored from <date>)". Saving it to the main file is an ordinary save, which first pins the current main file as "before restore". Restoring never deletes any backup and never changes the main file without that save.

### 5.8 Autosave and recovery: the file-side interface with SPEC-020

**SPEC-010-R-61** Autosave in Jubelle Next is the **journal and checkpoints of SPEC-020**, stored in local application data (Windows: the local, non-roaming application-data folder; macOS: the user's Application Support folder), **never in the project folder** (ARCH-R-16; F2). By default, autosave MUST NOT write the user's score file (O-03).

**SPEC-010-R-62** This spec provides to SPEC-020 the following operations; SPEC-020 provides the callbacks listed. **Assumed interface, `[confirm]` with SPEC-020:**

| Direction | Operation | Contract |
|---|---|---|
| 010 → 020 | `serialize(snapshot, role) → package bytes` | the same writer as Save; `role: "checkpoint"` for checkpoints; deterministic |
| 010 → 020 | `writeAtomically(path, bytes)` | steps 6–11 of R-35 without backup or library side effects; used for checkpoints |
| 010 → 020 | `load(bytes or path) → (document, report)` | the open pipeline of R-49 (outcomes D0–D3) |
| 010 → 020 | `contentDigest(path)` | reads only the manifest; ≤ 5 ms for any file on local disk |
| 010 → 020 | `documentId(path)` | from the manifest |
| 020 → 010 | `onSaved(documentId, path, revision, contentDigest)` | called by 010 after step 12; SPEC-020 then starts a new journal segment based on this file and deletes superseded records |
| 020 → 010 | `onClosed(documentId, clean)` | clean close marker |
| 020 → 010 | `recoveryCandidates() → list(documentId, basePath, baseDigest, lastChangeTime, title)` | at start-up and on open |
| 020 → 010 | `recover(candidate) → document` | builds the restored document; 010 opens it **unsaved** (ARCH-R-19) |
| both | assets and blobs | a journal record that adds an image or plug-in state MUST carry its bytes (or a checkpoint must), because the saved file may not contain them yet `[confirm]` |

**SPEC-010-R-63** Recovery entry points (FIL-016). Jubelle MUST offer recovery:
1. **at start-up**, for every recovery candidate without a clean-close marker (ARCH-R-19): "Restore your unsaved changes to *Song* (last change at 14:32)?" [Open restored copy] [Compare] [Discard] (discard asks again: "Your unsaved changes will be lost.");
2. **when opening a file** for which recovery data newer than the file exists (same UUID and base digest): "There are unsaved changes to *Song* from <time>. [Open with the changes] [Open the saved version]";
3. when the recovery data's base file **changed or disappeared**: SPEC-020 decides what can be replayed; this spec opens the result unsaved and suggests Save As in the original folder `[confirm]` SPEC-020;
4. from **File › Recover › Backups…** and the project card's "Versions and backups…": the list of backups (date, time, pinned label) with Open and Restore (§5.7.4);
5. from **File › Recover › Unsaved work…**: every recovery candidate, including discarded ones still kept (O-04);
6. from the damaged-file flow (R-50).
A restored document MUST NOT silently overwrite any file (ARCH-R-19).

**SPEC-010-R-64** Recovery MUST work offline, with no licence, and in safe mode (ARCH §5.3).

### 5.9 The main folder and the library

#### 5.9.1 Main folder
**SPEC-010-R-65** At first start, Jubelle MUST create the main folder named "`<Product name> Projects`" ("Jubelle Projects" unless the product name changes, LR-09) on the user's Desktop as resolved by the OS known-folder service [REQ Proj §1; APP-091]. If a folder with that name exists and contains `.jubelle-library.json`, it is adopted; if it exists without it, Jubelle MUST ask whether to use it (and adopt any project folders found) or create "Jubelle Projects (2)". The user MUST NOT be asked for a location at first start.

**SPEC-010-R-66** The location MUST be changeable in Settings and remembered (application settings). Changing it MUST offer: (a) **use a different folder** (adopt or create a library there; the old folder is left as it is); (b) **move my projects there**: copy everything, verify every score's content digest and every file's size, then, after the user confirms, remove the old folder's contents. A move MUST be resumable after a crash (intent log, §5.12.1) and MUST refuse a destination inside the current main folder or vice versa.

**SPEC-010-R-67** If the main folder is missing at start (deleted, renamed, drive unplugged), Jubelle MUST say so and offer: Locate… · Create a new one here · Try again. It MUST NOT silently re-create an empty main folder at the old path (which would make the projects look lost).

#### 5.9.2 Categories
**SPEC-010-R-68** Categories are the first-level folders of the main folder [REQ Proj §2; APP-052]. On first creation of a library, Jubelle MUST create the categories **Big Band - Jazz Band, Concert Band, Orchestra, Small Ensembles, Other** (the owner's example list; default set `[confirm]` O-09).

**SPEC-010-R-69** Category operations, all inside Jubelle [REQ Proj §2 "without File Explorer or Finder"]:
- **Create:** derive the folder name (§5.15); refuse a name key equal to an existing category's; create the folder; record it.
- **Rename:** rename the folder (case-only renames via an intermediate name, §5.15.4); update the library metadata; projects inside keep everything (references are relative, §5.10.2).
- **Delete:** refused while the category holds any project [FB AF]: "Move or delete the projects in *Concert Band* first." An empty category folder is deleted; a folder that holds non-project files is left on disk and only removed from the list, with a note.
- **Reorder:** changes only the order stored in the library metadata.
- **Move a project between categories:** §5.12.3.

#### 5.9.3 Library metadata
**SPEC-010-R-70** The main folder MUST contain `.jubelle-library.json` (hidden on Windows), written atomically, with: `schema` version, library UUID, and the ordered list of categories `{ "id": uuid, "displayName": "...", "folder": "..." }`. Folders in the main folder that are not listed MUST be adopted as categories at the next scan (appended to the order), and listed categories whose folder is gone MUST be dropped from the list after the user is told once.

#### 5.9.4 Library index
**SPEC-010-R-71** The library index (ARCH §11.4: SQLite in application data) MUST be a cache: deleting it MUST lose nothing, and it MUST be rebuildable from `.jubelle-library.json` and the projects' `project.json` files. It holds per project: project UUID, relative path, display name, category IDs, tags, document UUID, main score file name, last-saved time, content digest, card thumbnail cache. It MUST NOT be stored inside the main folder (keeps the synced folder free of database side files, ARCH-R-48).

**SPEC-010-R-72** Scanning MUST read only folder listings and the small metadata files; it MUST NOT open score files (on cloud folders that would download them). A full rebuild MUST meet §8. Recent files (FIL-027; FB AF "correct after restart, rename or move") MUST be stored as project UUIDs (for projects) or paths (for other files), so that rename and move never break them.

### 5.10 Project folders and project metadata

#### 5.10.1 Structure
**SPEC-010-R-73** A project folder MUST have this structure [REQ Proj §3; APP-053; ARCH §11.4]:
```
<Main folder>/<Category>/<Project folder name>/
├── <Project folder name>.<ext>        main score file
├── .jubelle/                          project metadata (hidden)
│   ├── project.json
│   └── card.<jpg|png>                 card image, if chosen (§5.13)
├── Backups/
├── PDF Exports/
│   ├── Full Score/
│   ├── Individual Parts/
│   └── Combined Parts/
├── Audio Exports/
├── Video Exports/
├── Other Exports/
└── Pictures/                          created only when first used (§5.13.3) [confirm]
```
All subfolders except `Pictures` MUST be created when the project is created; the export folders stay empty until the user exports (R-04; APP-054). The folder names are the owner's English names; if the interface is later localised, existing folders are **not** renamed, and `project.json` maps each role to its folder name so Jubelle finds them whatever they are called `[confirm]` O-10.

*Refinement of ARCH §11.4:* `project.json` moves into a hidden `.jubelle/` folder with the card image, so the project folder shows only what the owner listed. Explorer and Finder copies include hidden files, so nothing is lost when a folder is copied by hand.

**SPEC-010-R-74** A missing subfolder MUST be re-created when it is next needed (an export or a backup), never earlier, and its absence is not an error.

#### 5.10.2 project.json
**SPEC-010-R-75** `.jubelle/project.json` MUST be written atomically (same procedure as R-35 steps 6–11, no backup) and contain:
| Member | Meaning |
|---|---|
| `schema` | version of this metadata format |
| `projectId` | UUID, created with the project; identifies it in the library whatever its folder is called |
| `displayName` | the composition name as typed (any Unicode) [REQ §4 "Composition Name"] |
| `mainScore` | the main score's file name, **relative to the project folder** |
| `documentId` | the main score's document UUID (for recovery and conflict-copy detection) |
| `categoryId` | the category whose folder holds the project (UUID from the library metadata) |
| `extraCategoryIds` | further categories the project is listed in, without copying files [FB AF "a score can be in several categories"] |
| `tags` | list of strings (case-insensitive and shared across categories; APP-092) |
| `folders` | role → folder name, for `backups`, `pdfFullScore`, `pdfParts`, `pdfCombined`, `audio`, `video`, `other`, `pictures` |
| `card` | `{ "file": "card.jpg", "crop": [x, y, size] in 0–1 of the stored image, or "auto" }` or absent |
| `created`, `lastSaved` | RFC 3339 |
| `importedFrom` | for Add to Projects: `{ "fingerprint": "sha256:…", "originalName": "…" }` (no full path; §5.12.6) |
Paths in this file MUST be relative and use `/`. No absolute path MAY be stored anywhere in a project or score [REQ Proj §3 "Moving or renaming a project should not break its internal file references"; ARCH-R-54].

**SPEC-010-R-76** If `project.json` is missing or unreadable but the folder holds exactly one score file, Jubelle MUST re-create the metadata from the score (display name from the score's composition name, new project UUID if none can be recovered from the index) and tell the user nothing beyond a log line. If several score files exist, the main score is the one whose name matches the folder, else the most recently saved; the others are listed under the project as "other scores".

### 5.11 Creating a project

**SPEC-010-R-77** New Score [REQ §4; APP-056; FB AF] MUST create a project as one crash-safe operation:
1. derive the folder name from the composition name (§5.15) and resolve duplicates (§5.12.4); show the user "Will be saved in: Jubelle Projects › *Category* › *Name*", and a note when a number will be added;
2. create a staging folder `.~new-<random>` in the category folder; create all subfolders and `.jubelle/project.json` in it;
3. save the new score into it with the full save pipeline (R-35; no backup);
4. rename the staging folder to the final name; if the name was taken in the meantime, choose the next free number and retry;
5. update the library index.
If any step fails, the staging folder MUST be removed completely and the user told plainly; the new score stays open, unsaved, with Save As available [FB AF "If creation fails, the empty folder is removed"]. *Reasoning:* the final folder appears in one rename, complete, so neither the library nor a sync client ever sees a half-made project.

**SPEC-010-R-78** Creating a project MUST NOT generate any export (R-04).

### 5.12 File-system operations on projects

#### 5.12.1 Intent log
**SPEC-010-R-79** Every operation of this section that takes more than one file-system step MUST be recorded before it starts in an **intent log** in application data (one small file per operation, written atomically): operation, project UUID, source and destination relative paths, the planned steps, and the step reached (updated after each step). At start-up and before the library is shown, Jubelle MUST finish or undo every logged operation: it inspects which names exist, completes the remaining steps if the destination is consistent, otherwise reverses the completed ones; it then deletes the log entry and tells the user only if something could not be completed. (ARCH §11.4)

#### 5.12.2 Rename
**SPEC-010-R-80** Renaming a composition [REQ Proj §3; APP-055; FB AF] MUST:
1. derive the new folder name; refuse if its name key equals another project's folder in the same category (offer the next free number);
2. if the score is open, wait for any save in progress and hold further saves until the rename completes;
3. log the intent; rename the main score file inside the folder to the new name; rename the project folder (both are renames within one parent, so each is atomic); update `project.json` (`displayName`, `mainScore`); update the index and any open window's path;
4. offer, separately, to change the printed title too, as an ordinary undoable edit (SPEC-021) [FB AF].
Backups and existing exports keep their names (they record history) `[confirm]` O-11. The score's composition name is refreshed at its next save (R-23).

#### 5.12.3 Move between categories
**SPEC-010-R-81** Moving a project [REQ Proj §3 "movable between categories without losing their score files or exports"] MUST rename the project folder into the other category folder (one atomic rename when both are on one volume), after resolving a name collision there (R-82). If the category folders are on different volumes (e.g. a category folder that is a link to another drive), it MUST copy, verify (content digests of all score files, sizes of all files), then delete the source, under the intent log. Adding or removing **extra** categories changes only `project.json`.

#### 5.12.4 Duplicate names
**SPEC-010-R-82** A new or renamed or moved project MUST never overwrite or merge into an existing folder [REQ Proj §3 "Duplicate composition names should not overwrite existing projects"]. When the derived folder name's key matches an existing entry in the target category (any file or folder, not only projects), Jubelle MUST use "`<name> (n)`" with the smallest n ≥ 2 that is free, and tell the user beforehand. The display name keeps what the user typed; the score file gets the same suffix as the folder `[confirm]` O-08. Comparison MUST use name keys (§5.15.3), because the default file systems of both platforms treat names differing only in case (and, on APFS, normalisation) as the same.

#### 5.12.5 Duplicate and delete
**SPEC-010-R-83** "Duplicate project" SHOULD exist (the owner asked for copies that protect an original [OM 17:31]): it copies the folder to "`<name> (copy)`" (then numbers), gives the copy a new project UUID and its score a new document UUID (R-24), and does not copy Backups or exports unless the user ticks them.

**SPEC-010-R-84** Deleting a project MUST move the whole project folder to the operating system's Recycle Bin / Trash, never delete it permanently, after a confirmation naming the project and saying that its backups and exports go too. If the volume has no trash, Jubelle MUST say the deletion is permanent and require a second confirmation.

#### 5.12.6 Add to Projects (files from outside)
**SPEC-010-R-85** A score opened from outside the library MUST show a slim bar "This score isn't in your Projects. [Add to Projects…] [Not now]", asked once on first save, with "Don't ask again for this file" stored in application settings keyed by document UUID and path (never in the file) [FB G, FB Y; APP-059, APP-093].

**SPEC-010-R-86** Add to Projects MUST ask for category and name, create the project as in §5.11, and **copy** the file into it as the main score (new document UUID only if that UUID is already used by a project in the library). The original file MUST never be moved, changed or deleted [FB G "the original is never moved or changed"]. A MusicXML or MIDI file is imported (SPEC-012, SPEC-013) into a new native score that becomes the main score; the original file is not copied into the project `[owner]` O-06.

**SPEC-010-R-87** Duplicate detection [FB Y "by original path and content fingerprint"]: before adding, Jubelle MUST compare the file's fingerprint (the content digest for native files; SHA-256 of the file bytes for other formats) and its original path (kept in the library index only, never in the project) with the library; on a match it says "This score is already in your Projects as *Song* (Big Band - Jazz Band). [Open it] [Add another copy]". Import… MUST accept several files at once, with one summary at the end.

#### 5.12.7 Changes made outside Jubelle
**SPEC-010-R-88** At every library scan Jubelle MUST reconcile what it finds: a project folder renamed or moved by hand is recognised by its `projectId` (no duplicate entry); a project folder copied by hand (two folders with one `projectId`) MUST give the copy a new `projectId` and, at its first save, a new document UUID, with a quiet note; a project whose folder vanished is shown as "missing" with Locate… and Remove from list; a folder with a score file but no metadata is adopted (R-76).

### 5.13 Pictures

#### 5.13.1 Card images
**SPEC-010-R-89** A project has at most one card image [FB G, FB X, FB AF; APP-058], stored **in the project folder** (`.jubelle/card.<ext>`), never in the score file, referenced relatively, so it survives restart, rename and move. Choosing an image MUST copy it (never reference the original), apply its orientation tag, remove all embedded metadata (camera data and **location**, for privacy), downscale to at most 2048 px on the long side, and re-encode as JPEG (quality 90) or PNG (if it has transparency). Crop: a square region stored in `project.json`, or "auto-centre". Cancel keeps the old image; Remove deletes the file and restores the default tile. The score file is never touched.

**SPEC-010-R-90** Accepted card image inputs: PNG and JPEG; HEIC/HEIF and WebP where the operating system can decode them `[confirm]` O-12; at most 50 MB and 100 megapixels. Decoding MUST run in a worker with these limits checked before full decoding; a failure says "Jubelle can't read this picture. Try a JPEG or PNG file."

#### 5.13.2 Thumbnails
**SPEC-010-R-91** The square card thumbnail shown in the library MUST be cached in the index (R-71), regenerated from the card file and crop when missing.

#### 5.13.3 The Pictures folder
**SPEC-010-R-92** The optional `Pictures` folder (owner decision P4, FB G) is for the user's own pictures for the project. Jubelle MUST create it when the user first chooses "Add pictures…" or "Open Pictures folder", MUST NOT read or modify its content except to list it, and the score never refers to it. `[confirm]` whether it should be created with every project instead.

#### 5.13.4 Images inside scores
**SPEC-010-R-93** Images placed in a score (title-page and frame images, SPEC-001-R-124) MUST be **embedded** in the score file as `assets/<sha256>.<ext>` parts with their original bytes (no recompression, preserving print quality) and referenced by digest. *Answers SPEC-001 Q-11 (images): embedded, because F2.* Accepted formats in format 1.0: PNG and JPEG; SVG and PDF graphics are `[confirm]` (useful for logos, but SVG needs a sanitised subset). Limits: 25 MB per image, 250 MB of assets per score `[confirm]`, with a plain refusal message beyond them. Identical images are stored once.

**SPEC-010-R-94** The writer MUST include exactly the assets and blobs referenced by the snapshot being saved. The in-memory asset store MUST keep an asset while any revision in the undo history or any unflushed journal record refers to it, so undo can restore a deleted image (SPEC-020 interface, R-62).

### 5.14 Export destinations (shared rules)

**SPEC-010-R-95** For a project's main score, export jobs (ARCH-R-22) MUST default their destination to [REQ Proj §3 "Important Export Behavior"; APP-054; FIL-020]:
| Export | Folder |
|---|---|
| PDF full score | `PDF Exports/Full Score` |
| PDF of individual parts (one file per part) | `PDF Exports/Individual Parts` |
| combined parts PDF | `PDF Exports/Combined Parts` |
| audio, stems, drum-component stems | `Audio Exports` (a batch of stems in a subfolder `<Title> stems <date>`) |
| video | `Video Exports` |
| MusicXML, MIDI, SVG, PNG and anything else | `Other Exports` |
The user MAY choose another folder for one export; the default does not change. For scores outside the library the default is the score's own folder `[confirm]`.

**SPEC-010-R-96** Exports MUST be written by the same temporary-file-then-replace procedure (steps 6–10 of R-35, no backup). When the destination file exists, Jubelle MUST ask "Replace" or "Keep both" (the latter adds " (2)"), with "Do this for all" in batch exports; the default answer is `[owner]` O-13. File names MUST follow §5.15 (part names such as "03 Tenor Sax 1" for librarian export, FIL-034, are defined by SPEC-054).

### 5.15 Names and paths across Windows and macOS

#### 5.15.1 Deriving file-system names
**SPEC-010-R-97** A folder or file name derived from a user's text (composition, category, part, export) MUST be made by: (1) normalising to Unicode **NFC**; (2) replacing each of `< > : " / \ | ? *` and every control character (U+0000–U+001F, U+007F) with "-", and collapsing runs of "-" and spaces; (3) removing leading and trailing spaces and dots, and a leading "~" or "."; (4) if the result (or its part before the first dot) is a Windows reserved device name (CON, PRN, AUX, NUL, COM1–COM9, LPT1–LPT9, and their superscript-digit variants, per Microsoft's naming documentation, case-insensitive), appending " -"; (5) limiting the name to **100** characters (counted in UTF-16 code units, cutting only at grapheme boundaries) `[confirm]`; (6) if empty, "Untitled". The display name keeps the original text. These rules apply on **both** platforms, so a project made on a Mac is valid on Windows (REQ §10; FIL-037).

**SPEC-010-R-98** File names written inside the score package are ASCII only (§5.2.3), so the container never depends on name encodings.

#### 5.15.2 Long paths
**SPEC-010-R-99** On Windows, Jubelle MUST perform all file operations with extended-length paths (the `\\?\` form or a long-path-aware application manifest), so that projects in deep folders (e.g. under a redirected OneDrive Desktop) work beyond the 260-character MAX_PATH limit. Because other programs (PDF viewers, e-mail, older tools) may still fail beyond it, Jubelle SHOULD, when creating or renaming a project, compute the longest path the project will normally produce (the deepest export with a typical part name) and, if it exceeds **240** characters, suggest a shorter name: "This name makes some file paths very long, which some programs can't open. Use a shorter name?" On macOS the limits are 255 UTF-8 bytes per name and 1024 bytes per path; exceeding them gives a plain refusal.

#### 5.15.3 Comparing names
**SPEC-010-R-100** Names MUST be compared by **name key**: NFC normalisation then Unicode default case folding. Names read back from the file system MUST be normalised to NFC before comparison or display (macOS volumes may return decomposed forms). Jubelle MUST NOT assume the file system is case-sensitive or case-insensitive: it MUST behave identically on both (case-sensitive APFS volumes and case-sensitive NTFS folders exist).

#### 5.15.4 Case-only and normalisation-only renames
**SPEC-010-R-101** A rename whose old and new names have the same key (e.g. "song" → "Song") MUST be done in two steps through a temporary unique name, under the intent log, because case-insensitive file systems may treat a direct rename as a no-op.

#### 5.15.5 Volumes
**SPEC-010-R-102** Projects MUST work on NTFS, APFS, HFS+ (read and write), exFAT and FAT32 (removable drives, with the non-atomic save of §5.5.4) and SMB network shares (best effort, with the same safety rules). A project folder copied between Windows and macOS by USB drive, network or cloud MUST open with all references intact (FIL-037).

### 5.16 Interchange hooks (shared by SPEC-012 and SPEC-013)

**SPEC-010-R-103** A **format registry** MUST identify files by content first, then extension: native (`mimetype` bytes, R-05), MusicXML (`.musicxml`, `.xml` with a `score-partwise` or `score-timewise` root; `.mxl` ZIP with `META-INF/container.xml`), Standard MIDI File (bytes "MThd"). Opening a non-native format through File › Open MUST behave as Import.

**SPEC-010-R-104** An **importer** MUST have the shape `import(bytes, options) → (new document, ImportReport)`: it builds a new, unsaved document through the edit layer as one transaction (ARCH §13.1), assigns a new document UUID, sets the composition name from the file's title or file name, and never writes any file. The **ImportReport** is shared by all importers: a list of entries `{ code (stable), severity (info, approximated, repaired, skipped), location (flow, bar number, staff name, as text for the user), message (plain language) }`, shown after import and available later from the score (FB G; FIL-028).

**SPEC-010-R-105** An **exporter** MUST have the shape `export(snapshot, scope (whole score, layout IDs), options) → bytes or file set`, run as a background job, and write through R-96 into the destination of R-95.

**SPEC-010-R-106** Importing the same external file twice MUST be detected by its fingerprint (R-87) [FB G "importing the same file twice does not duplicate it"].

---

## 6. Invariants

On disk, after any completed operation of this specification:
- **SPEC-010-INV-01** Every score file at a path the user knows is a complete package whose manifest digests verify (or it is the user's own damaged file, which Jubelle never wrote).
- **SPEC-010-INV-02** For every save, the file at *P* is either the previous complete version or the new complete version; never a mixture, never absent (except transiently on volumes of §5.5.4, with a recoverable `.old`).
- **SPEC-010-INV-03** No score file and no project metadata contains an absolute path.
- **SPEC-010-INV-04** Each project folder has exactly one `projectId`, unique in the library; each library category has a unique name key.
- **SPEC-010-INV-05** No two entries in one folder created by Jubelle have equal name keys.
- **SPEC-010-INV-06** The content digest in a manifest equals the digest computed from its listed parts.
- **SPEC-010-INV-07** Every asset and blob referenced by the model exists in the package; every asset and blob in the package is referenced (no garbage).
- **SPEC-010-INV-08** Saving the same snapshot twice (with the same writer stamp) gives byte-identical packages; with different stamps, identical content parts and content digest (ARCH-R-53).
- **SPEC-010-INV-09** Load(save(S)) is structurally equal to S (SPEC-001-R-172 equality), including IDs, order and extension stores.
- **SPEC-010-INV-10** No export file exists that the user did not request.

---

## 7. Operations and behaviours (summary, including errors)

| Operation | Requirements | Error outcomes |
|---|---|---|
| Save | R-35 to R-44 | locks (R-38), disk full, permission, unreachable, verification failed (R-39), invalid model (R-41), external change (R-47) |
| Save As / Save a copy | R-24, R-35, R-40 | as Save |
| Open | R-49 to R-53, R-32 | D1–D4, newer version, read-only |
| Backup | R-54 to R-60 | backup failure reported, save continues (R-55) |
| Recover | R-61 to R-64 | per SPEC-020 |
| New project | R-77, R-78 | staging removed; unsaved score kept open |
| Rename / move / duplicate / delete project | R-79 to R-84 | collision (R-82), intent-log completion, trash unavailable (R-84) |
| Category create / rename / delete / reorder | R-68 to R-70 | non-empty delete refused |
| Change main folder | R-66, R-67 | missing folder |
| Add to Projects / Import | R-85 to R-87, R-103 to R-106 | duplicate found; import report |
| Card image | R-89 to R-91 | unreadable picture |
| Export destination | R-95, R-96 | replace / keep both |

All messages follow F8: they name the score or folder by the name the user knows, say what happened and what is safe, and give actions.

---

## 8. Performance and quality targets

Measured on the reference machines of ARCH §9.2 (RM-W, RM-M) `[owner]` with a local SSD, release build, median of 10 runs with p95 reported, using the BENCH-T documents (RD-1 = ORCH-40×300, RD-2 = BB-18×200, RD-3 = 100 × 1 000 stress).

| ID | Operation | Document | Target |
|---|---|---|---|
| SPEC-010-P-01 | Save: UI-thread time (snapshot + enqueue) | any | ≤ 2 ms (ARCH budget 16 ms) |
| SPEC-010-P-02 | Save complete (validate, serialise, write, flush, verify level 1, replace, confirm), excluding backup copy | RD-1 | ≤ 400 ms median, ≤ 800 ms p95 (ARCH §9.2) |
| SPEC-010-P-03 | as P-02 | RD-2 | ≤ 150 ms median |
| SPEC-010-P-04 | as P-02 | RD-3 | ≤ 3 s median |
| SPEC-010-P-05 | Full verification (decode + structural compare) extra | RD-1 | ≤ 300 ms |
| SPEC-010-P-06 | Backup copy (R-55) | RD-1 file | ≤ 150 ms, overlapped with serialisation |
| SPEC-010-P-07 | Open: file → validated model (excluding layout) | RD-1 | ≤ 500 ms median (of which model build ≤ 150 ms, SPEC-001-R-197; validator ≤ 200 ms, SPEC-001-R-196) |
| SPEC-010-P-08 | Open: file → model ready for first-page layout (validation may continue) | RD-1 | ≤ 300 ms, so ARCH's "open → first page ≤ 0.8 s" leaves ≥ 500 ms for layout and drawing |
| SPEC-010-P-09 | Open | RD-2 | ≤ 200 ms to validated model |
| SPEC-010-P-10 | Open | RD-3 | ≤ 4 s to validated model |
| SPEC-010-P-11 | File size | RD-1 / RD-2 | ≤ 4 MB / ≤ 1.5 MB, without assets `[confirm]` after the prototype |
| SPEC-010-P-12 | Extra peak memory during save | RD-1 | ≤ 64 MB above the open document |
| SPEC-010-P-13 | Content digest of a file (manifest only) | any | ≤ 5 ms |
| SPEC-010-P-14 | Library scan, cold, from metadata only | 1 000 projects in 10 categories | ≤ 3 s; with a warm index, first library view ≤ 300 ms |
| SPEC-010-P-15 | Rename or move a project (same volume) | any | ≤ 500 ms, excluding cloud-sync activity |
| SPEC-010-P-16 | Create a project (folders + first save) | RD-2-sized template | ≤ 1 s |
| SPEC-010-P-17 | Data at risk after a crash | any | none of the saved file; unsaved edits per SPEC-020 (≤ 1 s, ARCH-R-17) |

The current Jubelle black-box observation for "open + save" of a 39-staff, 285-bar score is 8.1 s (FB M); P-02 + P-07 must beat it on the owner's machine with ORCH-39×285, measured as BR §8 requires (same document, same operations).

Quality targets: 0 damaged saved files and 0 lost saved versions in the fault-injection suite (§9.4); 0 crashes and 0 hangs over 24 h of reader fuzzing per release (§9.5).

---

## 9. Test obligations

### 9.1 Round trip and determinism
- **T-01 (INV-09)** For every C2, C3, C4 corpus document and RD-1 to RD-4: save, load, compare structurally (all objects, properties, IDs, order, extension stores, assets, blobs). Zero differences.
- **T-02 Property-based round trip:** with SPEC-001's random-document and random-command generators (SPEC-001-R-201), after every 50 commands: save → load → equal; ≥ 10 000 cases per CI run, ≥ 1 000 000 nightly before release `[confirm]` CI budget.
- **T-03 (INV-08)** Save the same snapshot twice: identical bytes with a fixed clock; identical content digest with different clocks; identical content bytes on Windows and macOS (cross-platform golden: the same generated document saved on both, compared byte by byte).
- **T-04 Canonical form:** a validator checks every written JSON part against R-17 (sorted members, number forms, escapes, sparse defaults, full style) and the format's JSON Schema (R-22).
- **T-05 Owner checks** [FB AI]: open, edit, save, close and reopen with the edit kept; save over an existing file; linked passages, custom timeline markers, recorded tempo, proofread "intentional" marks, condensing settings and overrides, plug-in presets all survive save and reopen [REQ; FB V; FB W].

### 9.2 Compatibility
- **T-06 Backward:** every C5 file of every released format version opens, validates and equals its stored expected model; migrations each have unit tests.
- **T-07 Forward (synthetic newer version):** a test writer produces "format 1.(n+1)" files with unknown members, unknown object kinds (with references by the `Id` rule), unknown parts, and compatible / readOnly / incompatible features. The current reader must: preserve all unknown data byte-exactly through open → random edits → save (except where the owning object was deleted); refuse incompatible; open readOnly as read-only; list `unverified` correctly. A "newer" reader built in the test then repairs the unverified data (R-34).
- **T-08 Old-value defaults (R-35a):** each setting added after 1.0 has a test showing an older file renders identically before and after the upgrade (layout golden).

### 9.3 Integrity and damage
- **T-09** For a sample of files, flip each byte (or a random 10 000 bytes for large files), truncate at every 1/1000th of the length, delete each part, and swap parts between files: the reader must never crash or hang, never report D0 for damaged content (except harmless changes in ignored bytes), and give the outcome of R-50 with a correct repair report.
- **T-10** Hostile packages (R-07): path traversal, absolute names, duplicates by name key, ZIP bombs, overlapping entries, huge counts: rejected within 100 ms, memory bounded.
- **T-11** Repair passes (R-52): one test per pass; repaired documents validate; no invented content.

### 9.4 Crash safety (fault injection; BENCH-T §3.6)
- **T-12** Kill the process at every step boundary of R-35 and at ≥ 10 000 random points per release during save, backup, project creation, rename, move, category operations and main-folder move. After restart: the score file is the old or the new complete version (INV-02); intent logs complete or reverse (R-79); no orphaned staging folders or temp files remain after start-up cleanup; nothing the user saved is lost.
- **T-13 Power-loss simulation:** a recording file-system layer captures writes, flushes and renames, then replays every prefix and every reordering allowed between flushes (method of Pillai et al., 2014); each replayed state must satisfy INV-01/02.
- **T-14** Full disk, read-only folder, folder deleted during save, drive unplugged (removable-volume simulation), file held open by another process (R-38 retries, then message), external modification between open and save (R-47).
- **T-15 Non-atomic volumes:** the two-step procedure on exFAT and FAT32 images, with kills at each step; `.old`/`.tmp` recovery (R-45).
- **T-16** Each Windows replace failure code is produced (by a test hook in the platform layer) and checked against R-37.

### 9.5 Fuzzing
- **T-17** Coverage-guided fuzzing of the container reader, the JSON part decoder and migrations, `project.json`, `.jubelle-library.json` and intent-log readers: 24 h per release; every finding becomes a C6 corpus item (BENCH-T §3.5).

### 9.6 Projects and names
- **T-18** Folder structure after New Score equals R-73; no export files exist (INV-10); creation failure leaves no folder (R-77).
- **T-19 Names:** a table-driven test over: accented Latin (precomposed and decomposed), CJK, Arabic and Hebrew, emoji with modifiers, combining marks, every forbidden character, reserved device names with and without extensions, trailing dots and spaces, 100+ character names, names differing only in case or normalisation; on NTFS, APFS case-insensitive, APFS case-sensitive, exFAT. Expected derived names, collision suffixes and successful round trips across platforms [FB AF "accented (non-ASCII) file names"].
- **T-20 Long paths:** projects at depth producing 300+ character paths on Windows open, save, back up and export; the warning of R-99 triggers at 240.
- **T-21 Rename, move, duplicate, delete, case-only rename:** references intact; Recent list correct after restart, rename and move [FB AF]; open documents follow; backups untouched.
- **T-22 External changes (R-88):** folder renamed, moved, copied, deleted, metadata deleted, by a test harness outside Jubelle; library reconciles without duplicates or loss.
- **T-23 Cross-platform:** a project created on Windows, copied to macOS by exFAT USB stick and by a cloud folder, edited and saved, copied back: opens with everything intact (FIL-037).
- **T-24 Card images:** EXIF orientation applied; location and camera metadata absent after import (byte-level check); limits enforced; survives rename and move [FB X].
- **T-25 Add to Projects:** original file byte-identical and same modification time afterwards; duplicates detected by path and by fingerprint; several files at once [FB G, FB Y].

### 9.7 Backups and recovery
- **T-26** Rotation keeps exactly the policy's set over a simulated 60-day sequence of saves; pinned backups survive; unknown files untouched; de-duplication by digest.
- **T-27** Restore flow never overwrites without a save and pins "before restore" (R-60).
- **T-28** With SPEC-020: crash after N edits, restart, recovery offered (R-63 entry 1); open the file with newer recovery data (entry 2); base file changed or deleted (entry 3).

### 9.8 Performance
- **T-29** Benchmarks for every target of §8 (B-OPEN-1, B-SAVE-1, B-SAVE-2, B-RECOVER and the library scan), gated as BENCH-T §3.7. The M03 encoding gate (R-16) is a recorded run of P-02 and P-07 on RD-1 and RD-3.

### 9.9 Traceability
- **T-30** Every requirement and invariant of this specification is linked to at least one test ID in the implementation repository's test register.

---

## 10. Interfaces assumed from parallel specifications

| Spec | Assumption | Status |
|---|---|---|
| SPEC-020 (undo, journal, recovery) | the interface of R-62; journal in local application data; recovery documents open unsaved; recovery keyed by (document UUID, path); journal records carry new asset and blob bytes; save stamps (R-23) are not undoable and don't dirty the document; base-file check by content digest | `[confirm]` |
| SPEC-021 (editing operations) | the printed-title change offered at rename is an ordinary undoable edit; importers use the edit layer's transaction | `[confirm]` |
| SPEC-001 (model, under review) | save stamps (R-23); new UUID on copies (R-24); IDs verbatim; full style written (allowed by SPEC-001-R-143); opaque records of unknown objects live in extension stores (R-33) and reserve their IDs | `[confirm]` |
| SPEC-095 (library UI) | consumes §5.9–§5.13 | — |
| SPEC-012 / SPEC-013 | use §5.16 | — |

---

## 11. Open questions

**For the owner `[owner]`:**
- **O-01** The **file extension** and the name of the main folder. Working placeholders: `.jubelle` and "Jubelle Projects". Both depend on the product name and a trademark search (LR-09; DN-16).
- **O-02** **Backups kept:** proposed: the last 10 saves plus one per day for 14 days, plus versions you mark "Keep". More? Fewer? (DN-16)
- **O-03** **Autosave:** proposed: Jubelle keeps your unsaved changes safe in a separate recovery record every second, but changes your actual score file only when you press Save. Would you also like an option (off by default) "Save my scores automatically every few minutes"?
- **O-04** **"Don't Save" on close:** should Jubelle still keep those discarded changes for a few days (so you can get them back from File › Recover › Unsaved work…), or throw them away at once? Proposed: keep for 7 days.
- **O-05** **Backups of scores outside Projects** (e.g. a file on a USB stick): proposed in Jubelle's own data folder, not beside your file. OK?
- **O-06** When you **import a MusicXML or MIDI file** into Projects, should a copy of the original file be kept in the project (e.g. in Other Exports or a "Source files" folder)? Proposed: no; the original stays where it was.
- **O-07** Should Jubelle offer "**Save in an older Jubelle format**" for sharing with someone on an older version? Proposed: no (MusicXML is the route); simpler and safer.
- **O-08** **Duplicate names:** when "Song Name" exists, the new project's folder and score file become "Song Name (2)", while the composition name stays "Song Name". OK? And may the same composition name exist in two different categories without a number? (Proposed: yes.)
- **O-09** **First categories** created: Big Band - Jazz Band, Concert Band, Orchestra, Small Ensembles, Other (your example). Use exactly these?
- **O-10** If the interface is ever translated, should the folder names (Backups, PDF Exports…) stay English? Proposed: yes, existing folders never renamed.
- **O-11** When you **rename** a composition, should existing exported files (PDFs etc.) be renamed too? Proposed: no; they are records of what you exported.
- **O-12** Card pictures from **iPhone photos (HEIC)** and WebP: support them where the computer can read them? Proposed: yes.
- **O-13** When an export file of the same name exists: proposed default "Replace" for the same kind of export (you usually want the latest PDF), with "Keep both" available. Or ask every time?
- **O-14** Undo history after reopening (NOT-057, DN-18 Q-01): if you want it, it would be kept with the recovery data in Jubelle's data folder, **not** in the score file (keeps files small and private). Confirm that placement if the answer is yes.

**To confirm `[confirm]`:**
- **C-01** The M03 benchmark gate for JSON vs binary encoding (R-16) and the file-size targets (P-11).
- **C-02** The media type string and its registration (R-05).
- **C-03** The ZIP limits of R-07 against RD-3.
- **C-04** Windows `ReplaceFileW`/`MoveFileExW` failure-code mapping (R-37); the list of volumes treated as non-atomic (R-45).
- **C-05** The hidden `.jubelle/` folder per project (refines ARCH §11.4's visible `project.json`); the hidden temp-file naming and whether sync clients ignore it.
- **C-06** The interfaces of §10 with SPEC-020, SPEC-021 and the SPEC-001 review.
- **C-07** Name length limit 100 (R-97) and the 240-character path warning (R-99).
- **C-08** SVG and PDF images in scores; asset limits (R-93).
- **C-09** Conflict-copy handling for cloud-synced folders (R-46).
- **C-10** Damaged flow parts in D2 (R-50): exactly what can be rebuilt.
- **C-11** The Pictures folder created on demand vs with every project (R-92).
- **C-12** Export default folder for scores outside the library (R-95).
- **C-13** Numbering: ROADMAP still lists SPEC-011 (project folders and library), SPEC-022 (autosave, journal, recovery), SPEC-012/013; per the coordinator's note this spec covers SPEC-011 and SPEC-020 covers SPEC-022. ROADMAP and ARCH §5.4 should be updated by the coordinator.
- **C-14** SQLite for the library index is not yet in `DEPENDENCIES.md` (ARCH §12.8 notes it as "new, add to the register").

---

## 12. Change log

| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 1 Dec 2026 | Session A (SPEC-010), ENV-A | First draft. |
