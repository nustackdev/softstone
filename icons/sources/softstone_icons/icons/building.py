"""A tall block on flat feet, four windows and a door that is open to the ground."""
from softstone_icons.parts import *

LUCIDE = 'building'
CATEGORY = 'things'
TAGS = 'office, company, tower, city'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.8, 1.3, 20.2, 22.7, 5, 5, 1.6, 1.6)),
        [dot(x, y) for x in (9, 15) for y in (7, 11.8)],
        line((9.6, 22.7), (9.6, 17.2, 1.8), (14.4, 17.2, 1.8), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
