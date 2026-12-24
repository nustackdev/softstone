"""Two columns in three rows. The cuts between the rows move when filled, so the rows stay equal."""
from nuglyph.parts import *

LUCIDE = 'table'
CATEGORY = 'layout'
TAGS = 'grid, rows, cells, spreadsheet, data'
STATUS = 'approved'


def draw():
    return Icon(
        square((4.1, 5)),
        line((12, 2.5), (12, 21.5)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
    )
