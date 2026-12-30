"""A broad arrow head with a deep notch, to the upper right. send is slim and has a fold."""
from softstone_icons.parts import *

LUCIDE = 'navigation'
CATEGORY = 'things'
TAGS = 'direction, gps, locate, north'
STATUS = 'approved'


def draw():
    shape = [(24, 0, 3), (17, 23.8, 3), (11.8, 12.2, 1.4), (.2, 7, 3)]
    white = grow(shape, -LINE)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.6, 2.4)
    return Icon(body(shape, white=white))
