"""A flat board that hangs from a rail, on two legs. Firm corners, a big bend makes it a pot."""
from softstone_icons.parts import *

LUCIDE = 'presentation'
CATEGORY = 'media'
TAGS = 'slides, board, talk, screen'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 2, 21, 16.5, .3, .3, 3.2, 3.2)),
        line((1.5, 3), (22.5, 3), ink=True),
        line((6.4, 21.8), (12, 15.4, .5), (17.6, 21.8), ink=True),
    )
