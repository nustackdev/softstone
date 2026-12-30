"""The picture of gallery-vertical at the end, and the edges of two behind it. The further back, the shorter."""
from softstone_icons.parts import *

LUCIDE = 'gallery-vertical-end'
CATEGORY = 'layout'
TAGS = 'stack, history, versions, feed'
STATUS = 'approved'


def draw():
    edges = [line((a, y), (24 - a, y), filled=((a, solid), (24 - a, solid)), heavy=2.8)
             for a, y, solid in ((7.5, 2.5, 2.9), (4.5, 7, 7.4))]
    return Icon(body(box(1.5, 10.5, 22.5, 22.5, FIRM, FIRM, 5, FIRM)), edges)
