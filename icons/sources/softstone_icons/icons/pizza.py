"""A slice with its crust at the upper left and three round toppings."""
from softstone_icons.parts import *

LUCIDE = 'pizza'
CATEGORY = 'life'
TAGS = 'food, slice, lunch, italian'
STATUS = 'approved'


def laid(points):
    """drawn with the point down, then laid to the lower right"""
    return turn(move(points, 12.2, 12.2), -45, 12.2, 12.2)


def draw():
    return Icon(
        body(laid([(-10.8, -5.8, 2.4), (0, -10.8, (8, 8)), (10.8, -5.8, 2.4), (0, 15.2, 2.6)])),
        line(*laid([(-8.4, -1.8), (0, -5.8, (7, 7)), (8.4, -1.8)])),
        [dot(*laid([p])[0], 1.3) for p in ((-2.2, .1), (2.2, .1), (0, 4.55))],
    )
