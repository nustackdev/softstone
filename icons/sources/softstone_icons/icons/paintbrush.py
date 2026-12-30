"""A wide brush: a handle, a band and bristles, to the lower left."""
from softstone_icons.parts import *

LUCIDE = 'paintbrush'
CATEGORY = 'things'
TAGS = 'paint, draw, decorate, style'
STATUS = 'approved'


def laid(points):
    """drawn standing around x = 0, then laid to the upper right"""
    return turn(move(points, 12, 12), 45)


def draw():
    return Icon(
        body(laid([(-2.8, -13.8, 2.6), (2.8, -13.8, 2.6), (2.8, -4, 1.6), (6.6, -4, 2.4), (6.6, 9.6, 5),
                   (-6.6, 9.6, 1.6), (-6.6, -4, 2.4), (-2.8, -4, 1.6)])),
        line(*laid([(-6.6, 2), (6.6, 2)])),
    )
