"""A board and a circle of the same height, both whole, as in lucide. Filled, their lines turn white."""
from softstone_icons.parts import *

LUCIDE = 'rectangle-circle'
CATEGORY = 'status'
TAGS = 'shapes, overlap, figma, mask'
STATUS = 'approved'
ALLOWED = {'thick': 'the edge of the board runs into the ring, as in lucide'}
CURVE = 'the icon is named after a circle, with our curve it is a tile on a board'


def draw():
    x, y, r = 14, 12, 8.8
    return Icon(
        body(box(1.2, y - r, x + 1, y + r, FIRM, 0, 0, FIRM)), body(wheel(x, y, r)),
        line((x, y - r + 1), (x, y + r - 1)), line(arc(x, y, r - 1, 124, 236)),
    )
