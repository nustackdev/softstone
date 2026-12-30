"""A tablet and a phone in front of it, on one ground."""
from softstone_icons.parts import *

LUCIDE = 'tablet-smartphone'
CATEGORY = 'media'
TAGS = 'devices, responsive, mobile, screen'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(6, 1.5, 22.5, 22.5, 3.4, 3.4, 5.4, 5.4)),
        over(body(box(1.5, 8, 11.5, 22.5, 2.4, 2.4, 3.4, 3.4))),
        line((5, 18), (8, 18)),
    )
