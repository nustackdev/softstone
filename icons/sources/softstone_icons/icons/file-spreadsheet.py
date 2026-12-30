"""A page with a small table: two rows, two columns."""
from softstone_icons.parts import *

LUCIDE = 'file-spreadsheet'
CATEGORY = 'files'
TAGS = 'table, sheet, excel, csv, data'
STATUS = 'approved'


def draw():
    cells = [line((x, y), (x + 3.8, y), heavy=2.2) for y in (13.2, 17.7) for x in (7.1, 13.1)]
    return Icon(page(), cells)
