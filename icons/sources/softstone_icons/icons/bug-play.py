"""The bug with a play sign over its lower right side. The line of its back goes, it would run along the sign."""
from softstone_icons.parts import *

LUCIDE = 'bug-play'
CATEGORY = 'code'
TAGS = 'debug, run, start debugging, test'
STATUS = 'approved'


def pair(*points):
    """a line and its mirror image"""
    return [line(*points), line(*[(24 - x, *rest) for x, *rest in points])]


def draw():
    return Icon(
        pair((7.6, 1.6), (9.8, 4.3)),
        pair((2.5, 5.8), (2.5, 10.5, 3.2), (7, 10.5)),
        line((1.2, 14.9), (7, 14.9)),
        line((2.5, 22.6), (2.5, 19.1, 2.8), (7, 19.1)),
        body(box(8, 3.2, 16, 10, (4.4, 4), (4, 4.4), 0, 0)),
        body(box(5.8, 8.25, 18.2, 22.5, 3, 3, (7, 6.2), (6.2, 7))),
        clear(box(12.1, 11.5, 27, 27, 1.5, 0, 0, 0)), body(triangle(17.3, 17.75, 11.4, 90)),
    )
