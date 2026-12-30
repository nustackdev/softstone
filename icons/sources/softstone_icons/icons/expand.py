"""Four arrows from the middle to the corners. The shafts stay thin when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'expand'
CATEGORY = 'layout'
TAGS = 'enlarge, full size, grow, stretch'
STATUS = 'approved'


def draw():
    parts = []
    for k in range(4):
        shaft, head = arrow(45 + 90 * k, *turn([(17.4, 17.4)], 90 * k)[0], 10, 5, 2.5)
        shaft.more['heavy'], head.more['heavy'] = LINE, 2.4
        parts += [shaft, head]
    return Icon(parts, sign=True)
