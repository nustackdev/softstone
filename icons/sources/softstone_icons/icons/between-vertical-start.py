"""between-horizontal-start, turned: two columns, and a chevron from above that points between them."""
from softstone_icons.parts import *

LUCIDE = 'between-vertical-start'
CATEGORY = 'layout'
TAGS = 'insert, column, add between, before'
STATUS = 'approved'


def draw():
    return Icon(
        body(turn(box(9, 2, 22.5, 11, 2.8, 4.4, 2.8, 2.8), 90)),
        body(turn(box(9, 13, 22.5, 22, 2.8, 2.8, 4.4, 2.8), 90)),
        line(*turn([(2.1, 8.4), (5.7, 12, 1), (2.1, 15.6)], 90), heavy=2.8),
    )
