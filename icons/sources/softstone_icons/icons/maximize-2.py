"""Two arrows from the middle to opposite corners. The shafts stay thin when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'maximize-2'
CATEGORY = 'layout'
TAGS = 'expand, enlarge, full screen, grow'
STATUS = 'approved'


def draw():
    parts = []
    for turned, x, y in ((-45, 17.4, 6.6), (135, 6.6, 17.4)):
        shaft, head = arrow(turned, x, y, 11.4, 6.4, 2.4)
        shaft.more['heavy'] = LINE
        parts += [shaft, head]
    return Icon(parts, sign=True)
