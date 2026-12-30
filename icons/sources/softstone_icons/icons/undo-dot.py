"""The swing of undo over a dot."""
from softstone_icons.parts import *

LUCIDE = 'undo-dot'
CATEGORY = 'arrows'
TAGS = 'step back, debug, revert'
STATUS = 'approved'
ALLOWED = {'thick': 'the swing and both lines of the head meet in one corner'}


def draw():
    return Icon(
        line((21.4, 19.3), (21.4, 7.4, (8, 8)), (9, 7.4, 3.6), (3, 13.4)),
        line((2.6, 6.2), (2.6, 13.8, .8), (10.2, 13.8)),
        dot(12.2, 18.2, 1.8), sign=True,
    )
