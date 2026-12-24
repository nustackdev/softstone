"""The body of triangle-alert: three points alike, cut flat."""
from nuglyph.parts import *

LUCIDE = 'triangle'
CATEGORY = 'status'
TAGS = 'shape, delta, up, geometry'
STATUS = 'draft'


def draw():
    shape = [(12, -1.1, 5), (24.7, 21.5, 5), (-.7, 21.5, 5)]
    for k in (2, 1, 0):
        shape = blunt(shape, k, 2.8, 2)
    return Icon(body(shape))
