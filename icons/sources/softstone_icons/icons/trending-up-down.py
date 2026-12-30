"""The zigzag of trending-up, and a second arrow that leaves it downwards. All of it is 2.4 when filled."""
from softstone_icons.parts import *

LUCIDE = 'trending-up-down'
CATEGORY = 'arrows'
TAGS = 'volatile, change, compare, uncertain'
STATUS = 'approved'


def draw():
    return Icon(
        line((2, 14.6), (7.8, 8.2, 1), (12.2, 12.8, 1), (20.8, 3.6), heavy=2.4),
        line((15.8, 2.8), (21.4, 2.8, 2.4), (21.4, 8.4), heavy=2.4),
        line((15.2, 15), (20.7, 20.5), heavy=2.4), line((21.4, 15.6), (21.4, 21.2, 2.4), (15.8, 21.2), heavy=2.4),
        sign=True,
    )
