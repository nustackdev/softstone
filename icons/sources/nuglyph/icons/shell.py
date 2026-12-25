"""A coiled shell with its lip at the upper left. The coil gets narrower to the middle."""
from nuglyph.parts import *

LUCIDE = 'shell'
CATEGORY = 'things'
TAGS = 'spiral, snail, sea, beach, ocean'
STATUS = 'draft'


def draw():
    return Icon(
        body([(1.2, 1.4, 2), (5.8, 1.4, 1.8), (7.8, 4, 1), (11, 2, (2, 5)), (22.8, 2, (6.8, 10.2)),
              (22.8, 22.8, (10.4, 10.8)), (1.2, 22.8, (10.8, 10.8))]),
        line((7.6, 4.6), (6.6, 10, 4), (6.6, 18, 5), (17.6, 18, 5), (17.6, 7.4, 4.6), (10.8, 7.4, 3), (10.8, 13.6, 2),
             (14, 13.6), ink=False),
    )
