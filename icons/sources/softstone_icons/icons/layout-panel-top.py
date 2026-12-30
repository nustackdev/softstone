"""layout-panel-left, turned: one wide tile, and two square ones below it."""
from softstone_icons.parts import *

LUCIDE = 'layout-panel-top'
CATEGORY = 'layout'
TAGS = 'header, tiles, cards, page'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 10.5, 3, 3, 2, 2)),
        body(box(1.5, 13.5, 10.5, 22.5, 2, 2, 2, 3)),
        body(box(13.5, 13.5, 22.5, 22.5, 2, 2, 4.8, 2)),
    )
