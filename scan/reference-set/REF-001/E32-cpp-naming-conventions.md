# REF-001 / E32: C++ naming conventions (C++ Core Guidelines and the standard library)

## Summary
The C++ Core Guidelines ask for a consistent naming style, reserve ALL_CAPS for macros, prefer underscore_style names (as the standard library uses), and discourage encoding types in names. Many projects instead use CamelCase for types and camelCase for functions, prefixes such as `k` for constants or `m_` for members. These are **styles**, not names.

## What this entry excludes (X3) — narrowly
- **E32-C1** A **style** shared by both sides (for example both use snake_case, or both use a `k` prefix for constants) is not by itself counted as a shared choice, because the Guidelines and common practice establish such styles as conventions (NL.8, NL.9, NL.10). This item excludes only the shared style, never any shared name.
- **E32-C2** Standard-library spellings required by a facility are X1 under E29-C2, not here.

## Optional choices (always counted)
- **E32-O1** **Every identifier itself.** Two sides choosing the same function, type, member, enumerator or constant name are counted (CT-3 (b)), whatever the style, even when the name is ordinary English for the concept (SPEC-906 X1: a term of art explains the term, not the name chosen for it).
- **E32-O2** Abbreviations and their spellings (`idx`, `cnt`, `num`, `pos`), prefixes and suffixes applied to particular names, plural versus singular.
- **E32-O3** Namespace names, file names, macro names, include-guard spellings beyond the R-76 (c) boilerplate list.
- **E32-O4** Mixing of styles, or a style that departs from both the Guidelines and the surrounding code.

## Citations
- B. Stroustrup, H. Sutter (eds.), *C++ Core Guidelines*, section NL (naming and layout): NL.5 "Avoid encoding type information in names", NL.8 "Use a consistent naming style", NL.9 "Use ALL_CAPS for macro names only", NL.10 "Prefer underscore_style names". https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#S-naming [verify citation]
- ISO/IEC 14882:2020, [library] (naming of standard library entities, lower-case with underscores). https://eel.is/c++draft/library [verify citation]
