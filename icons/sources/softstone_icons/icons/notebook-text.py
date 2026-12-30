"""The cover and rings of `notebook`, with two lines of text."""
from softstone_icons.parts import *

LUCIDE = 'notebook-text'
CATEGORY = 'writing'
TAGS = 'journal, notes, diary, log'
STATUS = 'approved'


def draw():
    rings = []
    for y in (6.8, 12, 17.2):   # a ring crosses the edge: a line in outlined, a stub and a white slot in filled
        rings += [line((1.6, y), (7.4, y), ink=True), seam((4.9, y), (7.3, y), longer=0)]
    return Icon(
        body(box(3.5, 1.5, 21, 22.5, 3.2, FIRM, 6.5, 3.2)), rings,
        line((10.8, 9.7), (17.2, 9.7)), line((10.8, 14.3), (14.4, 14.3)),
    )
