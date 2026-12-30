"""A sheet with a head row and a head column, which cross."""
from softstone_icons.parts import *

LUCIDE = 'table-2'
CATEGORY = 'layout'
TAGS = 'spreadsheet, header, pivot, data'
STATUS = 'approved'


def draw():
    return Icon(square(), line((8.5, 2.5), (8.5, 21.5)), line((2.5, 8.5), (21.5, 8.5)))
