# Composition, layout, production (professional judgment)

## Alignment

- **Definition:** Edges and centres share a small number of axes.
- **Design category:** Layout
- **Good implementation:** Related elements share an edge or baseline.
- **Common violations:** Near-miss offsets of a few pixels.
- **How to detect:** Trace vertical and horizontal lines through element edges.
- **Why it matters:** Near misses read as mistakes.
- **Recommended fix:** Snap to a shared margin or column grid.
- **Relevant source:** Professional judgment (no verified source; never cite as a standard)
- **Source URL:** none

## Margins and safe area

- **Definition:** Clear space between content and the frame.
- **Design category:** Layout
- **Good implementation:** Consistent margins; key content away from trim and platform overlays.
- **Common violations:** Text touching edges or cut off.
- **How to detect:** Look for clipped or near-edge content; platform overlay rules need the target platform.
- **Why it matters:** Content can be lost in trim, crop or UI overlays.
- **Recommended fix:** Set a margin and move content inside it.
- **Relevant source:** Professional judgment (no verified source; never cite as a standard)
- **Source URL:** none

## Image resolution

- **Definition:** Enough pixels for the output size.
- **Design category:** Production
- **Good implementation:** Sharp edges at final size.
- **Common violations:** Visible blocks, blur, ringing.
- **How to detect:** Check pixel dimensions; blur alone may be an artistic choice.
- **Why it matters:** Looks careless and can make text unreadable.
- **Recommended fix:** Replace with the source file; do not upscale a small one and call it fixed.
- **Relevant source:** Professional judgment (no verified source; never cite as a standard)
- **Source URL:** none

## Bleed and colour mode

- **Definition:** Print files need bleed and a print colour workflow agreed with the printer.
- **Design category:** Production
- **Good implementation:** Printer specification followed.
- **Common violations:** No bleed on edge to edge artwork.
- **How to detect:** Cannot be seen in a flat screenshot. Ask for the source file and printer spec.
- **Why it matters:** Trim errors and colour shifts.
- **Recommended fix:** Export to the printer's specification.
- **Relevant source:** Professional judgment (no verified source; never cite as a standard)
- **Source URL:** none
