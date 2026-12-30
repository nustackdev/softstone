"""The cell of battery with a plus. When outlined the cell opens for it."""
from softstone_icons.parts import *

LUCIDE = 'battery-plus'
CATEGORY = 'media'
TAGS = 'power, add, charge, energy'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 5.5, 18.5, 18.5, FIRM, FIRM, 4, FIRM)), line((21.7, 9.5), (21.7, 14.5), heavy=2.4),
        opening(box(7, 4, 13, 9, 0)), opening(box(7, 15, 13, 20, 0)), plus_mark(10, 12, 4),
    )
