"""A page, and the heart over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-heart'
CATEGORY = 'files'
TAGS = 'favourite document, like, love, health record'
STATUS = 'approved'


def draw():
    size, x, y = .49, 6.5, 17.5
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])
    small = [(x + (a - 12) * size, y + (b - 12.4) * size, tuple(size * k for k in bend) if isinstance(bend, tuple)
              else size * bend) for a, b, bend in heart]
    return Icon(page(), clear(box(-1, 11, 13.5, 27, 0, 6, 0, 0)), body(small))
