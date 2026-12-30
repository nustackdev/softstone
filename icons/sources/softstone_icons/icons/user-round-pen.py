"""The round person of `user-round-cog`, the arch comes down to the pen of `user-pen`."""
from softstone_icons.parts import *

LUCIDE = 'user-round-pen'
CATEGORY = 'people'
TAGS = 'edit profile, rename, change account'
STATUS = 'approved'


def bust():
    """a round body beside a tool: the arch comes down round the tool"""
    return [body([(2.2, 13.2, (7.6, 4.6)), (9.9, 13.2, (2.9, 6.2)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening([(3.4, 20.1), (16, 20.1), (16, 25), (2.7, 25)]), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    w, long, x, y = 2.8, 12, 13, 22.8     # half the width of the pen, its length, its point
    pen = [(-.6, 0, 0), (5.6, -w, 1.2), (long, -w, 1.9), (long, w, 1.9), (5.6, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .5
    pen, white = (turn(move(p, x, y), -45, x, y) for p in (blunt(pen, 0, 1.3), white))
    return Icon(
        head(7.6, 6.5, 4.9, 4.9), bust(),
        body(pen, white=white),
    )
