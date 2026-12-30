"""The pin of map-pin-plus and the pen of user-round-pen in front of it."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-pen'
CATEGORY = 'things'
TAGS = 'edit place, rename location, change address'
STATUS = 'approved'


def draw():
    w, long, x, y = 2.8, 12, 13, 22.8     # half the width of the pen, its length, its point
    pen = [(-.6, 0, 0), (5.6, -w, 1.2), (long, -w, 1.9), (long, w, 1.9), (5.6, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .5
    pen, white = (turn(move(p, x, y), -45, x, y) for p in (blunt(pen, 0, 1.3), white))
    return Icon(
        body(move(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))]), -1.8, 0)),
        hole(round_form(10.2, 9.8, 3.7)),
        opening(box(16.4, 11, 22, 14, 0)),
        opening([(10.2, 17), (14.8, 17), (14.8, 23.6), (10.2, 20.3)]),      # a square end beside the point
        over(body(pen, white=white)),
    )
