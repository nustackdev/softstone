"""A coil of half circles, each one smaller than the one before."""
from softstone_icons.parts import *

LUCIDE = 'shell'
CATEGORY = 'things'
TAGS = 'spiral, snail, sea, beach, ocean'
STATUS = 'approved'
CURVE = 'a coil turns all the way, with our curve it is a maze'


def draw():
    return Icon(
        body([(1.5, 2, 1.8), (5.6, 2, 1.6), (7.6, 4.4, 1), arc(12.3, 12.3, 10.5, -106, 90),
              arc(12.3, 12, 10.8, 90, 180)]),
        line((6.9, 5), arc(12.6, 12.4, 5.7, 180, 0), arc(14.5, 12.4, 3.8, 0, -180), arc(12.6, 12.4, 1.9, 180, 20),
             ink=False),
    )
