"""A line and a dot in a triangle. Its points are cut flat, a single bend there droops."""
from nuglyph.parts import *

LUCIDE = 'triangle-alert'
CATEGORY = 'status'
TAGS = 'warning, caution, danger, attention'
STATUS = 'approved'


def draw():
    shape = [(12, -1.1, 5), (24.7, 21.5, 5), (-.7, 21.5, 5)]
    for k in (2, 1, 0):
        shape = blunt(shape, k, 2.8, 2)
    return Icon(
        body(shape),
        line((12, 8), (12, 13)),
        dot(12, 16.6),
    )
