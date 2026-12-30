"""The arrow head of navigation, straight up."""
from softstone_icons.parts import *

LUCIDE = 'navigation-2'
CATEGORY = 'things'
TAGS = 'direction, north, heading, gps, compass'
STATUS = 'approved'


def draw():
    shape = [(12, -1.2, 3), (22.4, 24.2, 3), (12, 18.4, 1.4), (1.6, 24.2, 3)]
    white = blunt(blunt(grow(shape, -LINE), 3, .6, .7), 1, .6, .7)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.6, 2.4)
    return Icon(body(shape, white=white))
