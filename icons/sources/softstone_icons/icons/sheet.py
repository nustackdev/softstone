"""The table with a whole head row and three columns below it. The cuts move when filled, so the cells stay equal."""
from softstone_icons.parts import *

LUCIDE = 'sheet'
CATEGORY = 'layout'
TAGS = 'spreadsheet, grid, cells, excel, data'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2, 3.2, 4.1, 3.2)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
        [line((x, 8.83), (x, 21.5), filled=((moved, 8.17), (moved, 21.5)))
         for x, moved in ((8.83, 8.17), (15.17, 15.83))],
    )
