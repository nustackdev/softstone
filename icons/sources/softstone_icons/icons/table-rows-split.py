"""table-columns-split, turned: a table cut in two along a dashed line, the larger part below."""
from softstone_icons.parts import *

LUCIDE = 'table-rows-split'
CATEGORY = 'layout'
TAGS = 'divide, separate, break, spreadsheet'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 14.5, 22.5, 22.5, 3.2, 3.2, END, END), white=grow(box(1.5, 14.5, 22.5, 33, 3.2), -LINE)),
        [line((x, 15.5), (x, 22.5), filled=((s, 15.5), (s, 22.5))) for x, s in ((8.83, 8.17), (15.17, 15.83))],
        body(box(1.5, 1.5, 22.5, 7.5, END, END, 3.2, 3.2), white=grow(box(1.5, -9, 22.5, 7.5, 3.2), -LINE)),
        [line((x, 1.5), (x, 6.5), filled=((s, 1.5), (s, 6.5))) for x, s in ((8.83, 8.17), (15.17, 15.83))],
        [line((a, 11), (a + 3, 11), heavy=2.8) for a in (1.5, 7.5, 13.5, 19.5)],
    )
