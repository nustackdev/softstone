"""A frame, parted by an upright line. Both halves are open towards it, filled they are solid."""
from softstone_icons.parts import *

LUCIDE = 'square-split-horizontal'
CATEGORY = 'status'
TAGS = 'divide, columns, side by side, cut'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 9, 19.5, FIRM, 0, 0, FIRM)), body(box(15, 4.5, 22.5, 19.5, 0, FIRM, FIRM, 0)),
        opening(box(6.5, 6.5, 17.5, 17.5, 0)), line((12, 1), (12, 23), heavy=2.8),
    )
