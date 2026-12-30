"""Two pages that bend down into the spine. Below, the white stops short: the pages hang together."""
from softstone_icons.parts import *

LUCIDE = 'book-open'
CATEGORY = 'writing'
TAGS = 'read, docs, guide, manual'
STATUS = 'approved'


def draw():
    page = [(1.5, 3, FIRM), (13, 3, (6.4, 6.4)), (13, 21.7, .3), (11, 21.7, 1), (8.4, 20, 1.6), (1.5, 20, FIRM)]
    other = [(24 - x, y, bend[::-1] if isinstance(bend, tuple) else bend) for x, y, bend in page][::-1]
    return Icon(body(page), body(other), seam((12, 6), (12, 18.6), longer=(3, 0)))
