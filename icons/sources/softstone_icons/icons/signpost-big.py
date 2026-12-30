"""A thick post on a foot, with a board on each side that points away from it."""
from softstone_icons.parts import *

LUCIDE = 'signpost-big'
CATEGORY = 'things'
TAGS = 'direction, crossroads, choice, guide, fork'
STATUS = 'approved'


def draw():
    left = [(.6, 8.6, 1.8), (4, 4.4, 1.8), (10, 4.4, .3), (10, 12.8, .3), (4, 12.8, 1.8)]
    return Icon(
        body(left), body([(24 - x, y, r) for x, y, r in left[::-1]]),
        over(body(box(9.2, 1.2, 14.8, 22.8, 2.4, 2.4, .3, .3)), gap=1.6),
        line((5.6, 21.8), (18.4, 21.8), ink=True),
    )
