"""The house with a small heart in it."""
from softstone_icons.parts import *

LUCIDE = 'house-heart'
CATEGORY = 'things'
TAGS = 'home, love, family, favourite place, care'
STATUS = 'approved'


def draw():
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])
    size = .47
    small = [(12 + (x - 12) * size, 13.4 + (y - 12.4) * size, tuple(size * b for b in bend) if isinstance(bend, tuple)
              else size * bend) for x, y, bend in heart]
    return Icon(
        body([(12, 1, 3.8), (22.5, 9.9, 4), (22.5, 22.5, FIRM), (1.5, 22.5, FIRM), (1.5, 9.9, 4)]),
        hole(small),
    )
