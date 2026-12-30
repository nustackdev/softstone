"""A round body and one half of a smaller one in it. Filled, that half is white."""
from softstone_icons.parts import *

LUCIDE = 'contrast'
CATEGORY = 'layout'
TAGS = 'brightness, dark and light, display, theme'
STATUS = 'approved'


def draw():
    return Icon(circle(), hole([(11, 5.3, .8), (18.4, 5.3, (7, 6.7)), (18.4, 18.7, (6.7, 7)), (11, 18.7, .8)]))
