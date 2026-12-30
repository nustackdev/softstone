"""A sheet seen from above, and the front edges of two more below it."""
from softstone_icons.parts import *

LUCIDE = 'layers'
CATEGORY = 'layout'
TAGS = 'stack, levels, sheets, overlay'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, .6, 3.4), (24, 7.3, 2.8), (12, 14, 3.4), (0, 7.3, 2.8)]),
        [line((1.9, y), (12, y + 5.64, 3.4), (22.1, y)) for y in (11.8, 16.4)],
    )
