"""A triangle and its mirror image, tip to tip across a dashed line."""
from softstone_icons.parts import *

LUCIDE = 'flip-horizontal-2'
CATEGORY = 'layout'
TAGS = 'mirror, reflect, swap sides, axis'
STATUS = 'approved'


def draw():
    half = [(1.5, 4.7, 2.2), (9.3, 12, 2.8), (1.5, 19.3, 2.2)]
    return Icon(
        body(half),
        body(turn(half, 180)),
        [line((12, a), (12, a + 3), heavy=2.8) for a in (1.5, 7.5, 13.5, 19.5)],
    )
