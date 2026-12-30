"""gallery-vertical, turned: a picture, and the edges of the ones beside it."""
from softstone_icons.parts import *

LUCIDE = 'gallery-horizontal'
CATEGORY = 'layout'
TAGS = 'carousel, slides, swipe, film'
STATUS = 'approved'


def draw():
    edges = [line((x, 4.5), (x, 19.5), filled=((far, 4.5), (far, 19.5)), heavy=2.8)
            for x, far in ((2.5, 2.9), (21.5, 21.1))]
    return Icon(body(box(6, 1.5, 18, 22.5, FIRM, FIRM, 5, FIRM)), edges)
