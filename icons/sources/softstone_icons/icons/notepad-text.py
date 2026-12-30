"""A sheet that hangs on three rings, with two lines of text.
The upper corners are smaller than FIRM: the rings need a straight side."""
from softstone_icons.parts import *

LUCIDE = 'notepad-text'
CATEGORY = 'writing'
TAGS = 'notes, memo, list, writing pad'
STATUS = 'approved'


def draw():
    rings = []
    for x in (7.8, 12, 16.2):   # a ring crosses the edge: a line in outlined, a stub and a white slot in filled
        rings += [line((x, 1.6), (x, 7.4), ink=True), seam((x, 4.9), (x, 7.3), longer=0)]
    return Icon(
        body(box(3, 3.5, 21, 22.7, 3.2, 3.2, 6.5, FIRM)), rings,
        line((7.4, 12.6), (16.6, 12.6)), line((7.4, 17.1), (12.6, 17.1)),
    )
