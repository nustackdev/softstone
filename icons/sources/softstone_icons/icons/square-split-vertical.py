"""A frame, parted by a level line: `square-split-horizontal` turned."""
from softstone_icons.parts import *

LUCIDE = 'square-split-vertical'
CATEGORY = 'status'
TAGS = 'divide, rows, stacked, cut'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4.5, 1.5, 19.5, 9, FIRM, FIRM, 0, 0)), body(box(4.5, 15, 19.5, 22.5, 0, 0, FIRM, FIRM)),
        opening(box(6.5, 6.5, 17.5, 17.5, 0)), line((1, 12), (23, 12), heavy=2.8),
    )
