"""Two columns in three rows. The cuts between the rows move when filled, so the rows stay equal.
The corners are smaller than FIRM, so the outer cells stay cells."""
from softstone_icons.parts import *

LUCIDE = 'table'
CATEGORY = 'layout'
TAGS = 'grid, rows, cells, spreadsheet, data'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2, 3.2, (4.1, 5), 3.2)),
        line((12, 2.5), (12, 21.5)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
    )
