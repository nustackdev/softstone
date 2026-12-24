# How to draw an icon

There are two sets, outlined and filled, but every icon is drawn once. You write its parts, and the tools make both states from them. Read [laws.md](laws.md) first: this page is how to follow it.

## Quick start

You need [uv](https://docs.astral.sh/uv/) and Google Chrome. Run the commands in the folder `nuglyph/`.

```sh
uv run python proofs/render.py show bell mail   # proofs/out/show.png: large, next to lucide. show-16.png: real pixels at 16
uv run python -m nuglyph.check bell mail        # must pass
uv run python -m nuglyph.build bell mail        # writes svg/outlined and svg/filled
```

One icon is one file, `sources/nuglyph/icons/<name>.py`, with the name lucide gives it. It holds the drawing and everything that is said about the icon. Touch only the files of your own icons and their svgs. `pen.py`, `icon.py` and `parts.py` change everybody's icons: ask before you change them.

```python
"""A page with two lines of text."""
from nuglyph.parts import *

LUCIDE = 'file-text'                       # the lucide icon it stands for
CATEGORY = 'files'                         # one of CATEGORIES in library.py, as in docs/list.md
TAGS = 'document, page, note, article'     # words people search with, without the name itself
STATUS = 'draft'                           # approved only at the end of the loop


def draw():
    return Icon(page(), line((7.4, 13.5), (16.6, 13.5)), line((7.4, 18), (12.6, 18)))
```

A point is `(x, y)` or `(x, y, bend)`. The box is 24 x 24, y runs down, bodies run clockwise. `bend` is how far before and after the corner the edge starts to turn. `(before, after)` stretches it.

| Part | Use | Outlined | Filled |
|---|---|---|---|
| `body(points)` | any closed form | line of 2 inside its edge | solid |
| `line(p, p, ...)` | a line, given by its middle | line | outside a body: line. Inside a body: white |
| `hole(points)` | a real hole in a body: hub, pin | ring | white, whole |
| `line(*points, closed=True)` | a ring that must stay a ring: iris | ring | white ring, dark middle |
| `dot(x, y)` | a dot | dot | dot, or white inside a body |
| `seam(p, p)` | second part of a plain solid | nothing | white line, 2 past its ends. `longer=0` keeps it where it is |
| `opening(points)` | a door or box that is open | cut away | nothing |
| `clear(points)` | make room | cut away | cut away |
| `over(part, ...)` | lies on top of what came before | keeps 1.6 away | keeps 1.6 away |

Order counts: `clear`, `over` and white lines act on what comes before them. `line(..., ink=True)` forces ink where the tool would guess white. `Icon(..., sign=True)`: see below. A line that joins another line or a body ends **in the middle of it**: 1 inside the edge of a body. On the edge works too where it meets a long straight side (`calendar` does it), at a slant or near a bend it does not. The tools round every raw joint. If the check finds a raw corner or a thin gap at a joint, the end is on the edge: push it 1 further.

## Box and keylines

![the five keylines](guide/keylines.png)

Everything stays inside 1 to 23. Fill the keyline: too small is the most common mistake.

- round 21 x 21, square 21 x 21, wide 21 x 18, tall 15 to 18 x 21.4, diagonal from corner to corner
- signs alone (plus, x, chevron) are smaller, 14 to 18
- put long straight edges on multiples of 1.5 where the form allows it (1.5, 3, 4.5, 21, 22.5). They are whole pixels at 16. `square()` and every square frame stand there too, 1.5 to 22.5: at 2 to 22 each side falls between two pixels and turns into two grey rows. Inner lines divide the form evenly, and even parts come before whole pixels

**Grids and tables.** Inner lines divide the form evenly. If a line would meet the edge inside the big bend, make the bend smaller until the line stands free: 6 instead of 7 for three rows. If it would need less than 5, take a row away.

## Numbers

![one icon with all its numbers](guide/numbers.png)

| | |
|---|---|
| line | 2, always |
| gap between two parts that stand apart | 2 |
| white around a part that lies on top | 1.6 |
| least white anywhere | 1.5, one pixel at 16 |
| firm corner of a body | `FIRM` 2.7. Small bodies 1.2 to 2 |
| big bend | `BIG` 7. Smaller bodies: about a third of the short side |
| inside corners, ends, joints | done by the tools |
| dot | 2.7 wide, 3.4 when it stands alone |

## One curve

Every bend is |x|^3 + |y|^3 = r^3, large or small, stretched or laid into a slant. No circles, no second curve, no handles of your own. The pen knows nothing else and the check looks at every bend.

**The exception: an icon that is nothing but a shape** and is named after it shows that shape: `circle` and `circle-dashed` are true circles, `square` and `square-dashed` have four equal firm corners, `triangle`, `diamond` and `hexagon` have all corners alike. `squircle` and `squircle-dashed` are our own round form: the plainest thing our curve can draw. As soon as something stands in a shape or breaks it (`circle-check`, `info`, `square-pen`), it is one of ours again, with our curve and our bend.

**Round forms** are four bends with nothing between them: `round_form(x, y, h, v)`. In a thin line and with equal sides they soon read as a tile, so give them what nupen gives its o, 0 and a:

- **Sides.** What turns or looks (lens, iris, hub, clock) has equal sides. What stands (head, bow) is a little taller than wide, about 1.1
- **Company.** Something leaves it, stands under it or stands in it: a long handle, shoulders, hands, a tail
- **A round inside.** Where the bends meet outside, they meet inside. The pen does it
- **Size.** A ring inside a body is at least 7.2 wide outside. Smaller than that: a `dot`, or nothing

**Forms without straight sides** (heart, cloud, eye, leaf, flame): start from the known silhouette and look at the filled one at 16 px first.

- A shoulder (heart, bell, lid) is **one** bend on a leaning edge, a corner of 100 to 125 degrees. Three short ones look like facets
- A full lobe is the hard one, and `cloud` is the only one so far: an eight sided frame, every bend takes half of each edge beside it. It reads as a cloud at 16 px and shows its sides a little when large. One long bend for each quarter was smoother and made a boot. Ask before you draw another lobed form from it
- Where two lobes meet, the first one turns down before the step, about 2.5 deep, so the step is seen in the black shape. Lobes are unequal, equal ones are a hat
- It must be named from the filled silhouette alone

**Pointed forms.**

- Triangle that stands (warning): cut its three points flat with `blunt` and give the cut soft bends, as in `triangle-alert`. One single bend in a point of 60 degrees droops. Feet and top look alike
- Triangle that lies (play): one bend of 3.4 in each corner is enough, it is small and turned
- Shield: firm corners above, one long bend on each side into a soft point, as in `shield`. Take that drawing as the base for every shield
- Sheet seen from above (layers, box): a flat diamond with softer bends above and below than at the sides, as in `layers`

## Where the big bend goes

![where the big bend goes](guide/bends.png)

1. A sheet or a plain container: lower right, the other three corners firm
2. A thing that holds something: both lower corners
3. A thing that stands or hangs: both upper corners, flat feet
4. Symmetrical things stay symmetrical, their bends come in pairs. Only a sheet or a plain container (folder, file-text, calendar, image) has its one bend
5. A bend needs a free stretch: no line, cut or second bend starts inside it. That is where lips, claws and wedges come from
6. A sign: its elbow, 2.4 to 3.2. Two lines that simply cross have no bend
7. Round things and pointed things: none, but points are flat (`blunt`) or softly bent
8. Never on all four corners of a box. Only a can or a pill, round by nature, may do it. Between two opposite bends there is always a straight piece

## From outlined to filled

![eight icons, outlined and filled](guide/filling.png)

Same silhouette, same size, same place. Switching must look like the icon fills in.

1. Every body fills, small ones too
2. Lines inside a body turn white at the same place and the same 2. If they reach the edge, they run out through it and part the body
3. A real hole (hub, pin) becomes a white disc. A ring with a middle that matters (iris) stays a ring, in white
4. Lines outside a body stay lines of 2
5. A cut follows a line that outlined has. The folder is the one exception, with its `seam`
6. **What names the icon must survive filling.** The pupil of an eye, the rings of a calendar, the clapper of a bell. Ask what a stranger needs to name it, then look for it in the solid: a ring drawn as a closed `line` keeps its dark middle, a stub outside goes on as a white slot inside (`seam(..., longer=0)`), a small part under the body is a body and fills too
7. No piece floats loose and no cut breaks a corner of the outer shape. Let the white stop short: `line(..., hinge=(0, 2.4))` ends it before the edge, so the ear of a page stays on the page. If a cut parts a body in two large pieces, both its ends run out, and both on a straight stretch of the edge
8. Similar darkness across a family. `uv run python -m nuglyph.check --report` shows the ink against the category. A solid far above it wants a white part it already has in outlined, a sign far below it is normal
9. **Signs, the exception to "same shape".** If nothing can fill (plus, x, check, arrows, chevrons, lists, charts) or you look through it (search, the bow of a key), set `sign=True`: same drawing, line 2.8 instead of 2. Open lines grow to both sides by .4, closed rings only to the inside. This is on purpose: a thin sign gets lost between solids. Only the thickness grows, not the length. A mark in a lens (zoom) has a radius of 3.5, so the white around it stays above 2 when filled. One body in the icon that fills: not a sign

**Look at filled as an icon of its own.** Most faults of the first batch were here, while outlined was fine:

- **Equal parts are equal in both states.** Three columns that are even as white come out as 6, 4, 6 when solid. The cuts of the filled state may move up to .7 to make the parts even. Nobody sees this when the icon switches
- **A foot to stand on.** Between a cut and the big bend at least 1.5 of straight edge stays. In a narrow strip (the right panel, the last column) the bend gets smaller until it does
- **On must look on.** If filled is only a slightly thicker outline, the icon has no second state. Look for a part that can fill
- **An open frame fills** when a sign breaks it, as in `square-pen`: the frame is a body, the sign has white around it
- **A sign in a ring or lens** stays 2 thick when its arms are shorter than 3.5. A thicker one is a clot
- **A line beside large solids** (the chevron of `between-...`) is 2.8 when filled. A thin one is lost, and it is the part that says what the icon does

## Ends, joints, diagonals, inner detail

- Ends are flat, never round
- Diagonals are 45 degrees if nothing speaks against it. Other angles are fine when the thing has them (roof, flap, check)
- Text lines: 2 thick, first long, last short, 4.5 apart. Two lines, not three
- Inside a body: one mark or two or three short lines. If the white between them falls under 1.5, take one away
- Think in pixels: 1.5 units are one pixel at 16. What is under one pixel will be gone
- An inner line meets the outline on a straight piece, never on the big bend, and not within 3 of a corner
- Dashes of a ring: cut square to the ring, all equally heavy, no pinched inside. The frame is drawn whole, then cut
- Rays, ticks and other short bits: 2 thick, at least 2.6 long, 2 away from the body
- Do not run two lines side by side nearly parallel, or at an angle under 30 degrees

## Modifiers

![badges, marks and off](guide/modifiers.png)

- **Mark in the middle** when the body has room of 8 x 8: square, circle, page, folder, message, shield. `plus_mark minus_mark x_mark check_mark` with `(x, y, r)`: r 4.6 in square and circle, 3.6 in page and folder. Leave out text lines and seam
- **Badge** otherwise: `badge('plus')` last in the list. It clears the lower right corner and sets the mark there. Always that corner, also where lucide uses another. If its edge runs along a line, move `left` or `top` until it cuts lines about square
- **Off**: `slash()` last. Always upper left to lower right. First leave out small inner parts and `clear` lines that would run along it
- Other badges (search, clock, heart, pencil) follow the badge rule: the same clear corner, a small simple version of the sign, about 9 wide

## Families

![icons in families](guide/families.png)

- **Arrows**: `arrow(turned)`, 0 right, 90 down, 180 left, 270 up, -45 upper right. The bend is at the tip. Never redraw one direction. An arrow that enters or leaves a thing clears its way
- **Chevrons**: `chevron(turned)`. Doubles are two smaller ones: `w=5, h=11.4, bend=2.4`
- **Circle and square**: `circle()`, `square()` and a mark. A shield, a message or an octagon work the same way
- **Files, folders**: `page()`, `folder(seams=False)` and a mark at (12, 15.4) or (12, 13.6)
- **People**: `person()`, `head()`, `shoulders()`, `feet()`, `users()`. A bust open below, on two flat feet. The person behind is smaller and lies under the front one
- **Clouds, bubbles**: steps in an outline get a soft inside corner of 1.6 or more. A message bubble has a short tail, lower left. Without it nobody reads it
- **Waves, signals**: lines with one long bend, 2 apart or more, flat ends. **Nodes**: round bodies of half width 3.8, joined by lines
- **Media**: play is one body with bends 3.4. Bars are bodies 6.5 wide when alone, lines beside a triangle
- **Charts**: axes are one line with a bend in the corner, 4. Bars are lines. Three bars, no more. Signs
- **Devices**: a body, bends on both lower corners, 5. Foot and buttons are lines
- **Also ready**: `envelope() month() bell() eye() lens() corners()`. If three icons share a thing, say so: it becomes a function in `parts.py`

## Not so

![twelve mistakes and how it is right](guide/mistakes.png)

## From a lucide icon to ours

The lucide icons lie in `reference/lucide.json`, and every sheet shows them next to ours.

1. Put the lucide icon next to your drawing and leave it there to the end. It is the reference for what is shown, the layout and the proportions
2. Say the thing in one sentence with at most three parts. Drop the rest. Then redraw it with our curve and laws. Do not draw from nothing, and do not trace: our bends sit elsewhere
3. Is there a shared part? Use it
4. Pick the keyline. Is it a sheet, does it hold, does it stand, is it round, is it a sign? That places the big bend
5. Write bodies first, then lines, then marks and modifiers. Round coordinates to .1 or .5
6. `render.py show` it. Compare the size with lucide: ours should look as large
7. Look at the filled state. Is it still the thing without its lines? If not, change the parts, not the rule
8. Look at 16 px, 1x. Take away what is mud
9. Draw it again at least once. The first version is rarely the good one

## Before you hand it in

- [ ] Named in one second at 16 px, both states, light and dark
- [ ] One big bend against firm corners, or a reason why not
- [ ] The form everyone knows, as in lucide, and our curve on its borders. Not lucide with other corners
- [ ] As large and as dark as its neighbours in the family
- [ ] Filled looks like the outlined one filled in
- [ ] No slivers, no crumbs, no near touching lines at 200 px
- [ ] The check passes, and you read its report. An exception stands in the file of the icon, `ALLOWED = {'thick': 'the reason'}`, and only if the rule is really wrong here

The check cannot see whether an icon is good, whether it is recognised, or whether it fits its family. That is your part.
