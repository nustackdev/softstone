"""A plain sheet in three rows. The cuts move when filled: equal as white first, then equal as solids."""
from softstone_icons.parts import *

LUCIDE = 'rows-3'
CATEGORY = 'layout'
TAGS = 'split, three, stacked, lanes'
STATUS = 'approved'


def draw():
    return Icon(
        square((4.1, 5)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
    )
