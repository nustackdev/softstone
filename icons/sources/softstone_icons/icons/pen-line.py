"""The pen, and the line it writes."""
from softstone_icons.parts import *

LUCIDE = 'pen-line'
CATEGORY = 'writing'
TAGS = 'write, sign, edit, text field'
STATUS = 'approved'


def slanted(points):
    """drawn lying on the x axis from its point on, then laid into the box"""
    return turn(move(points, 1, 23), -45, 1, 23)


def draw():
    w = 3.6  # half its width
    shape = [(-.6, 0, 0), (8.4, -w, 1.6), (28, -w, 3.6), (28, w, 3.6), (8.4, w, 1.6)]
    white = grow(shape, -LINE)
    white[0][2] = .9
    return Icon(body(slanted(blunt(shape, 0, 2.4)), white=slanted(white)), line((13, 21.5), (22.5, 21.5)))
