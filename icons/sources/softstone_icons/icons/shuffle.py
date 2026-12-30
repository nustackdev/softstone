"""Two ways that cross, one on top. All of it is 2.4 when filled, or the crossing clots."""
from softstone_icons.parts import *

LUCIDE = 'shuffle'
CATEGORY = 'arrows'
TAGS = 'random, mix, any order, play'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.8, 18), (7, 18, 3), (13.6, 6, 3), (20.6, 6), heavy=2.4),
        line((1.8, 6), (6.1, 6, 1.8), (7.8, 9.07), heavy=2.4),
        line((12.8, 14.93), (14.5, 18, 1.8), (20.6, 18), heavy=2.4),
        [line((17.2, y - 4), (21.2, y, 2.4), (17.2, y + 4), heavy=2.4) for y in (6, 18)],
        sign=True,
    )
