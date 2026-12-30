"""The disk of save, and the edge of one behind it, as in images."""
from softstone_icons.parts import *

LUCIDE = 'save-all'
CATEGORY = 'layout'
TAGS = 'disk, floppy, store everything, keep'
STATUS = 'approved'


def draw():
    return Icon(
        body([(5.5, 1.5, 3.4), (17.6, 1.5, 1.5), (22.5, 6.4, 1.5), (22.5, 18.5, 2.6), (5.5, 18.5, 2.6)]),
        line((10.2, 18.5), (10.2, 11.6, 1.2), (17.8, 11.6, 1.2), (17.8, 18.5)),
        line((10.2, 2.5), (10.2, 6.2, 1.2), (16, 6.2), ink=True), seam((10, 5.4), (16, 5.4), longer=0),
        line((2.5, 7), (2.5, 21.5, 5.6), (17, 21.5)),
    )
