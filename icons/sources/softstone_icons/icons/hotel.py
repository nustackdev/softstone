"""A tall block with a bed over the open door."""
from softstone_icons.parts import *

LUCIDE = 'hotel'
CATEGORY = 'things'
TAGS = 'accommodation, bed, stay, travel, room'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 1.3, 21, 22.7, 4, 4, 1.6, 1.6)),
        line((7.6, 4.9), (7.6, 13.6)), line((7.6, 11.3), (16.4, 11.3)),
        line((16.4, 10.3), (16.4, 13.6)), dot(11.8, 6.9),
        line((9.6, 22.7), (9.6, 17.4, 1.6), (14.4, 17.4, 1.6), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
