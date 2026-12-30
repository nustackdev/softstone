"""A head with two feelers, a round back and three legs on each side. Filled, the line of the
back is a slot that ends inside."""
from softstone_icons.parts import *

LUCIDE = 'bug'
CATEGORY = 'code'
TAGS = 'insect, error, debug, issue, defect'
STATUS = 'approved'


def pair(*points):
    """a line and its mirror image"""
    return [line(*points), line(*[(24 - x, *rest) for x, *rest in points])]


def draw():
    return Icon(
        pair((7.6, 1.6), (9.8, 4.3)),
        pair((2.5, 5.8), (2.5, 10.5, 3.2), (7, 10.5)),
        pair((1.2, 14.9), (7, 14.9)),
        pair((2.5, 22.6), (2.5, 19.1, 2.8), (7, 19.1)),
        body(box(8, 3.2, 16, 10, (4.4, 4), (4, 4.4), 0, 0)),
        body(box(5.8, 8.25, 18.2, 22.5, 3, 3, (7, 6.2), (6.2, 7))),
        line((12, 12.6), (12, 21.6), filled=((12, 12.75), (12, 19.5)), heavy=3),
    )
