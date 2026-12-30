"""Off: the slash crosses `pencil` below its band."""
from softstone_icons.parts import *

LUCIDE = 'pencil-off'
CATEGORY = 'writing'
TAGS = 'no editing, read only, locked, cannot write'
STATUS = 'approved'


def slanted(points):
    """drawn lying on the x axis from its point on, then laid into the box"""
    return turn(move(points, 1, 23), -45, 1, 23)


def draw():
    w = 4  # half its width
    shape = [(-.6, 0, 0), (8.2, -w, 1.3), (27.4, -w, 3), (27.4, w, 3), (8.2, w, 1.3)]
    white = grow(shape, -LINE)
    white[0][2] = .9
    return Icon(
        body(slanted(blunt(shape, 0, 2.4)), white=slanted(white)),
        line(*slanted([(22.3, -w), (22.3, w)])),
        slash(),
    )
