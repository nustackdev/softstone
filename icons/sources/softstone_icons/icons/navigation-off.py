"""Off: the arrow head of navigation, struck through. Its notch is flatter, so both barbs stay whole."""
from softstone_icons.parts import *

LUCIDE = 'navigation-off'
CATEGORY = 'things'
TAGS = 'no direction, gps off, no location'
STATUS = 'approved'


def draw():
    shape = [(24, 0, 3), (14.4, 24, 3), (8.7, 15.3, 1.4), (0, 9.6, 3)]
    white = grow(shape, -LINE)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.2, 2)
    return Icon(
        body(shape, white=white),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
