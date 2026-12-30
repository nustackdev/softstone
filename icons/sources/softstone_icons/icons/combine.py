"""Two tiles, the edges of two more that move over, and an arrow into the new one."""
from softstone_icons.parts import *

LUCIDE = 'combine'
CATEGORY = 'layout'
TAGS = 'merge, join, unite, group'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    ghosts = [line((x, 2.5), (x + 2.6, 2.5, 1.6), (x + 2.6, 9.5, 1.6), (x, 9.5)) for x in (13.4, 18.4)]
    return Icon(
        body(box(1.5, 1.5, 10.5, 10.5, 2.4)), body(box(13.5, 13.5, 22.5, 22.5, 2.4)), ghosts,
        line((2.7, 13.4), (2.7, 18, 3), (10, 18), heavy=2.4),
        line((6.9, 14.2), (10.7, 18, 1.4), (6.9, 21.8), heavy=2.4),
    )
