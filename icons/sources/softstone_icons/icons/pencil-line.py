"""The pencil, and the line it writes."""
from softstone_icons.parts import *

LUCIDE = 'pencil-line'
CATEGORY = 'writing'
TAGS = 'edit, write, rename, text field'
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
        line(*slanted([(20.8, -w), (20.8, w)])),
        line((13, 21.5), (22.5, 21.5)),
    )
