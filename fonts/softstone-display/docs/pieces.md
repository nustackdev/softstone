# The pieces

A calligrapher learns strokes before letters. This typeface has six pieces, made from one curve and one straight line. Every letter is composed from them.

![the alphabet with its pieces in colour](pieces.svg)

Blue is stem, violet bend, pink tail and dot, blue violet slant. Bars and joints are white.

All sizes are for Bold, in units of 1/72 of the x-height.

| Piece | What it is | Size | Letters |
|---|---|---|---|
| **Stem** | stands straight on a flat foot | 18.6 wide, 19.7 in capitals | n h m u y a b d p q g i j l r t f k |
| **Bend** | a quarter of one curve | 62% of the width, half the height | a b d p q g n h m u y; in their own size o c e s |
| **Tail** | leaves its stem and ends flat | runs 20.2 past the stem | r t f j; l 3.2 shorter; g y long |
| **Slant** | a straight leaning stroke | 16 to 18 thick | k v w x z |
| **Dot** | four bends and nothing else | 19.7 wide; 20.2 in . : ! ? | i j |
| **Small corner** | rounds every end and inside angle | 8.6 at an end, 4.8 inside | every letter |

The other weights use the same six. The strokes change, and with them the widths, a little:

| | stem | level stroke | corner at an end | corner inside | n wide | o wide |
|---|---|---|---|---|---|---|
| Regular | 12.6 | 11.4 | 5.8 | 4.4 | 60.3 | 66 |
| Medium | 14.6 | 13 | 6.7 | 4.5 | 61.7 | 67.3 |
| SemiBold | 16.6 | 14.6 | 7.6 | 4.7 | 63.1 | 68.7 |
| Bold | 18.6 | 16.2 | 8.6 | 4.8 | 64.5 | 70 |
| Black | 24.6 | 20 | 11.3 | 5.7 | 70.5 | 76.5 |

## The bend

The curve is |x|³ + |y|³ = 1, stretched to fit. It stays straight longer than a circle does, then turns. This makes the full shoulder.

![the same bend in ten letters](bend.svg)

The lower left of a is the lower left of u, y, d and q. Turned upside down, it is the shoulder of n, h and m. Mirrored, it is the bowl of p and b. It is the same piece outside and inside. The bowl of g is a little shorter than that of a: its foot is lifted to make room for the tail.

Letters that are too narrow to take it whole borrow its manner: they stay wide, then turn. These are r, t, f, j and l.

In the code: `bend` and `shared_bend` in [pieces.py](../sources/softstone_display/pieces.py).

## How letters grow from each other

| From | Do this | Get |
|---|---|---|
| n | turn it upside down | u |
| n | make the stem taller | h |
| n | add a leg | m, a little narrower and lighter than two n |
| a | make the stem taller, or longer | d, q |
| d, q | mirror | b, p |
| u | add the long tail | y |
| a | add the same tail | g |
| i | hang a tail on it | j |
| l | cut it shorter, add a bar | t |
| t | turn it upside down, make it taller | f |
| o | open it on the right | c |
| o | add a bar, open it under the bar | e |

s is one half used twice, with a slightly larger lower half.

## The capitals

They use the same pieces with strokes 6% heavier. A larger letter with the same strokes would look too light.

Seven pairs share one drawing in two sizes: c C, o O, s S, v V, w W, x X, z Z. U takes the full bend of u. D, P, R and B close the bend against a stem, C and G open it.

## The signs

They take their parts from the letters:

- Comma and curly quotes grow out of the dot
- ? starts with the arm of s
- @ holds an a, © a C, ® an R
- ₿ is B, $ is S
- ✕ is ×, larger and heavier. All arrows are one arrow, turned
