"""The board and pen of clipboard-pen, and a line of text beside the pen."""
from softstone_icons.parts import *

LUCIDE = 'clipboard-pen-line'
CATEGORY = 'files'
TAGS = 'edit form, signature, write, fill in'
STATUS = 'approved'


def draw():
    w, long, x, y = 2.85, 12.6, 1.4, 22.6    # half the width of the pen, its length, its point
    pen = [(-.6, 0, 0), (5.8, -w, 1.2), (long, -w, 1.9), (long, w, 1.9), (5.8, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .5
    pen, white = (turn(move(p, x, y), -45, x, y) for p in (blunt(pen, 0, 1.3), white))
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)),
        clear(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)), body(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)),
        seam((7.6, -1), (7.6, 8.1, 2.4), (16.4, 8.1, 2.4), (16.4, -1), longer=0),
        line((13.6, 11.7), (17.4, 11.7)),
        clear(box(-1, y - 10.6, 5.95, 27, 0)), clear(box(-1, y - 3.2, 10.8, 27, 0)),
        over(body(pen, white=white)),
    )
