"""A small droplet in front of a large one."""
from softstone_icons.parts import *

LUCIDE = 'droplets'
CATEGORY = 'things'
TAGS = 'humidity, water, rain, liquid, moisture'
STATUS = 'approved'


def drop(x, y, size):
    """the form of droplet at this size, its tip at (x, y)"""
    shape = mirror([(6.7, 23, (5.3, 5.1)), (2.1, 14, (4.9, 8.2)), (12, -.1, 3.4)])
    return body([(x + (a - 12) * size, y + (b - 1) * size, tuple(size * r for r in bend) if isinstance(bend, tuple)
                  else size * bend) for a, b, bend in shape])


def draw():
    return Icon(drop(14.6, 3, .9), over(drop(6.4, 1.2, .55)))
