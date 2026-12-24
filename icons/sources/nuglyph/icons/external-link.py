"""A sheet that opens in its corner."""
from nuglyph.parts import *

LUCIDE = 'external-link'
CATEGORY = 'arrows'
TAGS = 'open, new window, leave'
STATUS = 'draft'
ALLOWED = {'white': 'the arrow head comes too close to the box. A draft, to be redrawn in its batch'}


def draw():
    return Icon(
        body(box(1.5, 4, 20, 22.5, FIRM, FIRM, BIG, FIRM)),
        clear(box(11.5, 0, 24, 12.5, 0, 0, 0, 3)),
        arrow(-45, 16, 8, 14, 6.6, 2.4),
    )
