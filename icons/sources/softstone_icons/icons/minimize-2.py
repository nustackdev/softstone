"""The two arrows of maximize-2, from opposite corners to the middle."""
from softstone_icons.parts import *

LUCIDE = 'minimize-2'
CATEGORY = 'layout'
TAGS = 'collapse, shrink, exit full screen, smaller'
STATUS = 'approved'


def draw():
    parts = []
    for turned, x, y in ((135, 17.9, 6.1), (-45, 6.1, 17.9)):
        shaft, head = arrow(turned, x, y, 11.4, 6.2, 2.4)
        shaft.more['heavy'] = LINE
        parts += [shaft, head]
    return Icon(parts, sign=True)
