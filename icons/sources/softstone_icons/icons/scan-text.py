"""The corners of scan around three rows of text."""
from softstone_icons.parts import *

LUCIDE = 'scan-text'
CATEGORY = 'layout'
TAGS = 'read text, recognise, ocr, copy from picture'
STATUS = 'approved'


def draw():
    rows = [line((6.6, y), (x, y), heavy=2.4) for y, x in ((7.7, 15.6), (12, 17.4), (16.3, 13.2))]
    return Icon(corners(3, 4, 3.4), rows, sign=True)
