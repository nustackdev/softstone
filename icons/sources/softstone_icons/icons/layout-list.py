"""Two tiles, each with a long and a short line."""
from softstone_icons.parts import *

LUCIDE = 'layout-list'
CATEGORY = 'layout'
TAGS = 'rows, cards, feed, entries'
STATUS = 'approved'


def draw():
    tiles = [body(box(1.5, y, 10, y + 8.5, 2.3, 2.3, 3.6, 2.3)) for y in (1.5, 14)]
    lines = [line((13.5, y), (x, y), heavy=2.4) for y, x in ((3.5, 22.5), (8.2, 19), (16, 22.5), (20.7, 19))]
    return Icon(tiles, lines)
