"""A cup with two handles on a stem and a foot."""
from softstone_icons.parts import *

LUCIDE = 'trophy'
CATEGORY = 'things'
TAGS = 'cup, winner, award, best'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(6, 1.5, 18, 15, 2, 2, (8, 6), (6, 8))),
        line((6.6, 4.8), (2.4, 4.8, 1.8), (2.4, 10.6, 3.6), (7.4, 10.6), ink=True),
        line((17.4, 4.8), (21.6, 4.8, 1.8), (21.6, 10.6, 3.6), (16.6, 10.6), ink=True),
        line((12, 14), (12, 21.6), ink=True),
        line((6.5, 21.6), (17.5, 21.6)),
    )
