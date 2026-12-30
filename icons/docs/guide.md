# How to draw an icon

There are two sets, outlined and filled, but every icon is drawn once. You write its parts, and the tools make both states from them. Read [laws.md](laws.md) first: this page is how to follow it.

## Quick start

You need [uv](https://docs.astral.sh/uv/) and Google Chrome. Run the commands in the folder `icons/`.

```sh
uv run python proofs/render.py show bell mail   # proofs/out/show.png: large, next to lucide. show-16.png: real pixels at 16
uv run python -m softstone_icons.check bell mail        # must pass
uv run python -m softstone_icons.build bell mail        # writes svg/outlined and svg/filled
```

One icon is one file, `sources/softstone_icons/icons/<name>.py`, with the name lucide gives it. It holds the drawing and everything that is said about the icon. Touch only the files of your own icons and their svgs. `pen.py`, `icon.py` and `parts.py` change everybody's icons: ask before you change them.

```python
"""A page with two lines of text."""
from softstone_icons.parts import *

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
| firm corner of a body | `FIRM` 4. Small bodies 1.2 to 2 |
| big bend | `BIG` 7. Smaller bodies: about a third of the short side |
| inside corners, ends, joints | done by the tools |
| dot | 2.7 wide, 3.4 when it stands alone |

## Our curve

|x|^3 + |y|^3 = r^3, large or small, stretched or laid into a slant. It is what every point with a bend draws, so you get it without asking. Natural curves come from `arc`, `wheel` and `ellipse`.

**The exception: an icon that is nothing but a shape** and is named after it shows that shape: `circle` and `circle-dashed` are true circles, `square` and `square-dashed` have four equal firm corners, `triangle`, `diamond` and `hexagon` have all corners alike. `squircle` and `squircle-dashed` are our own round form: the plainest thing our curve can draw. As soon as something stands in a shape or breaks it (`circle-check`, `info`, `square-pen`), it is one of ours again, with our curve and our bend.

**Round forms** are four bends with nothing between them: `round_form(x, y, h, v)`. In a thin line and with equal sides they soon read as a tile, so give them what softstone display gives its o, 0 and a:

- **Sides.** What turns or looks (lens, iris, hub, clock) has equal sides. What stands (head, bow) is a little taller than wide, about 1.1
- **Company.** Something leaves it, stands under it or stands in it: a long handle, shoulders, hands, a tail
- **A round inside.** Where the bends meet outside, they meet inside. The pen does it
- **Size.** A ring inside a body is at least 7.2 wide outside. Smaller than that: a `dot`, or nothing

**Ours or natural?** Ours, unless the icon breaks with it. Round in real life is no reason, and "a circle looks nicer" is none either: a circle nearly always looks nice, and a set full of circles is anyone's. These were all tried both ways, and the owner chose:

| Ours, although round in life | Natural, because ours broke it |
|---|---|
| `sun`, `atom`, `map-pin`, `heart`, `settings` | `history`, `rotate-cw`, `refresh-cw`: a full turn, the arrow stopped at every side |
| waves and dials: `rss`, `volume-2`, `gauge` | `database`, `coins`: a round lid seen from the side became a folded sheet |
| nodes and links: `git-branch`, `share-2`, `link` | `cloud`, `moon`, `flame`, `palette`: one lobe needed many small bends, or became a tile |
| lenses, faces, talk: `camera`, `webcam`, `smile-plus`, `message-circle` | `target`, `chart-pie`, `infinity`: read as a camera, lost its middle, stopped on its way |
| arrows that only swing back: `undo-2`, `redo-2` | `hand-grab`: small round knuckles became battlements |
| `wifi`, `wind`, `lightbulb`, `brain` | `car`, `truck`, `bike`, `accessibility`: a wheel stopped at every side |
| | `globe`, `bomb`, `webhook`: a window, a fruit, hooks that held nothing |

- Draw it ours, and draw it well: most icons that look squeezed need another proportion, not another curve. Try at least two
- It is broken when it is named wrong, when a turn stops turning, or when one bend has to become many. Nothing else counts
- If it is broken, keep your best one with our curve in the file of the icon and put the natural one next to it, `variants/<name>-1.py`. The owner picks between the two. Expect one or two in a batch of forty
- The natural one is a true arc, `arc`, `wheel` or `ellipse`, with as few pieces as possible, our ends and our corners. Never a circle built of many short bends
- It says what broke in one line: `CURVE = 'the arrow turns, a squircle stops it'`

**Forms without straight sides** (heart, cloud, eye, leaf, flame): start from the known silhouette and look at the filled one at 16 px first.

- A shoulder (heart, bell, lid) is **one** bend on a leaning edge, a corner of 100 to 125 degrees. Three short ones look like facets
- A full lobe (cloud) is a natural arc. Drawn with our curve it was either a box or had eight sides
- Where two lobes meet, the first one turns down before the step, about 2.5 deep, so the step is seen in the black shape. Lobes are unequal, equal ones are a hat
- It must be named from the filled silhouette alone

**Letters beside a sign** (sort a to z): they share its top and its foot, and are as dark as it is.

**An arrow in front of a bar** keeps 1.8 of white at its tip when filled.

**Signs in a frame** (`circle-arrow-right`, `square-code`) have firmer elbows than free ones, 1.4 to 1.5, and share one field: an x is 3.8 from its middle to its ends. What meets the frame meets it at a clear angle, or stands 1.5 free of it.

**Marks in a list** stand in the middle of their row. The rows have one distance, the text is longer than the mark. Beside a minus the row is short, or the two read as a dashed line.

**Marks and tools on a page or folder.** A mark (plus, minus, x, check, arrow up or down) stands in the middle. A tool (lens, pen, gear, lock) stands over the lower left corner, all in one field of about 9.5. The ear, the tab and the big bend stay whole.

**Cuts and corners.** A cut, a joint or an open end starts 1.5 after a firm corner, never inside it. If there is no room, move the inner line first, then make this one corner smaller, 2.4 to 3.4. Bodies under 10 wide or high have corners of 2 to 3.

**An arrow that crosses the edge** of a filled body is white inside and dark outside (`clipboard-copy`, `file-input`). Pairs do it at the same height.

**Letters** that stand alone share top and foot. Made squatter, a letter of softstone display gets a smaller bend. A letter cut by a line is drawn whole first. Numbered headings share one H in one place.

**People.** Marks beside a person stay 2 when filled. A person behind keeps a head and a shoulder. A bust too small for its notch is solid. Round shoulders are one full bend without a peak.

**Arrows are lines,** also `reply` and `forward`. What differs in lucide between two near twins stays different here.

**Wheels** are true circles, tyre and hub, in both states. When filled, a little white over the wheel parts it from the body.

**Animals** are one full mass with few long bends, blunt ears and tips, and one size of eye. They are named from the silhouette without the eyes. Warm, never cute.

**A partly hidden round thing** shows more than one of its bends, or it is shown whole and smaller (`cloud-sun`, `sun-moon`).

**Glass and vessels** fill up to their level, the rest stays open (`wine`, `flask-conical`).

**The white in a solid** is looked at alone: where white lines meet they make signs, a T, a 7, a theta. White marks stay near the edge they belong to. A line across a body makes no lid.

**Nothing joins our round form at its corner,** where it is fullest. A neck or a stem stands on a side (`apple`).

**Two bodies struck through** (`server-off`) are white on one side of the slash only, and each keeps its own mark. If the usual slash would lie along the form, it runs the other way (`phone-off`). A dial keeps its hand, coming out from under the slash (`timer-off`).

**A tool beside a person** ends in a shoulder that comes down round it. **A box with a tool** keeps a short left wall, else it falls into slabs when filled (`package-search`).

**Small parts.** Windows in a small body are at least 2.5 deep. Wicks and pins stay 2 when filled. Tiles stand 3 apart. A small bolt is 2 wide to 3 high, squarer it is a sparkle. A single square light in a solid is the sun of a photo, a short bar is not. A white bar alone in a solid is a minus: cut from edge to edge (`gem`).

**Pairs** show the same things in both, only the difference differs.

**Things struck through** leave no crumbs: a piece beside the slash is long enough to read, or it goes. White on one side of the slash is enough (`eye-off`, `shield-off`).

**Hands** have fingers of equal width when filled, their white is a whole pixel at 16, and the thumb joins without a lump.

**Pointed forms.**

- Triangle (play, skip, warning): `triangle(x, y, side)`. Three equal sides, one bend in each corner, 0.4 of a side long, so a fifth of each side stays straight. No cut points and no second bend, that gives flat pieces. A soft triangle looks small, so its side is longer than the space it seems to fill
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
4. Lines outside a body stay lines of 2 when they are joined to it or repeat it (the rails of `settings-2`, the lower sheets of `layers`)
5. A cut follows a line that outlined has. The folder is the one exception, with its `seam`
6. **What names the icon must survive filling.** The pupil of an eye, the rings of a calendar, the clapper of a bell. Ask what a stranger needs to name it, then look for it in the solid: a ring drawn as a closed `line` keeps its dark middle, a stub outside goes on as a white slot inside (`seam(..., longer=0)`), a small part under the body is a body and fills too
7. No piece floats loose and no cut breaks a corner of the outer shape. Let the white stop short: `line(..., hinge=(0, 2.4))` ends it before the edge, so the ear of a page stays on the page. If a cut parts a body in two large pieces, both its ends run out, and both on a straight stretch of the edge
8. Similar darkness across a family. `uv run python -m softstone_icons.check --report` shows the ink against the category. A solid far above it wants a white part it already has in outlined, a sign far below it is normal
9. **Signs, the exception to "same shape".** If nothing can fill (plus, x, check, arrows, chevrons, lists, charts) or you look through it (search, the bow of a key), set `sign=True`: same drawing, line 2.8 instead of 2. Open lines grow to both sides by .4, closed rings only to the inside. This is on purpose: a thin sign gets lost between solids. Only the thickness grows, not the length. A mark in a lens (zoom) has a radius of 3.5, so the white around it stays above 2 when filled. One body in the icon that fills: not a sign

**Look at filled as an icon of its own.** Most faults of the first batch were here, while outlined was fine:

- **Equal parts are equal in both states.** Three columns that are even as white come out as 6, 4, 6 when solid. The cuts of the filled state may move up to .7 to make the parts even. Nobody sees this when the icon switches
- **A foot to stand on.** Between a cut and the big bend at least 1.5 of straight edge stays. In a narrow strip (the right panel, the last column) the bend gets smaller until it does
- **On must look on.** If filled is only a slightly thicker outline, the icon has no second state. Look for a part that can fill. This is for icons with a closed form that is not looked through. Real signs, and things you look through (`search`, `key`, `maximize`), only get heavier, see 9
- **Dots grow** when filled, from 2.7 to 3.6 with the same middles: in icons made only of dots (`ellipsis`, the grips) and beside lines that grow (`list`)
- **A thing that is on or off by itself** (a toggle) keeps that when filled: off stays hollow with a solid knob, on is solid with a white knob. A solid off looks on
- **Small arrows** inside or beside something: a head of 5 or more from tip to wing end, one thickness for shaft and head, and 1.5 of white between them. If it clots at 2.8, every line of the icon is 2.4 when filled: still seen as heavier, and open. 2 only inside a body
- **The outer edge survives.** Cuts for sprockets, slots or straps stop inside the edge, so the outline still holds the thing together (`film`, `save`)
- **An open thing stays open.** If the opening names it (the arc of a gauge), it does not become a dome when filled
- **Few pieces.** A filled icon falls into five pieces at most, and between two whites at least 1.5 of black stays. More pieces are chips, not a thing. Grids and dashed forms are made of pieces and may have more
- **Few cuts.** Two white lines that meet or hook tear a body into shards. One clean cut, or none
- **An open frame fills** when a sign breaks it, as in `square-pen`: the frame is a body, the sign has white around it
- **A sign in a ring or lens** stays 2 thick when its arms are shorter than 3.5. A thicker one is a clot
- **A loose line beside a solid** that carries the meaning is 2.8 when filled: the chevron of `between-...`, the bar of `skip-forward`, the waves of a speaker. A thin one is lost

## Ends, joints, diagonals, inner detail

- Ends are flat, never round
- Diagonals are 45 degrees if nothing speaks against it. Other angles are fine when the thing has them (roof, flap, check)
- Text lines: 2 thick, first long, last short, 4.5 apart. Two lines, not three
- Inside a body: one mark or two or three short lines. If the white between them falls under 1.5, take one away
- Think in pixels: 1.5 units are one pixel at 16. What is under one pixel will be gone
- An inner line meets the outline on a straight piece, never on the big bend, and not within 3 of a corner
- Dashes of a ring: cut square to the ring, all equally heavy, no pinched inside. The frame is drawn whole, then cut. On a true circle a square cut is narrower inside, that is fine
- Rays, ticks and other short bits: 2 thick, at least 3.5 long, 2 away from the body
- Do not run two lines side by side nearly parallel, or at an angle under 30 degrees

## Modifiers

![badges, marks and off](guide/modifiers.png)

- **Mark in the middle** when the body has room of 8 x 8: square, circle, page, folder, message, shield. `plus_mark minus_mark x_mark check_mark` with `(x, y, r)`: r 4.6 in square and circle, 3.6 in page and folder. Leave out text lines and seam. A calendar has the room: its mark stands in the middle of the lower field
- **Badge** otherwise: `badge('plus')` last in the list. It clears the lower right corner and sets the mark there. Always that corner, also where lucide uses another. If its edge runs along a line, move `left` or `top` until it cuts lines about square
- **Badges on a person** have a plus of 6, not 7, and the person is as narrow as in `users`, so both shoulders stay
- **Off**: `slash()` last. Always upper left to lower right. First leave out small inner parts and `clear` lines that would run along it
- Other badges (search, clock, heart, pencil) follow the badge rule: the same clear corner, a small simple version of the sign, about 9 wide

## Families

![icons in families](guide/families.png)

- **Arrows**: `arrow(turned)`, 0 right, 90 down, 180 left, 270 up, -45 upper right. The bend is at the tip. Never redraw one direction. An arrow that enters or leaves a thing clears its way
- **Chevrons**: `chevron(turned)`. Doubles are two smaller ones: `w=5, h=11.4, bend=2.4`
- **Circle and square**: `circle()`, `square()` and a mark. A shield, a message or an octagon work the same way
- **Off keeps the part that names the thing**: the lens of a camera, the wedge of a video camera. The slash goes past it or through it, never instead of it. Where a half would be a sliver (`eye-off`), the slash may lean on it and only the other side is white. Lines beside the slash are cut along it, with 1.6 of white
- **Flat boards** (`monitor`, a tv, a laptop screen, a sign) are no vessels: one small bend lower right or firm corners all round, no pot
- **Small side parts** (a sound wave, steam, a fin) are at least 4 long and 2 thick, or they go
- **Crossing lines** (`atom`) stay 2 when filled if the whites between them would fall under 1.5
- **Letters and figures** are those of softstone display: its a with one bowl, its narrow 0, its 1 with a straight flag, flat ends. Lay the font next to it. Filled, one large letter is 2.8 thick, two letters or small ones 2.5, so the whites inside stay as open as in softstone display Bold
- **Pen or pencil**: a pencil has a band before its end, the eraser. A pen has none: a plain body and a point. With a line below: `-line`
- **Faces** (smile, bot): eyes are dots, the mouth a line as wide as both eyes and a little more, above the middle of the lower half. No other features
- **A mark on a round form** (`smile-plus`) stands at the upper right as in lucide, the ring opens for it. Filled, the clear corner is just the mark and 1.6 around it, no bite into the head
- **Lines into a round node** end at its middle and meet it without a dent
- **A hand on a dial** is at least 5 long, also when filled
- **Marks in a page**: plus, minus, x and check keep their r of 3.6. Drawn marks share one field, 9 wide and 8 high, its middle at (12, 15.6). They fill it: a small mark is a grey spot at 16. A body in a page has at least 2.5 of white inside, both ways, or it is drawn as a line or a solid
- **Low bodies** (a box, a drawer, a pill less than 10 high): the big bend is at most a third of the height, or the box becomes a pot. A pill is the one form with four equal bends, half its height each, and straight above and below
- **A round line that ends in an arrow**: the curve runs into the shaft of the head without a flat piece, and the head is as light as the line
- **Files, folders**: `page()`, `folder(seams=False)` and a mark at (12, 15.4) or (12, 13.6)
- **People**: `person()`, `head()`, `shoulders()`, `feet()`, `users()`. A bust open below, on two flat feet. The person behind is smaller and lies under the front one
- **Clouds, bubbles**: steps in an outline get a soft inside corner of 1.6 or more. A message bubble has a short tail, lower left. Without it nobody reads it
- **Waves, signals**: our curve round one middle, as in `rss` and `volume-2`, 2 apart or more, flat ends. Beside a filled speaker 2.4 thick, 2.8 clots. **Nodes** on a way (`git-branch`, `share-2`): our round form of radius 3.6 or more, joined by lines that end in their middle
- **Media**: play is one body, `triangle`. Bars are bodies 6.5 wide when alone, lines beside a triangle
- **Charts**: axes are one line with a bend in the corner, 4. Bars are lines. Three bars, no more. Signs
- **Devices** you hold (`smartphone`, a remote): a body, bends on both lower corners, 5. Screens are flat boards. Foot and buttons are lines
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
