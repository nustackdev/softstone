"""A picture, and the edges of the ones above and below it. They are shorter, so they lie further back."""
from softstone_icons.parts import *

LUCIDE = 'gallery-vertical'
CATEGORY = 'layout'
TAGS = 'carousel, slides, feed, scroll'
STATUS = 'approved'


def draw():
    edges = [line((4.5, y), (19.5, y), filled=((4.5, far), (19.5, far)), heavy=2.8)
            for y, far in ((2.5, 2.9), (21.5, 21.1))]
    return Icon(body(box(1.5, 6, 22.5, 18, FIRM, FIRM, 5, FIRM)), edges)
