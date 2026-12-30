"""One high tile, and two square ones beside it. 3 apart, so every edge is a whole pixel at 16."""
from softstone_icons.parts import *

LUCIDE = 'layout-panel-left'
CATEGORY = 'layout'
TAGS = 'sidebar, tiles, cards, page'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 10.5, 22.5, 3, 2, 2, 3)),
        body(box(13.5, 1.5, 22.5, 10.5, 2, 3, 2, 2)),
        body(box(13.5, 13.5, 22.5, 22.5, 2, 2, 4.8, 2)),
    )
