"""The sign of a root in a plain sheet, one line."""
from softstone_icons.parts import *

LUCIDE = 'square-radical'
CATEGORY = 'status'
TAGS = 'square root, math, formula, calculate'
STATUS = 'approved'


def draw():
    return Icon(square(), line((6, 12), (7.6, 12, .8), (10.6, 17, .8), (14, 7, 1), (18, 7)))
