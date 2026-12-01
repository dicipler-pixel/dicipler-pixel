# The grammar read off Jeromie's reference visual (hydrogen_1s2p_beat_loop.mp4)

Reference: 1080×1350 portrait, 30 fps, 16 s, 480 frames, h264. Two frames staged here.

## What the reference actually does (each item is a transferable rule)

1. **Black ground, luminous data.** The field is the subject; it glows against black. No white
   page, no card, no border.
2. **TWO ORTHOGONAL CHANNELS ENCODE TWO DIFFERENT QUANTITIES.**
   - Brightness = probability density (log scale).
   - Hue = the phase (a circle; a colour wheel legend is shown).
   This is the single most important rule: never encode two quantities on one channel, and never
   let a channel carry decoration.
3. **A labelled colourbar with units and a log tick ladder** (au⁻¹, 10⁻¹ … 10⁻⁵). The scale is a
   legend AND a truth statement.
4. **One huge number in the corner = the instantaneous state**, with its unit and a secondary
   integer ("time 1.081 fs", "2 = 667 T"). The eye lands there first.
5. **A small exact-law curve in a warm complementary hue** (orange), with a marker (a dot) at the
   CURRENT instant. The curve is the law; the dot is where we are. Reading the dot against the law
   is the whole act.
6. **A fixed parameter block** in small type: period, ΔE, play speed, camera. It never changes;
   only the clock does.
7. **Multiple coordinated panels on one plate**: the field, a static mixture, the exact curve, the
   colour wheel, a scale bar ("5 au = 0.265 nm"). Same object, different eyes.
8. **An honesty line at the bottom, in the artwork**: "Nonrelativistic Coulomb hydrogen · reduced
   mass µ · no spin, fine structure or radiation". The scope IS part of the picture.
9. **An attribution line**: name · handle · links.
10. **Titles state the fact**: "One electron. Two energy levels. One coherent state."

## The transfer to this project (do not copy the physics; copy the grammar)

| Reference element | Our equivalent |
|---|---|
| brightness = density | brightness = survivor count / distance multiplicity / crowding count |
| hue = phase | hue = WHICH pair-test deleted the candidate, or WHICH label channel (G/L) it carries |
| log colourbar with units | log colourbar in candidates or in multiplicity, tick ladder labelled |
| huge number + unit | survivors at this stage, with "pair 7 of 14" or "6 pairs" beside it |
| exact law curve + dot | the survivor decay law (from the stage data) + a dot at the CURRENT stage |
| parameter block | k, D, candidates, pairs applied, scans, engine hash |
| honesty line | "exact integer closure · nine declared fibers · no bound claimed" |
| attribution | Jeromie Beasley credit line as filed |
| multiple panels | the same fiber seen as: collapse curve, mark line with arcs, distance lattice |
| animation | the closure running: pair applied, arcs light, survivors fall, the number counting down |

## Hard rules that survive the restyle
- Every plotted number still comes from a named file whose path and SHA are printed.
- Exact values, no smoothing that changes them; if smoothed for display, plot the raw points too.
- Errata and post-hoc numbers are labelled ON the figure.
- A caption states scope and grade, and the honesty line appears in the image itself.
