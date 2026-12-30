"""A sheet that is rolled in above and below, with two lines of text.
When filled, one white line parts the lower roll."""
from softstone_icons.parts import *

LUCIDE = 'scroll-text'
CATEGORY = 'files'
TAGS = 'log, history, script, document, license'
STATUS = 'approved'


def draw():
    roll = box(10, 16.5, 22.8, 22.5, 1.4, 2, 3.6, 1.4)
    return Icon(
        body([(5, 1.5, 2), (19.5, 1.5, 6), (19.5, 22.5, 1), (5, 22.5, 6)]),
        body(box(1.2, 1.5, 7, 9, 3.6, 0, 0, 1.6)),
        seam((9, 15.5), (19.5, 15.5), longer=(0, 2)),
        clear(roll), body(roll),
        line((9.4, 6.5), (15.2, 6.5)), line((9.4, 11), (15.2, 11)),
    )
