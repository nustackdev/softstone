"""A plain sheet in three columns. The cuts move when filled: equal as white first, then equal as solids."""
from softstone_icons.parts import *

LUCIDE = 'columns-3'
CATEGORY = 'layout'
TAGS = 'split, three, side by side, board'
STATUS = 'approved'


def draw():
    return Icon(
        square((5, 4.1)),
        line((8.83, 2.5), (8.83, 21.5), filled=((8.17, 2.5), (8.17, 21.5))),
        line((15.17, 2.5), (15.17, 21.5), filled=((15.83, 2.5), (15.83, 21.5))),
    )
