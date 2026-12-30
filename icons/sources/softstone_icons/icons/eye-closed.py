"""The lower lid of eye, as wide and with the same bends, and three lashes."""
from softstone_icons.parts import *

LUCIDE = 'eye-closed'
CATEGORY = 'layout'
TAGS = 'hide, hidden, private, asleep'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.9, 8), (7.3, 14.5, (6.3, 4.6)), (16.7, 14.5, (4.6, 6.3)), (22.1, 8)),
        line((6, 12.4), (3.2, 16.4)), line((12, 14.5), (12, 19.8)), line((18, 12.4), (20.8, 16.4)),
        sign=True,
    )
