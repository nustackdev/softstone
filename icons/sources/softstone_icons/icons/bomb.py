"""A true round body with a short neck, and a fuse that bends away."""
from softstone_icons.parts import *

LUCIDE = 'bomb'
CATEGORY = 'life'
TAGS = 'explosive, danger, boom, error'
STATUS = 'approved'
CURVE = 'a round ball with a neck, with our curve it is a fruit or a purse'


def draw():
    x, y = 9.9, 14.1
    ball = wheel(x, y, 8.9)
    return Icon(
        body(turn(box(x - 3.6, y - 12.9, x + 3.6, y - 4, 1.6, 1.6, 0, 0), 45, x, y)),
        clear(ball), body(ball),
        line((18.3, 5.7), (20.4, 3.6, 1.6), (22.9, 3.6), ink=True),
    )
