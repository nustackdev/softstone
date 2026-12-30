"""A true round belly, a tall tongue and a small one at its left. Both flanks leave the round straight on."""
from softstone_icons.parts import *

LUCIDE = 'flame'
CATEGORY = 'things'
TAGS = 'fire, hot, trending, streak'
STATUS = 'approved'
CURVE = 'the round belly makes it a flame, with our curve it is a bag'


def draw():
    belly = arc(12, 14.2, 8.6, -32, 190)
    return Icon(body([
        (11.8, .8, 1.2), (14, 4.3, (2.4, 2.1)), (17.6, 6.93, (2.2, 3.1)), belly,
        (4.35, 8.1, 1.5), (7.8, 12.6, (2.6, 1.3)), (10.2, 11.2, (1.3, 2.6)), (7.8, 5.6, (2.8, 2.6))]))
