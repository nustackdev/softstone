"""A tray that narrows upwards, with a dip in its front."""
from softstone_icons.parts import *

LUCIDE = 'inbox'
CATEGORY = 'people'
TAGS = 'mail, tray, messages, received'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.5, 21, 5), (1.5, 12.4, 2), (5.4, 3, 2.6)])),
        line((1.5, 13), (8, 13, 1), (9.8, 16.2, 1), (14.2, 16.2, 1), (16, 13, 1), (22.5, 13)),
    )
