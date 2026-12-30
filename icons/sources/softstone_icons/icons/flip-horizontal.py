"""A sheet and its mirror image, open towards the dashed line between them.
All corners are equal, or it is no mirror."""
from softstone_icons.parts import *

LUCIDE = 'flip-horizontal'
CATEGORY = 'layout'
TAGS = 'mirror, reflect, swap sides, axis'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 8.5, 22.5, FIRM, END, END, FIRM), white=grow(box(1.5, 1.5, 24, 22.5, FIRM), -LINE)),
        body(box(15.5, 1.5, 22.5, 22.5, END, FIRM, FIRM, END), white=grow(box(0, 1.5, 22.5, 22.5, FIRM), -LINE)),
        [line((12, a), (12, a + 3), heavy=2.8) for a in (1.5, 7.5, 13.5, 19.5)],
    )
