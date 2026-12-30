"""The two chevrons of `square-code` in the sheet of `square-dashed-bottom`."""
from softstone_icons.parts import *

LUCIDE = 'square-dashed-bottom-code'
CATEGORY = 'status'
TAGS = 'snippet, source, partial, program'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2)),
        line((9.8, 7.4), (6.6, 11, 1.4), (9.8, 14.6)),
        line((14.2, 7.4), (17.4, 11, 1.4), (14.2, 14.6)),
        [clear(box(x, 19.5, x + 3, 24, 0)) for x in (6, 15)],
    )
