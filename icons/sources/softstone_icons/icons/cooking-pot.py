"""A deep pot with a wide rim, its lid lifted at a slant."""
from softstone_icons.parts import *

LUCIDE = 'cooking-pot'
CATEGORY = 'life'
TAGS = 'kitchen, cook, stew, stove, recipe'
STATUS = 'approved'


def draw():
    def lid(points):
        return turn(points, -10, 12, 7)
    return Icon(
        body(box(3.6, 11.4, 20.4, 22.7, .3, .3, 5, 5)),
        line((1.2, 12.4), (22.8, 12.4), ink=True),
        body(lid(box(8.4, 1.4, 15.6, 7.4, 2.6, 2.6, .3, .3))),
        line(*lid([(3.2, 6.9), (20.8, 6.9)]), ink=True),
    )
