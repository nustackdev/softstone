"""flip-horizontal-2, turned."""
from softstone_icons.parts import *

LUCIDE = 'flip-vertical-2'
CATEGORY = 'layout'
TAGS = 'mirror, reflect, upside down, axis'
STATUS = 'approved'


def draw():
    half = [(1.5, 4.7, 2.2), (9.3, 12, 2.8), (1.5, 19.3, 2.2)]
    return Icon(
        body(turn(half, 90)),
        body(turn(half, 270)),
        [line((a, 12), (a + 3, 12), heavy=2.8) for a in (1.5, 7.5, 13.5, 19.5)],
    )
