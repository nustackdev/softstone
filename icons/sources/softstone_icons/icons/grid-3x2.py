"""Three columns in two rows: table, turned. The cuts between the columns move when filled, so they stay equal."""
from softstone_icons.parts import *

LUCIDE = 'grid-3x2'
CATEGORY = 'layout'
TAGS = 'table, cells, tiles, six'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2, 3.2, (5, 4.1), 3.2)),
        line((2.5, 12), (21.5, 12)),
        line((8.83, 2.5), (8.83, 21.5), filled=((8.17, 2.5), (8.17, 21.5))),
        line((15.17, 2.5), (15.17, 21.5), filled=((15.83, 2.5), (15.83, 21.5))),
    )
