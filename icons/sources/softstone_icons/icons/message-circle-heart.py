"""The bubble of `message-circle` with a small `heart`."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-heart'
CATEGORY = 'people'
TAGS = 'like, love, kind words, reaction'
STATUS = 'approved'


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])
    size = .47
    small = [(12 + (x - 12) * size, 10.3 + (y - 12.4) * size, tuple(size * b for b in bend) if isinstance(bend, tuple)
              else size * bend) for x, y, bend in heart]
    return Icon(bubble, hole(small))
