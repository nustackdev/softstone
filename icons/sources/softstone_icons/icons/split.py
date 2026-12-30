"""One way that parts in two."""
from softstone_icons.parts import *

LUCIDE = 'split'
CATEGORY = 'arrows'
TAGS = 'fork, divide, branch, separate'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 22.4), (12, 11.8, 3.6), (3, 2.8)),
        line((14.4, 9.4), (21, 2.8)),
        line((9, 2.4), (2.4, 2.4, 2.5), (2.4, 9)),
        line((15, 2.4), (21.6, 2.4, 2.5), (21.6, 9)),
        sign=True,
    )
