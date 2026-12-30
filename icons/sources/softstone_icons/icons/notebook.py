"""A cover with three rings across its edge and a band.
The corners are smaller than FIRM, so the rings and the band meet straight edges."""
from softstone_icons.parts import *

LUCIDE = 'notebook'
CATEGORY = 'writing'
TAGS = 'journal, notes, diary, book'
STATUS = 'approved'


def draw():
    rings = []
    for y in (6.8, 12, 17.2):   # a ring crosses the edge: a line in outlined, a stub and a white slot in filled
        rings += [line((1.6, y), (7.4, y), ink=True), seam((4.9, y), (7.3, y), longer=0)]
    return Icon(body(box(3.5, 1.5, 21, 22.5, 3.2, 3.2, FIRM, 3.2)), rings, line((14.6, 1.5), (14.6, 22.5)))
