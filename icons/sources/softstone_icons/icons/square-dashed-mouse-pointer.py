"""The frame of `square-dashed`, open at the lower right for the cursor of `square-mouse-pointer`."""
from softstone_icons.parts import *

LUCIDE = 'square-dashed-mouse-pointer'
CATEGORY = 'status'
TAGS = 'select element, inspect, pick, area, cursor'
STATUS = 'approved'


def draw():
    frame = grow(box(1.5, 1.5, 22.5, 22.5, 3.2), -LINE / 2)
    gaps = [(6, 0, 9, 9), (15, 0, 18, 9), (0, 6, 9, 9), (0, 15, 9, 18), (6, 18, 8.4, 24), (18, 6, 24, 8.4)]
    shape = [(9.9, 9.9, 1.8), (25, 16.1, 1.8), (18.5, 18.5, 1), (16.1, 25, 1.8)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    return Icon(
        line(*frame, closed=True, heavy=2.8),
        [clear(box(*gap, 0)) for gap in gaps],
        clear(box(11.5, 18, 27, 27, 0)), clear(box(18, 11.5, 27, 27, 0)),
        over(body(shape, white=white), gap=GAP),
    )
