"""A plain sheet, and a pen that writes on it from the upper right corner. A white band names the pen when filled."""
from nuglyph.parts import *

LUCIDE = 'square-pen'
CATEGORY = 'status'
TAGS = 'edit, write, compose, note'
STATUS = 'approved'


def draw():
    w, long = 3.3, 19.6  # half the width of the pen, and its length
    pen = [(-.4, 0, 0), (6, -w, 1.2), (long, -w, 2.4), (long, w, 2.4), (6, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .9
    band = [(long - 4.6, -w), (long - 4.6, w)]
    pen, white, band = (turn(move(p, 6.8, 17.2), -45, 6.8, 17.2) for p in (blunt(pen, 0, 1.9), white, band))
    return Icon(
        square(),
        clear(box(12.6, 0, 24, 11.4, 0)),
        over(body(pen, white=white), gap=GAP),
        seam(*band),
    )
