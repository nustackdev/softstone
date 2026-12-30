"""The person of `user-cog`, one shoulder comes down to the point of the pen of `file-pen`."""
from softstone_icons.parts import *

LUCIDE = 'user-pen'
CATEGORY = 'people'
TAGS = 'edit profile, rename, change account'
STATUS = 'approved'


def bust():
    """a body beside a tool: one shoulder comes down round the tool"""
    return [body([(1, 13.4, (7.6, 5.4)), (10.9, 13.4, (3.8, 4.4)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening(box(3, 20.1, 16, 25, 0)), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    w, long, x, y = 2.8, 12, 13, 22.8     # half the width of the pen, its length, its point
    pen = [(-.6, 0, 0), (5.6, -w, 1.2), (long, -w, 1.9), (long, w, 1.9), (5.6, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .5
    pen, white = (turn(move(p, x, y), -45, x, y) for p in (blunt(pen, 0, 1.3), white))
    return Icon(
        head(7.6, 6.4, 4.6, 5.1), bust(),
        body(pen, white=white),
    )
