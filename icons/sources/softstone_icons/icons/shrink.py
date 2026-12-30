"""The four arrows of expand, from the corners to the middle."""
from softstone_icons.parts import *

LUCIDE = 'shrink'
CATEGORY = 'arrows'
TAGS = 'smaller, collapse, reduce, exit full screen'
STATUS = 'approved'


def draw():
    parts = []
    for k in range(4):
        shaft, head = arrow(225 + 90 * k, *turn([(18, 18)], 90 * k)[0], 10, 4.8, 2.4)
        shaft.more['heavy'], head.more['heavy'] = LINE, 2.4
        parts += [shaft, head]
    return Icon(parts, sign=True)
