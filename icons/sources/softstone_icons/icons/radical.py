"""The sign of a root, one line, as in `square-radical`."""
from softstone_icons.parts import *

LUCIDE = 'radical'
CATEGORY = 'writing'
TAGS = 'square root, math, formula, calculate'
STATUS = 'approved'


def draw():
    return Icon(line((2.2, 12), (5.4, 12, 1.2), (9.9, 19.8, 1.2), (14.9, 4.2, 1.5), (21.8, 4.2)), sign=True)
