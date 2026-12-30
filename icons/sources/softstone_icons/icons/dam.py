"""A wall from the side, the water high on one side and low on the other."""
from softstone_icons.parts import *

LUCIDE = 'dam'
CATEGORY = 'things'
TAGS = 'water, reservoir, hydropower, energy'
STATUS = 'approved'


def draw():
    return Icon(
        [line((12, y), (15.8, y + 2.6, 2.2), (19.6, y - 1, 2.2), (22.6, y + 1), ink=True) for y in (12.4, 18)],
        clear([(6.6, 1.3, 1.6), (12.2, 1.3, 1.8), (15, 22.7, 1.6), (6.6, 22.7, 1.6)]),
        body([(6.6, 1.3, 1.6), (12.2, 1.3, 1.8), (15, 22.7, 1.6), (6.6, 22.7, 1.6)]),
        [line((1.2, y), (7.6, y), ink=True) for y in (5, 10, 15)],
    )
