# Jubelle • Mixer feedback prevention
Owner request for the audio routing and mixer specifications. Proposed behavior for review, not implemented.

Before enabling a new send from A to B, check whether B already reaches A through any internal signal path. Reject A = B as well. Include pre/post sends, returns, direct outputs, buses, master routes and sidechain dependencies that can feed audio back. Count muted and zero-level routes because they can become audible. Include delayed routes. This proposal permits no explicit internal feedback mode.

Build the prospective routing graph off the audio thread. For a replacement, remove the replaced edge in the candidate first. For a batch, inspect the whole final graph for cycles, including disconnected channels. Keep predecessor links for a readable loop path. Check graph revision before applying, and retry validation if routing changed. Publish only validated changes together at an audio block boundary. Never audition an unvalidated route.

Show unavailable destinations with a reason. For a rejected change show the cycle, highlight the proposed connection separately and keep audio, routing and undo history unchanged. Offer a different destination or cancel. Apply the same rule to shortcuts, automation of routing, undo/redo, preset recall and project load. On invalid file load keep unsafe routing inactive, explain the problem and allow repair without discarding score data.

Acceptance cases
- Permit Trumpet 1 to Master plus a send to Brass Reverb returning to Master. Multiple inputs sharing a destination are legal.
- Reject direct self-send and Master to Brass Reverb when Brass Reverb feeds Master.
- Reject A to B to C to A even with B muted or the send at minus infinity.
- Reject two simultaneous edits that together close a loop. Accept a legal replacement that breaks the old path.
- Verify no transient audio or state change on rejection, including during playback and preset recall.

This detects known internal routing loops. Microphone/speaker feedback, external hardware routing and private plug-in internals require separate protections.
