# Jubelle Next: dependency and licence register

Maintained by the coordinator. **Nothing in this register is legal advice.** The licence facts come from each project's published licence (checked where noted) and must be re-verified against the exact version adopted, before adoption.

## Policy (adopted 1 Dec 2026, conservative)
1. **Allowed without owner approval:**
   - MIT, MIT-0, BSD-2-Clause, BSD-3-Clause, ISC, zlib, BSL-1.0, Apache-2.0, Unlicense or public domain, FreeType Licence (FTL), SIL OFL 1.1 (fonts);
   - in each case, only if the exact version's licence file is checked and recorded here, and attribution and notice duties are added to `THIRD_PARTY_NOTICES` in the implementation repository.
2. **Owner approval required:** LGPL (any version; dynamic linking only, with relinking and notice obligations), MPL-2.0, any commercial licence, and anything costing money.
3. **Not allowed:** GPL or AGPL (any version) in anything shipped; licences with field-of-use, patent-exclusion or "no commercial use" clauses (e.g. FDK AAC, CC-NC); unclear or missing licences; MuseScore-derived material of any kind.
4. **Build-time-only tools** (compilers, CMake, test frameworks) are recorded too, marked "not shipped".
5. **Pin every dependency** to an exact version or commit, fetched from its upstream source, never from the legacy repository.

## Status key
`Candidate` (identified, not yet adopted) · `Adopted` (in use; licence file verified for the pinned version) · `Needs owner` (decision recorded in `DECISIONS.md`) · `Rejected`.

## Register

| # | Component | Purpose | Licence (as published) | Linking | Status | Notes |
|---|---|---|---|---|---|---|
| D-01 | C++20 standard library (MSVC STL: Apache-2.0 with LLVM exception; libc++: Apache-2.0 with LLVM exception) | language runtime | permissive | dynamic/static | Candidate | MSVC redistributable under Microsoft's terms (VC++ redistributable licence) [confirm] |
| D-02 | CMake | build | BSD-3-Clause | not shipped | Candidate | |
| D-03 | GoogleTest **or** Catch2 | unit tests | BSD-3-Clause / BSL-1.0 | not shipped | Candidate | choose one at implementation start |
| D-04 | zlib | compression (project files) | zlib | static | Candidate | |
| D-05 | pugixml | XML (MusicXML, own formats) | MIT | static | Candidate | |
| D-06 | nlohmann/json | JSON | MIT | header-only | Candidate | |
| D-07 | FreeType | glyph outlines and metrics | FTL (or GPL-2; choose FTL) | static | Candidate | the FTL requires a credit in the documentation |
| D-08 | HarfBuzz | text shaping | "Old MIT" | static | Candidate | |
| D-09 | Music fonts: Bravura, Petaluma (Steinberg), Leland (MuseScore Ltd, published under OFL), others under OFL | notation fonts | SIL OFL 1.1 | data | Candidate | **[legal: LR-07]** Reserved Font Names; the fonts are bundled, never sold alone. Leland is published under the OFL by MuseScore Ltd: bundling an OFL font is not using MuseScore code, but it is recorded for review |
| D-10 | SMuFL metadata (glyphnames.json, classes.json, ranges.json) | glyph names and codes | W3C Community Final Specification Agreement (FSA) | data | Candidate | **[legal: LR-06]** the FSA is a patent and copyright commitment for implementing the specification; confirm that redistributing the JSON files is covered, or generate our own tables from the specification text |
| D-11 | MusicXML 4.0 schema and specification | interchange format | W3C FSA | reference / data | Candidate | implementing the format is the purpose of the FSA; see LR-06 |
| D-12 | VST3 SDK ≥ 3.8 | plug-in hosting | MIT (since 3.8.0, Oct 2025) | static | Candidate | VST trademark use is optional and governed separately (LR-09) |
| D-13 | ASIO SDK | low-latency audio on Windows | Steinberg proprietary agreement (free) **or** GPLv3 | static | **Needs owner** (DN-05) | the GPLv3 option is not usable; the proprietary agreement means signing Steinberg's terms |
| D-14 | miniaudio **or** RtAudio **or** PortAudio | audio device I/O | public domain / MIT-0; MIT-style; MIT-style | static | Candidate | choose at the S6 specification |
| D-15 | libremidi | MIDI device I/O and files | BSD-2-Clause (some files carry RtMidi's MIT-style licence) | static | Candidate | verify every bundled licence file |
| D-16 | libFLAC, libogg, libvorbis, libopus, libopusenc | audio export | BSD-3-Clause | static | Candidate | |
| D-17 | MP3 and AAC encoding | audio export | platform encoders (Windows Media Foundation, Apple AudioToolbox) via OS APIs | OS | Candidate | avoids LAME (LGPL) and FDK. **[legal: LR-10]** codec patents |
| D-18 | FluidSynth | SoundFont playback | LGPL-2.1+ | dynamic only | **Needs owner** (DN-06) | alternatives: TinySoundFont (MIT), sfizz (BSD-2-Clause, SFZ), or our own sampler |
| D-19 | sfizz | SFZ sample playback | BSD-2-Clause | static | Candidate | |
| D-20 | FFmpeg (LGPL build: `--disable-gpl --disable-nonfree`) | video export | LGPL-2.1+ | dynamic only | **Needs owner** (DN-06) | alternative: platform video encoders (Media Foundation, AVFoundation) |
| D-21 | Application UI framework | windows, widgets, canvas | see DN-01 | — | **Needs owner** (DN-01) | Qt 6 (LGPL-3 dynamic, or commercial at a cost), wxWidgets (wxWindows Library Licence), Slint (licence terms to be checked), platform-native UIs. **JUCE (AGPL or commercial) and GPL toolkits are not allowed** |
| D-22 | 2D rendering and PDF | screen, PDF, SVG, PNG | Skia (BSD-3-Clause) **or** own PDF writer plus platform 2D | static | Candidate | chosen at the S8 specification |
| D-23 | Licensing and activation | subscription and lifetime keys | own implementation; Ed25519 via libsodium (ISC) **or** Monocypher (BSD-2 / CC0) | static | Candidate | payment and storefront provider: **Needs owner** (DN-08) |
| D-24 | Installers | Windows MSI, macOS DMG/pkg | WiX Toolset (MS-RL, build-time only) **or** Inno Setup (own permissive licence); macOS `hdiutil`/`pkgbuild` (OS) | not shipped | **Needs owner** (DN-21; review R2b) | MS-RL applies to modified WiX sources only. Check whether the WiX runtime bits in the MSI create a notice duty [confirm] |
| D-25 | Code signing | Windows Authenticode, Apple Developer ID and notarisation | paid certificates and membership | — | **Needs owner** (DN-09) | costs money; the owner must approve |
| D-26 | SQLite | project library index (a rebuildable cache, never the source of truth) | public domain | static | Candidate | proposed by A2 (§12.8). Source: sqlite.org/about.html |
| D-27 | Crashpad | crash capture (out-of-process minidumps, stored locally) | Apache-2.0 | static | Candidate | proposed by A2. Apache-2.0 has NOTICE-file duties; check the bundled `third_party` licences [confirm] |
| D-28 | Sparkle 2 | macOS updater with EdDSA (Ed25519) signatures | MIT | dynamic (framework) | Candidate | proposed by A2; the Windows updater is our own client |
| D-29 | QuickJS or quickjs-ng | plug-in scripting | MIT | static | Candidate | proposed by A2; check the fork's licence [confirm]; sandboxing to be specified |
| D-30 | CLAP SDK | plug-in hosting, after VST3 | MIT | static | Candidate | proposed by A2 |
| D-31 | Skia | 2D rendering, PDF | BSD-3-Clause | static | Candidate | narrows D-22 (A2's recommendation) |
| R-07 | "MS Basic" SoundFont as shipped with the legacy product | — | its own licence file in the legacy installer | — | **Rejected** | it was supplied with the MuseScore-based product, so its provenance in the legacy package is tied to MuseScore. A General MIDI bank must be sourced independently, with a clear licence (to be specified in the playback spec) |
| R-01 | FDK AAC | — | FDK licence | — | **Rejected** | patent-exclusion clause; GPL-incompatible |
| R-02 | Any MuseScore code, data tables, fonts' metadata extracted from MuseScore, `share/` resources, icon font | — | GPL-3.0 | — | **Rejected** | clean-room rule |
| R-03 | KDDockWidgets | docking | GPL-2/3 or KDAB commercial | — | **Rejected** (open-source option) | the commercial option is possible only with the owner's approval |
| R-04 | JUCE | audio and UI framework | AGPLv3 or commercial | — | **Rejected** (AGPL) | the commercial option is possible only with the owner's approval |
| R-05 | LAME | MP3 | LGPL-2.0 | — | **Rejected for now** | prefer platform encoders (D-17) |
| R-06 | BeatRoot, liblouis, rtf2html, libmei | — | GPL / LGPL / unclear | — | **Rejected** | no equivalent need yet |

## Notes from specification reviews (9 Dec 2026; not yet register rows)
To be turned into register rows, with the licence file checked for the pinned version, when an implementation task first needs them. None needs the owner unless marked.
- **HarfBuzz** (SPEC-031): licence is the "Old MIT" text; treat as MIT-family (permissive) [review R15].
- **Python** (SPEC-906 tooling, build-time only): PSF-2.0, a permissive licence the policy doesn't name yet; classify as permissive, build-time [review R11].
- **libremidi** (D-15): for MIDI device input and output only; SPEC-013 reads and writes MIDI files with our own code [review R13].
- **Blend2D** (zlib) and **ThorVG** (MIT), candidate 2D renderers (SPEC-050): permissive, so they need registering, not owner approval [review R14 m19]. The choice of renderer goes with DN-01.
- **Skia text modules** can bring in ICU: never used or linked without the owner's decision under DN-24 (SPEC-031-R-128) [review R15].
- **Unicode Character Database** data for bidi and line breaking (SPEC-031): Unicode License v3 (permissive); the choice of bidi and line-breaking libraries is SPEC-031 Q-031-13 `[owner]`.
- **A Unicode normalisation service** for MusicXML import (SPEC-012 R12 M1): if it needs a new library, that is an owner question.
- **Test-only tools** to register before use: RapidCheck, minizip, simdjson (review R2b); the property-testing, hashing and ZIP tools named in SPEC-901 and SPEC-906.

## Sources (checked 1 Dec 2026)
- VST3 3.8 MIT: Steinberg VST 3 Developer Portal, "VST 3 License".
- ASIO dual licence: Steinberg press release, 15 Oct 2025.
- SMuFL and MusicXML under the W3C FSA: w3.org SMuFL 1.4 licence page; MusicXML 4.0 final report.
- libremidi BSD-2-Clause: FreshPorts listing of libremidi 5.4.3.
- Qt NetworkAuth is GPL-or-commercial only: doc.qt.io (relevant only if Qt is chosen).
