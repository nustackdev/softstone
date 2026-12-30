"""Two curtains tied back over a stage."""
from softstone_icons.parts import *

LUCIDE = 'theater'
CATEGORY = 'things'
TAGS = 'stage, curtain, show, performance, drama'
STATUS = 'approved'


def draw():
    left = [(1.5, 1.8, .3), (11, 1.8, .3), (6.8, 11.6, 3.6), (8, 17.8, 1.2), (1.5, 17.8, 1.2)]
    right = [(24 - x, y, bend) for x, y, bend in reversed(left)]
    return Icon(
        body(left), body(right), line((1.2, 2.4), (22.8, 2.4), ink=True),
        line((1.5, 21.6), (22.5, 21.6), ink=True),
    )
