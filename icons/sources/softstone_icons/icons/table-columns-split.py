"""A table cut in two along a dashed line. Both parts are open at the far side: the table goes on there."""
from softstone_icons.parts import *

LUCIDE = 'table-columns-split'
CATEGORY = 'layout'
TAGS = 'divide, separate, break, spreadsheet'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 9.5, 22.5, END, 3.2, 3.2, END), white=grow(box(-9, 1.5, 9.5, 22.5, 3.2), -LINE)),
        [line((1.5, y), (8.5, y), filled=((1.5, s), (8.5, s))) for y, s in ((8.83, 8.17), (15.17, 15.83))],
        body(box(16.5, 1.5, 22.5, 22.5, 3.2, END, END, 3.2), white=grow(box(16.5, 1.5, 33, 22.5, 3.2), -LINE)),
        [line((17.5, y), (22.5, y), filled=((17.5, s), (22.5, s))) for y, s in ((8.83, 8.17), (15.17, 15.83))],
        [line((13, a), (13, a + 3), heavy=2.8) for a in (1.5, 7.5, 13.5, 19.5)],
    )
