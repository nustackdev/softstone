"""An arrow down, and three lines that get longer with it. All of it is 2.4 when filled, so the lines stay lines."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-narrow-wide'
CATEGORY = 'arrows'
TAGS = 'sort ascending, smallest first, order'
STATUS = 'approved'


def draw():
    rows = [line((11.5, y), (x, y)) for y, x in ((4, 17), (8.5, 19.8), (13, 22.5))]
    parts = arrow(90, x=7, y=12.4, long=18.8, wing=5, bend=2.6) + rows
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
