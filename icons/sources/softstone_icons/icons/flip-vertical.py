"""flip-horizontal, turned."""
from softstone_icons.parts import *

LUCIDE = 'flip-vertical'
CATEGORY = 'layout'
TAGS = 'mirror, reflect, upside down, axis'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 8.5, FIRM, FIRM, END, END), white=grow(box(1.5, 1.5, 22.5, 24, FIRM), -LINE)),
        body(box(1.5, 15.5, 22.5, 22.5, END, END, FIRM, FIRM), white=grow(box(1.5, 0, 22.5, 22.5, FIRM), -LINE)),
        [line((a, 12), (a + 3, 12), heavy=2.8) for a in (1.5, 7.5, 13.5, 19.5)],
    )
