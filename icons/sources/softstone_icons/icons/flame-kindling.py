"""The flame of flame, smaller, over two crossed logs."""
from softstone_icons.parts import *

LUCIDE = 'flame-kindling'
CATEGORY = 'things'
TAGS = 'campfire, bonfire, camping, fire'
STATUS = 'approved'
CURVE = 'the round belly makes it a flame, with our curve it is a bag'


def draw():
    k, x, y = .64, 4.32, .4       # the flame at this size, from here
    shape = [(11.8, .8, 1.2), (14, 4.3, (2.4, 2.1)), (17.6, 6.93, (2.2, 3.1)), None,
             (4.35, 8.1, 1.5), (7.8, 12.6, (2.6, 1.3)), (10.2, 11.2, (1.3, 2.6)), (7.8, 5.6, (2.8, 2.6))]
    belly = arc(x + 12 * k, y + 14.2 * k, 8.6 * k, -32, 190)
    return Icon(
        body([(x + p[0] * k, y + p[1] * k, tuple(k * b for b in p[2]) if isinstance(p[2], tuple) else k * p[2])
              if p else belly for p in shape],
             white=[(12.3, 4.6, 1), (13.9, 6, 1), arc(12, 9.5, 3.5, -12, 165), (12.6, 10, 2.4)]),
        line((3.4, 15.8), (20.6, 22)), line((3.4, 22), (20.6, 15.8)),
    )
