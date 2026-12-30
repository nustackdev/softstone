"""A box from the front: two flaps out to the sides, the open rim behind and a label."""
from softstone_icons.parts import *

LUCIDE = 'package-open'
CATEGORY = 'code'
TAGS = 'unbox, parcel, delivery, unpack, release'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4, 10, 20, 22.5, .6, .6, 4.4, 4.4)),
        line((5, 11), (1.9, 5.4)), line((19, 11), (22.1, 5.4)),
        line((5, 11), (7.8, 3.8, 1.2), (16.2, 3.8, 1.2), (19, 11)),
        line((9.4, 15.75), (14.6, 15.75)),
    )
