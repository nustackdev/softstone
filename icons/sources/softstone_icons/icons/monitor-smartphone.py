"""A monitor and a phone in front of it, on one ground."""
from softstone_icons.parts import *

LUCIDE = 'monitor-smartphone'
CATEGORY = 'media'
TAGS = 'screen, devices, responsive, mobile, desktop'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 19.5, 16, FIRM)), line((8, 15), (8, 21.5), ink=True), line((4.5, 21.5), (11, 21.5)),
        over(body(box(14, 9, 22.5, 22.5, 2.2, 2.2, 3, 3))),
    )
