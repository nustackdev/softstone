"""An arrow up, and three lines that get longer below. All of it is 2.4 when filled, so the lines stay lines."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-narrow-wide'
CATEGORY = 'arrows'
TAGS = 'sort ascending, smallest first, order'
STATUS = 'approved'


def draw():
    rows = [line((11.5, y), (x, y)) for y, x in ((11, 17), (15.5, 19.8), (20, 22.5))]
    parts = arrow(270, x=7, y=11.6, long=18.8, wing=5, bend=2.6) + rows
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
