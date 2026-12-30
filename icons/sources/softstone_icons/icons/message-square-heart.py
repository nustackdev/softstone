"""The bubble of `message-square` with a small `heart`."""
from softstone_icons.parts import *

LUCIDE = 'message-square-heart'
CATEGORY = 'people'
TAGS = 'like, love, kind words, reaction'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])
    size = .5
    small = [(12 + (x - 12) * size, 10.5 + (y - 12.4) * size, tuple(size * b for b in bend) if isinstance(bend, tuple)
              else size * bend) for x, y, bend in heart]
    return Icon(bubble, hole(small))
