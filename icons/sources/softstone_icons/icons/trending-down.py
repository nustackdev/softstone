"""The zigzag of trending-up, the other way. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'trending-down'
CATEGORY = 'arrows'
TAGS = 'loss, decline, decrease, fall'
STATUS = 'approved'


def draw():
    way = line((2.2, 5.2), (8.6, 13.6, 1), (13.2, 8.4, 1), (21, 16.4), heavy=2.4)
    return Icon(way, line((21.6, 9.2), (21.6, 17.2, 2.5), (13.6, 17.2), heavy=2.4), sign=True)
