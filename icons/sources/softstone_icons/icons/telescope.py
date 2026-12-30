"""A tube that widens to its lens, tilted up on two legs."""
from softstone_icons.parts import *

LUCIDE = 'telescope'
CATEGORY = 'things'
TAGS = 'explore, discover, look far, astronomy'
STATUS = 'approved'


def tilted(points):
    """drawn level, then tipped up to the right"""
    return turn(points, -15, 11.6, 9.8)


def draw():
    return Icon(
        body(tilted([(1.5, 6.2, 1.6), (15, 5.1, .6), (15, 3.2, 1.4), (22, 3.2, 1.8), (22, 15.1, 1.8), (15, 15.1, 1.4),
                     (15, 13.1, .6), (1.5, 11.9, 1.6)])),
        line(*tilted([(16, 4), (16, 14)]), filled=tilted([(15.6, 6.4), (15.6, 11.6)])),
        line((6.2, 22.6), (11.4, 13.4, 1.2), (16.6, 22.6)),
    )
