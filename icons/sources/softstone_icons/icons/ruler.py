"""A long bar from corner to corner with three ticks on its upper edge. Filled, the ticks are thin, long and short, so
they read as marks and not as windows."""
from softstone_icons.parts import *

LUCIDE = 'ruler'
CATEGORY = 'things'
TAGS = 'measure, size, length, scale'
STATUS = 'approved'


def laid(points):
    """drawn lying around the middle, then laid from the upper left to the lower right"""
    return turn(points, 45)


def draw():
    return Icon(
        body(laid(box(.7, 7.2, 23.3, 17, 3, 3, 3, 3))),
        [line(*laid([(x, 8.2), (x, 11.8)]), filled=laid([(x, 8.7), (x, 8.7 + long)]), heavy=1.5)
         for x, long in ((6.4, 6), (12, 3.4), (17.6, 6))],
    )
