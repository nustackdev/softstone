"""A round body and a needle that points to the upper right."""
from softstone_icons.parts import *

LUCIDE = 'compass'
CATEGORY = 'things'
TAGS = 'direction, navigate, explore, safari'
STATUS = 'approved'


def draw():
    return Icon(circle(), hole([(17.6, 6.4, 1.5), (14.6, 14.6, 1.6), (6.4, 17.6, 1.5), (9.4, 9.4, 1.6)]))
