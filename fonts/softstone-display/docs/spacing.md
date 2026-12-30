# Spacing

We read the white as much as the black. The goal is not equal distance but equal white: every gap should look as if it held the same amount.

![softstone with the white between its letters in colour](white.svg)

Numbers are for Bold, in units of 1/72 of the x-height. They live in `SIDES` and `KERN`, in [spacing.py](../sources/softstone_display/spacing.py) for the letters and next to the drawings for figures and signs.

## 1. Two letters set the rhythm

First n, then o. nn is set until the gap stands like the inside of one n, a little closer. Then oo, until it looks the same as nn.

| Pair | Distance in the font |
|---|---|
| nn | 17.1 |
| no | 14.4 |
| oo | 12.6 |

The distances differ so that the white looks equal: an o rounds away at its corners and brings white of its own. This way of working is old. Walter Tracy describes it in *Letters of Credit*.

Capitals start the same way with H and O: HH is 19.6, HO 16.7, OO 14.

## 2. White belongs to a side, not to a letter

b has a stem on its left and a bend on its right. So it takes the left side of n and the right side of o. The more white a shape brings itself, the less it gets.

| Side | White | Where |
|---|---|---|
| stem | 8.9 | left of n h m b p i k l r, right of a d g i j q u y |
| shoulder | 8.1 | right of n h m, left of u y |
| bend | 6.3 | both sides of o, left of a c d e g q, right of b p |
| open side | 5 | right of e s |
| arm | 3 | right of r, left of t f |
| slant | 1.8 | both sides of v w x |

| Side of a capital | White | Where |
|---|---|---|
| stem | 9.8 | H I M N, left of B D E F K L P R, right of G J U |
| bend | 7 | O, left of C G Q, right of D |
| slant | 2 | A V W X Y |

Some sides have their own number because their shape stands alone: the mouth of c (4.4), the left of s (5.2), the foot of l (1.6), the leg of k (0.6), both sides of z (4.2). j has 14.5 on its left because its tail hangs there.

## 3. Kerning comes last

A side cannot know its neighbour. The leg of k makes a hole above it, and small letters fit under the arm of T. Such pairs get their own correction:

| Pair | Correction |
|---|---|
| ke | -4 |
| ra | -2 |
| To | -9.5 |
| AV | -9 |
| LT | -12 |
| gj | +6, so that two tails do not touch |

If many pairs of one letter need kerning, its sides are wrong. Fix those first.

## 4. Three sizes of white

| | |
|---|---|
| inside n | 27.3 |
| between two n | 17.1 |
| between two words | 48.6, of which the space character is 31.5 |

Letters hold together closer than words do. Otherwise a line falls apart.

## 5. Size changes it

Large, white looks wider: headlines and a logo may stand tighter, about -0.012 em. Small, letters need more air. softstone display is spaced for headlines. A cut for text would need its own spacing.

## 6. Weight changes it

A light letter holds more white inside, so it needs more outside. A black one holds less.

| | inside n | between two n | sides, against Bold |
|---|---|---|---|
| Regular | 35.1 | 20.7 | 122% |
| Bold | 27.3 | 17.1 | 100% |
| Black | 21.3 | 14.3 | 84% |

A share does not work everywhere. A slant has almost no white of its own, so a share of it changes nothing: v w x get 3.1 in Regular and .9 in Black. The arms of T and F are the other way round: they stay as far apart in Black as in Bold, or TT would become one bar. Medium and SemiBold lie between Regular and Bold here too.

## How to judge it

`uv run python proofs/render.py spacing` sets every letter among n and o, or H and O, then the pairs that lean on kerning. Look for the gap that opens or closes, not at the letters.
