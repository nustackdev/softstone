"""between-horizontal-start, turned: two rows, and a chevron from the right that points between them."""
from softstone_icons.parts import *

LUCIDE = 'between-horizontal-end'
CATEGORY = 'layout'
TAGS = 'insert, row, add between, after'
STATUS = 'approved'


def draw():
    return Icon(
        body(turn(box(9, 2, 22.5, 11, 2.8, 4.4, 2.8, 2.8), 180)),
        body(turn(box(9, 13, 22.5, 22, 2.8, 2.8, 4.4, 2.8), 180)),
        line(*turn([(2.1, 8.4), (5.7, 12, 1), (2.1, 15.6)], 180), heavy=2.8),
    )
