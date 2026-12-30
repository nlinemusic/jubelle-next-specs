# Screening: Astra feedback-guard proposal (OD-935), 30 Dec 2026

**Source:** branch `proposal/astra-feedback-guard`, commit d90c2a6 (one commit on top of main 2fbccb8; adds only `proposals/astra/feedback-guard/Jubelle-Feedback-Guard.md` and `.jpg`). Author: Astra (owner's GPT agent), committed under the owner's account. Copied unchanged to `inputs/astra/feedback-guard/`.

**Result: admitted as an owner-approved input (ENV-O).**
- **Text:** a plain behaviour description (cycle check before enabling a send, off the audio thread, atomic publish at a block boundary, loop path shown, same rule for undo/redo, presets and project load, acceptance cases). Generic graph-cycle prevention; no code, no text from another product, no product-specific terms.
- **Mockup:** an original mixer routing view in the owner's palette (charcoal, magenta, purple, plus teal and red accents), synthetic values. No icons, screens or artwork from another program. Fonts named in the commit (Inter, DejaVu Sans, Liberation Serif, Noto Music) are freely licensed; the product's font choice is decided later and separately.
- **Note for the licensing review (`[owner]`):** the mockup labels channels "Kontakt 8", a third-party product name used descriptively; fine in an internal mockup, to be checked before any shipped screen or marketing material uses vendor names (with SPEC-064 L-1/L-4). *Owner, 30 Dec 04:21 CT: "kontakt 8 was just used as an example," so it is illustrative only, not a design requirement.*
- **Scope gap vs the owner's message:** the owner adds group buses, sidechains and the red highlight explicitly (the proposal covers them in substance); the owner's list is authoritative.
