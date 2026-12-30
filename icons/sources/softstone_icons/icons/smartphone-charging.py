"""The phone with the bolt of battery-charging."""
from softstone_icons.parts import *

LUCIDE = 'smartphone-charging'
CATEGORY = 'media'
TAGS = 'power, plugged in, mobile, battery'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4.5, 1.3, 19.5, 22.7, 3.2, 3.2, 5, 5)), line((13.1, 7.7), (9.3, 12, .8), (14.7, 12, .8), (10.9, 16.3)),
    )
