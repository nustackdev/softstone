"""A folder, and a pen over its lower left corner, as in file-pen."""
from softstone_icons.parts import *

LUCIDE = 'folder-pen'
CATEGORY = 'files'
TAGS = 'rename folder, edit project'
STATUS = 'approved'


def draw():
    w, long, x, y = 2.85, 13.4, 1.4, 20.9    # half the width of the pen, its length, its point
    pen = [(-.6, 0, 0), (5.8, -w, 1.2), (long, -w, 1.9), (long, w, 1.9), (5.8, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .5
    pen, white = (turn(move(p, x, y), -45, x, y) for p in (blunt(pen, 0, 1.3), white))
    return Icon(
        folder(seams=False), clear(box(-1, y - 10.6, 5.95, 27, 0)), clear(box(-1, y - 3.2, 10.8, 27, 0)),
        over(body(pen, white=white)),
    )
