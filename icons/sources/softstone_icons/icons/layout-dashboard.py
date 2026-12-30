"""One plain sheet in four tiles, high and low by turns. Together they have the corners of the sheet.
The tiles are small, so their corners are smaller than FIRM."""
from softstone_icons.parts import *

LUCIDE = 'layout-dashboard'
CATEGORY = 'layout'
TAGS = 'home, overview, tiles, widgets'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 11, 13, 3, 1.8, 1.8, 1.8)),
        body(box(13, 1.5, 22.5, 9, 1.8, 3, 1.8, 1.8)),
        body(box(13, 11, 22.5, 22.5, 1.8, 1.8, 5.6, 1.8)),
        body(box(1.5, 15, 11, 22.5, 1.8, 1.8, 1.8, 3)),
    )
