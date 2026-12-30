"""A thick root to the lower left with two notches, and two leaves."""
from softstone_icons.parts import *

LUCIDE = 'carrot'
CATEGORY = 'life'
TAGS = 'vegetable, food, healthy, rabbit'
STATUS = 'approved'


def draw():
    up = [(14, 8.6, .6), (11.8, 4, (2.6, 2)), (15, .6, 1.4), (18.2, 4, (2, 2.6)), (16.4, 8.6, .6)]
    leaves = dot(15, 4), dot(20, 9)     # solid in both states: too small for a white inside
    leaves[0].points = up
    leaves[1].points = [(24 - y, 24 - x, b[::-1] if isinstance(b, tuple) else b) for x, y, b in reversed(up)]
    return Icon(
        body([(1.2, 22.8, 1.8), (5.6, 7.4, (7, 5)), (16.6, 7.4, 4), (16.6, 18.4, (5, 7))]),
        line((4.4, 11), (8, 14.6)), line((15.4, 15.6), (12.8, 13)),
        leaves,
    )
