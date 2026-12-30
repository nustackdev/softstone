"""The corners of scan and one long line across the middle."""
from softstone_icons.parts import *

LUCIDE = 'scan-line'
CATEGORY = 'layout'
TAGS = 'scanner, read code, barcode, level'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 4, 3.4), line((5.5, 12), (18.5, 12)), sign=True)
