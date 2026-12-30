"""A ruler lying flat, and above it the line that says how long it is."""
from softstone_icons.parts import *

LUCIDE = 'ruler-dimension-line'
CATEGORY = 'layout'
TAGS = 'measure, width, size, length'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.7, 1.8), (2.7, 8.2), heavy=2.4), line((21.3, 1.8), (21.3, 8.2), heavy=2.4),
        line((2.5, 5), (21.5, 5), heavy=2.4),
        body(box(1.5, 11.5, 22.5, 22, 3)),
        [line((x, 12.5), (x, 16.1), filled=((x, 13), (x, 13 + long)), heavy=1.5)
         for x, long in ((6.75, 5), (12, 3), (17.25, 5))],
    )
