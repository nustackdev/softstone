"""A dish that looks to the upper right, its feed, and two waves, each one bend."""
from softstone_icons.parts import *

LUCIDE = 'satellite-dish'
CATEGORY = 'code'
TAGS = 'antenna, receiver, broadcast, signal, space'
STATUS = 'approved'


def draw():
    dish = [(1.5, 4.8), (19.2, 22.5), (1.5, 22.5, 13)]
    white = blunt(blunt(grow(dish, -LINE), 1, 1, .8), 0, 1, .8)
    return Icon(
        body(blunt(blunt(dish, 1, 2.2, 1.4), 0, 2.2, 1.4), white=white),
        line((9, 15), (12.6, 11.4)),
        line((11.4, 6.8), (17.2, 6.8, 5), (17.2, 12.6), heavy=2.4),
        line((11.4, 2.5), (21.5, 2.5, 9), (21.5, 12.6), heavy=2.4,
             filled=((11.4, 2.7), (21.3, 2.7, 9), (21.3, 12.6))),
    )
