"""A tent beside a fir, and the sun."""
from softstone_icons.parts import *

LUCIDE = 'tent-tree'
CATEGORY = 'things'
TAGS = 'camping, campsite, outdoors, nature'
STATUS = 'approved'
ALLOWED = {'white': 'the fir ends narrow in its point'}


def draw():
    return Icon(
        line((17.8, 15), (17.8, 22.8), ink=True),
        body(mirror([(12.2, 16.8, 2), (17.8, .2, 4)], 17.8)),
        dot(4.4, 4.4, 2.7),
        over(body([(7.8, 7.6, 2.8), (15, 22.8, 2.2), (.6, 22.8, 2.2)])),
        line((7.8, 16.6), (7.8, 21.8)),
    )
