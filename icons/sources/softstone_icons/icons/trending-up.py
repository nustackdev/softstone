"""A zigzag that climbs, dips and ends in an arrow. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'trending-up'
CATEGORY = 'arrows'
TAGS = 'growth, rise, increase, progress'
STATUS = 'approved'


def draw():
    way = line((2.2, 18.8), (8.6, 10.4, 1), (13.2, 15.6, 1), (21, 7.6), heavy=2.4)
    return Icon(way, line((13.6, 6.8), (21.6, 6.8, 2.5), (21.6, 14.8), heavy=2.4), sign=True)
