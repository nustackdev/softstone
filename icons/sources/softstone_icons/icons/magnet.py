"""A horseshoe open to the lower left, a line parts each tip from its arm."""
from softstone_icons.parts import *

LUCIDE = 'magnet'
CATEGORY = 'things'
TAGS = 'attract, snap, pull, physics'
STATUS = 'approved'


def laid(points):
    """drawn standing around x = 0, then laid to the upper right"""
    return turn(move(points, 12, 12), 45)


def draw():
    arch = [(-8.4, 7.6, 1.3), (-8.4, -9.6, (8, 7.8)), (8.4, -9.6, (7.8, 8)), (8.4, 7.6, 1.3), (2.6, 7.6, 1.3),
            (2.6, -4, (2.8, 2.6)), (-2.6, -4, (2.6, 2.8)), (-2.6, 7.6, 1.3)]
    return Icon(
        body(laid(arch)), line(*laid([(-8.3, 2.8), (-2.6, 2.8)])), line(*laid([(2.6, 2.8), (8.3, 2.8)])),
    )
