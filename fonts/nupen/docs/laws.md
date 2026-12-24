# The laws

They say how the pieces may meet, how heavy they are and what they need around them. A new letter answers to them first and to the eye last.

Sizes are for Bold, in units of 1/72 of the x-height. The stem is 18.6, in capitals 19.7. A number may differ in another weight, the reason stays.

## Character

**Warm and reliable, always both.** Warm comes from the big bend. Reliable comes from what stands still: straight stems, flat feet, one firm side. If a letter gets softer everywhere, it loses the second half.

## Form

1. **One curve.** Every bend is a quarter of |x|³ + |y|³ = 1, stretched if needed. Why: one curve makes one family
2. **One bend, used again.** The lower left of a is the lower left of u and d. Turned, it is the shoulder of n, h and m; mirrored, the bowl of p and b. It takes 62% of the width and half the height. Letters that cannot take it whole stay wide, then turn. Why: one form, composed into everything, is what this face is about

   ![the same bend in ten letters](bend.svg)
3. **Full shoulders.** A bend starts late. Why: if it starts early, the shoulder slopes and the letter looks pointed, even with a rounder curve
4. **A bend stands against a firm side.** One wide bend on one side, a straight stem with small corners on the other. Why: this tension is the voice of the face
5. **Firm, not sharp.** Inside corners are about a quarter of the stem (4.8). In the narrow corners between slants they may be smaller, a raw point is never left. Why: softer corners weaken the reliable side
6. **Flat ends, softened corners.** Strokes end flat, with corners of a little under half a stem (8.6). Never a full round end. Why: a flat end stands, a round one rolls
7. **Turned forms.** u is n turned; b, d, p and q share one bowl; 9 is 6 turned. Afterwards the eye corrects: in s and 8 the lower half is a little larger, or the top seems to fly. Why: one form used again keeps the family close
8. **Slants are straight.** They get the ends and corners of stems. Where they meet, the white goes deep into the corner. Why: the bend is the voice, a second kind of curve would talk over it

## Weight

9. **Even colour.** No spot is much thicker than the stem. The aim is up to 1.25 times where curves meet stems and 1.35 where slants meet. The font stays close to it. A few approved forms lie a little over it, the darkest are m with 1.31 and w with 1.38; `uv run python tests/measure.py` prints them for all letters. Why: a fat spot is what the eye calls wrong
10. **Level strokes are thinner:** 87% of a stem, and 81% where three of them share one height, as in e and s. The bar inside e is the thinnest, 71%. Why: equal ones look heavier
11. **Strokes thin into a joint, down to about 80%.** Along the rest they keep their weight. Why: without it ink piles up, with too much of it the letter starves
12. **Slants agree.** k v w x z are about 16 to 18 thick, a little lighter than a stem. Why: in one word they stand next to each other

### In the other weights

Bold is held to these numbers. Lighter and heavier, the reasons stay and the shares move:

| | stem | level stroke | bar in e, of a stem | fattest spot | thinnest joint |
|---|---|---|---|---|---|
| Regular | 12.6 | 11.4, or 90% | 76% | 1.43, w | 75%, M |
| Medium | 14.6 | 13, or 89% | 74% | 1.40, w | 75%, M |
| SemiBold | 16.6 | 14.6, or 88% | 72% | 1.39, w | 77%, M |
| Bold | 18.6 | 16.2, or 87% | 71% | 1.38, w | 79%, A 8 M |
| Black | 24.6 | 20, or 81% | 60% | 1.32, K | 61%, A |

- **Light:** the same joint weighs more against a thin stem. In units it is smaller than in Bold
- **Black:** level strokes grow less than stems. Why: the x-height stays, and with three full strokes in it the white of e, a, s, B and 8 would close

`tests/test_outlines.py` holds each weight to limits near these numbers.

## Proportion

13. **Open mouths.** c, e and s stay clearly open. Why: that keeps them readable when small
14. **Rounds go over the line** by 1.1, above and below. Why: otherwise they look small
15. **Widths follow n and o.** n is 64.5 wide, o is 70. The other small letters are a share of them. Why: a word needs one step, not twenty-six

## Rhythm

16. **Space is drawn too.** Equal white, not equal distance. The rules and numbers are in [spacing.md](spacing.md). Why: we read the white as much as the black

## Clear reading

17. **No twins.** l, I and 1, or O and 0, are never confused. l has a foot, I is bare, 1 has a flag; 0 is narrow with straight sides, O is wide and round. Why: names, ids and versions stand next to our headlines

## After the laws

**The eye has the last word.** A letter starts as an exact construction. Then it is corrected until it looks right. That is why numbers found by eye stand in the code, and why no formula replaces them.
