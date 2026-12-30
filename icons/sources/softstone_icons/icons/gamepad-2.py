"""A low, wide pad with two round grips that lean outward, a cross and two buttons."""
from softstone_icons.parts import *

LUCIDE = 'gamepad-2'
CATEGORY = 'life'
TAGS = 'game, controller, play, console, joystick'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(9.6, 15.4, 2.4), (6.6, 20.6, (3, 3)), (.8, 20.6, (2.8, 6.4)), (2.1, 3.8, (6.4, 5.6))])),
        plus_mark(7.8, 9.9, 2.5),
        dot(13.4, 10.8, 1.15), dot(16.7, 8.5, 1.15),
    )
