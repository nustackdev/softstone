"""The swing of `activity` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-activity'
CATEGORY = 'status'
TAGS = 'pulse, health, monitor, heartbeat'
STATUS = 'approved'


def draw():
    return Icon(
        square(), line((5.8, 12), (7.8, 12, .8), (9.6, 7.4, 1.2), (14.4, 16.6, 1.2), (16.2, 12, .8), (18.2, 12)),
    )
