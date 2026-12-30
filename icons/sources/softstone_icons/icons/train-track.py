"""Two rails on the diagonal and four sleepers."""
from softstone_icons.parts import *

LUCIDE = 'train-track'
CATEGORY = 'things'
TAGS = 'railway, rails, tracks, route'
STATUS = 'approved'


def draw():
    def slant(points):
        return turn(move(points, 12, 12), 45)
    return Icon(
        [line(*slant([(x, -10.8), (x, 10.8)]), heavy=2.4) for x in (-3.6, 3.6)],
        [line(*slant([(-6.4, y), (6.4, y)]), heavy=2.4) for y in (-8.4, -2.8, 2.8, 8.4)], sign=True,
    )
