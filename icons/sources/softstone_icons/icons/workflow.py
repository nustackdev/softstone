"""Two boxes, and one bend from the first into the second."""
from softstone_icons.parts import *

LUCIDE = 'workflow'
CATEGORY = 'code'
TAGS = 'process, steps, automation, pipeline'
STATUS = 'approved'


def draw():
    return Icon(
        line((6, 9.5), (6, 18, 3.6), (14.5, 18)),
        body(box(1.5, 1.5, 10.5, 10.5, 2.4)),
        body(box(13.5, 13.5, 22.5, 22.5, 2.4, 2.4, 3.6, 2.4)),
    )
