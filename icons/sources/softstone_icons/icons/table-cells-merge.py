"""The table with its middle row in one cell."""
from softstone_icons.parts import *

LUCIDE = 'table-cells-merge'
CATEGORY = 'layout'
TAGS = 'join, combine, span, spreadsheet'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2, 3.2, (4.1, 5), 3.2)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
        line((12, 2.5), (12, 8.83), filled=((12, 2.5), (12, 8.17))),
        line((12, 15.17), (12, 21.5), filled=((12, 15.83), (12, 21.5))),
    )
