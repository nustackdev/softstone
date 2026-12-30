"""Two unequal peaks on one flat foot."""
from softstone_icons.parts import *

LUCIDE = 'mountain'
CATEGORY = 'things'
TAGS = 'peak, hike, landscape, summit'
STATUS = 'approved'


def draw():
    return Icon(body([(.2, 21.8, 4), (8.3, .8, 2.6), (12.8, 10.4, 1.2), (16.2, 6.6, 2.4), (24, 21.8, 4)]))
