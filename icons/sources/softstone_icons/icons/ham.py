"""A joint with its bone to the upper right. The cut side shows the round end of the bone."""
from softstone_icons.parts import *

LUCIDE = 'ham'
CATEGORY = 'life'
TAGS = 'food, meat, pork, roast, dinner'
STATUS = 'approved'


def draw():
    def laid(points):
        return turn(points, 45, 12, 12)
    bone = dot(12, 5)       # solid in both states: too small for a white inside
    bone.points = laid([(10.4, 9.8), (10.4, 6.4, .8), (7.4, 6.4, (2, 2.4)), (7.4, 1.1, (2.8, 2)), (11, 1.1, (1.6, 1)),
                        (12, 2.7, .8), (13, 1.1, (1, 1.6)), (16.6, 1.1, (2, 2.8)), (16.6, 6.4, (2.4, 2)),
                        (13.6, 6.4, .8), (13.6, 9.8)])
    return Icon(
        bone,
        body(laid(mirror([(2.8, 21.4, (9.2, 5.6)), (4.2, 8, (6.8, 7.6))]))),
        line(*laid([(3.3, 15.2), (12, 11.7, (6, 6)), (20.7, 15.2)])),
        dot(*laid([(12, 16.6)])[0], 1.15),
    )
