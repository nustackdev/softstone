"""The frame of square: four whole corners and a dash on every side, 3 apart, so every end is on a whole pixel at 16.
Lucide has two short dashes on a side. At 16 they run together.
Its corners are smaller than FIRM: every piece ends straight."""
from softstone_icons.parts import *

LUCIDE = 'square-dashed'
CATEGORY = 'status'
TAGS = 'selection, area, placeholder, drop zone'
STATUS = 'approved'


def draw():
    frame = grow(box(1.5, 1.5, 22.5, 22.5, 3.2), -LINE / 2)
    gaps = [box(x, 0, x + 3, 24, 0) for x in (6, 15)]
    return Icon(
        line(*frame, closed=True),
        [(clear(gap), clear(turn(gap, 90))) for gap in gaps],
        sign=True,
    )
