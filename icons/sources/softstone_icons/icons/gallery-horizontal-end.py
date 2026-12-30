"""gallery-vertical-end, turned: the picture at the end, and the edges of two behind it."""
from softstone_icons.parts import *

LUCIDE = 'gallery-horizontal-end'
CATEGORY = 'layout'
TAGS = 'stack, history, versions, slides'
STATUS = 'approved'


def draw():
    edges = [line((x, a), (x, 24 - a), filled=((solid, a), (solid, 24 - a)), heavy=2.8)
             for a, x, solid in ((7.5, 2.5, 2.9), (4.5, 7, 7.4))]
    return Icon(body(box(10.5, 1.5, 22.5, 22.5, FIRM, FIRM, 5, FIRM)), edges)
