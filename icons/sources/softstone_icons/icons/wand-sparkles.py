"""A wand from corner to corner with a band before its tip, and two sparks."""
from softstone_icons.parts import *

LUCIDE = 'wand-sparkles'
CATEGORY = 'things'
TAGS = 'magic, ai, generate, auto'
STATUS = 'approved'


def laid(points):
    """drawn standing around x = 0, then laid to the upper right"""
    return turn(move(points, 12, 12), 45)


def draw():
    return Icon(
        body(laid([(-2.8, -13.6, 2), (2.8, -13.6, 2), (2.8, 13.6, 2), (-2.8, 13.6, 2)])),
        line(*laid([(-2.8, -6.8), (2.8, -6.8)])),
        plus_mark(5.4, 5.8, 3.2), plus_mark(18.6, 18.2, 3.2),
    )
