"""A plain barrel with a round end, and a point. No band: that is the pencil."""
from softstone_icons.parts import *

LUCIDE = 'pen'
CATEGORY = 'writing'
TAGS = 'write, edit, ink, sign'
STATUS = 'approved'


def slanted(points):
    """drawn lying on the x axis from its point on, then laid into the box"""
    return turn(move(points, 1, 23), -45, 1, 23)


def draw():
    w = 3.6  # half its width
    shape = [(-.6, 0, 0), (8.4, -w, 1.6), (28, -w, 3.6), (28, w, 3.6), (8.4, w, 1.6)]
    white = grow(shape, -LINE)
    white[0][2] = .9
    return Icon(body(slanted(blunt(shape, 0, 2.4)), white=slanted(white)))
