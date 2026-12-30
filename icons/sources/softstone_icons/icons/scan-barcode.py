"""The corners of scan around three bars, unevenly spaced like a code."""
from softstone_icons.parts import *

LUCIDE = 'scan-barcode'
CATEGORY = 'layout'
TAGS = 'product, price, checkout, reader'
STATUS = 'approved'


def draw():
    bars = [line((x, 7), (x, 17), heavy=2.4) for x in (7.8, 11.9, 16.8)]
    return Icon(corners(3, 4, 3.4), bars, sign=True)
