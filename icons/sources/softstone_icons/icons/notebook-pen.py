"""A cover with three rings, and the pen that writes in it.
The left corners are smaller than FIRM: the rings need a straight side."""
from softstone_icons.parts import *

LUCIDE = 'notebook-pen'
CATEGORY = 'writing'
TAGS = 'journal, write, diary, log'
STATUS = 'approved'


def draw():
    w, long = 2.8, 13.4  # half the width of the pen, and its length
    pen = [(-.4, 0, 0), (4.8, -w, 1.2), (long, -w, 2.4), (long, w, 2.4), (4.8, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .7
    pen, white = (turn(move(p, 12.2, 12.4), -45, 12.2, 12.4) for p in (blunt(pen, 0, 1.7), white))
    rings = []
    for y in (6.8, 12, 17.2):   # a ring crosses the edge: a line in outlined, a stub and a white slot in filled
        rings += [line((1.6, y), (7, y), ink=True), seam((4.9, y), (6.9, y), longer=0)]
    return Icon(
        body(box(3.5, 1.5, 21, 22.5, 3.2, FIRM, 6.5, 3.2)),
        rings,
        clear(box(14.6, 0, 24, 11.6, 0)),
        over(body(pen, white=white)),
    )
