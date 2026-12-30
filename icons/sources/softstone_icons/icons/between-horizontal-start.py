"""Two rows, and a chevron from the left that points between them. All four are this drawing, turned."""
from softstone_icons.parts import *

LUCIDE = 'between-horizontal-start'
CATEGORY = 'layout'
TAGS = 'insert, row, add between, before'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(9, 2, 22.5, 11, 2.8, 4.4, 2.8, 2.8)),
        body(box(9, 13, 22.5, 22, 2.8, 2.8, 4.4, 2.8)),
        line(*[(2.1, 8.4), (5.7, 12, 1), (2.1, 15.6)], heavy=2.8),
    )
