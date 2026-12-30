"""One line with a tall and a deep swing."""
from softstone_icons.parts import *

LUCIDE = 'activity'
CATEGORY = 'media'
TAGS = 'pulse, health, monitor, heartbeat'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.4, 12), (5.3, 12, 1.4), (8.7, 3.2, 2.2), (15.3, 20.8, 2.2), (18.7, 12, 1.4), (22.6, 12)),
        sign=True,
    )
