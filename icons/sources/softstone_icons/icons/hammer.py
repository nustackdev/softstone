"""A long handle and a head with a flat face and a claw, to the upper right."""
from softstone_icons.parts import *

LUCIDE = 'hammer'
CATEGORY = 'things'
TAGS = 'build, tool, construct, repair'
STATUS = 'approved'


def laid(points):
    """drawn standing around x = 0, then laid to the upper right"""
    return turn(move(points, 11.4, 12.6), 45, 11.4, 12.6)


def draw():
    return Icon(
        body(laid([(-2.75, -4, .3), (2.75, -4, .3), (2.75, 13, 2.6), (-2.75, 13, 2.6)])),
        body(laid([(-9.4, -5.8, 1.6), (-3.6, -10, (3, 2.6)), (7.1, -10, 1.8), (7.1, -2.4, 1.8), (-4.8, -2.4, 1.8)])),
    )
