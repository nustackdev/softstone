"""The table with only its middle row in two cells."""
from softstone_icons.parts import *

LUCIDE = 'table-cells-split'
CATEGORY = 'layout'
TAGS = 'divide, separate, cut, spreadsheet'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2, 3.2, (4.1, 5), 3.2)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
        line((12, 8.83), (12, 15.17), filled=((12, 8.17), (12, 15.83))),
    )
