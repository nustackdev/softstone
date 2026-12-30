"""A plain sheet, open at the lower right for the cursor of mouse-pointer."""
from softstone_icons.parts import *

LUCIDE = 'square-mouse-pointer'
CATEGORY = 'layout'
TAGS = 'select element, inspect, click area, cursor'
STATUS = 'approved'


def draw():
    shape = [(9.9, 9.9, 1.8), (25, 16.1, 1.8), (18.5, 18.5, 1), (16.1, 25, 1.8)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    return Icon(
        square(), opening(box(12, 18, 27, 27, 0)), opening(box(18, 12, 27, 27, 0)), clear(box(14, 14, 27, 27, 0)),
        over(body(shape, white=white), gap=GAP),
    )
