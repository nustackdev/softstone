# Type design in ten minutes

On the letters of softstone display, so you can judge a drawing and say what is off.

## Parts

| Word | What | Here |
|---|---|---|
| stem | an upright stroke | the left leg of n |
| arch | the curve that leaves a stem | the top of n, m, h |
| shoulder | the place where an arch turns down | the upper right of n |
| bowl | a round part on a stem | a, b, d, p, q |
| counter | the space inside a letter | the hole in a, the inside of n |
| aperture | the mouth of an open letter | c, e, s |
| terminal | how a stroke ends | flat, with soft corners |
| joint | where strokes meet | arch into stem, the middle of k |
| x-height | the height of small letters | 72 units |
| cap height | the height of capitals | 97 units |
| ascender, descender | parts above and below the small letters | h goes up to 104, p down to 28 below the line |
| side bearing | the white a letter carries on each side | 8.9 on a stem, 6.3 on a bend |
| kerning | a correction for one pair of letters | the e moves in under the arm of T |

One unit is 1/72 of the x-height. In the font files it is 7.2 units, 1000 to the em.

## What the eye does

- **Equal is not equal.** A level stroke as thick as an upright one looks thicker. A round letter as tall as a flat one looks smaller. So type designers cheat, a little and always the same way
- **Ink piles up at joints.** Two strokes of 18 that meet can make a spot of 30. The cure is to thin them on their way in
- **You read the white.** Letters are the space inside and between them as much as the black. Bad spacing makes good letters look bad
- **Few letters decide the rest.** n and o come first, then H and O. Widths, curves and spaces are taken from them

## Bézier points

A font stores a curve as a few points. They belong where the curve is at its highest, lowest, left and right. Too many points, or badly placed ones, make bumps.

## How to look at a drawing

1. Squint. Dark spots show at once
2. Turn it upside down. You see shapes instead of words
3. Read a word, not a letter: `softstone`, `hamburgevons`, `minimum`
4. Look small, then very large
5. Say what you feel first: "fat", "sharp", "falls over", "sleepy". Finding the cause comes after
