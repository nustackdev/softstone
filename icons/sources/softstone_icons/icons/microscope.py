"""A stepped tube that leans over its stage, and an arm that swings from it down to the foot."""
from softstone_icons.parts import *

LUCIDE = 'microscope'
CATEGORY = 'things'
TAGS = 'science, research, lab, biology'
STATUS = 'approved'


def laid(points):
    """drawn standing around x = 0, then leant to the right"""
    return turn(move(points, 10, 9.2), 30, 10, 9.2)


def draw():
    return Icon(
        line((12, 10.4), (20.4, 10.4, (6.4, 5.6)), (20.4, 21.8, (5.6, 6)), (13, 21.8)),
        line((1.6, 21.8), (22.4, 21.8)),
        line((2, 17.8), (10, 17.8)),
        body(laid(box(-2.8, -8.2, 2.8, -1.4, 1.6, 1.6, .3, .3))),
        body(laid(box(-3.8, -3.4, 3.8, 5, 1.2, 1.2, 2.4, 2.4))),
        line(*laid([(0, 4.2), (0, 6.2)]), ink=True, heavy=2.8),
    )
