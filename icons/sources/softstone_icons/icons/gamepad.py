"""A low, flat pad with a cross and two buttons."""
from softstone_icons.parts import *

LUCIDE = 'gamepad'
CATEGORY = 'life'
TAGS = 'game, controller, play, console, retro'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.2, 5, 22.8, 19, 3.4, 3.4, 4.6, 4.6)),
        plus_mark(7.9, 12, 2.9),
        dot(14.4, 13.8), dot(17.8, 10.2),
    )
