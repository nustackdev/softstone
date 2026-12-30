"""A box from the front: a lid that leans back, and a tape down its middle."""
from softstone_icons.parts import *

LUCIDE = 'package-2'
CATEGORY = 'code'
TAGS = 'parcel, box, delivery, shipping, stock'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.5, 22.5, 5.6), (1.5, 9, 1.8), (4.9, 1.5, 2.4)])),
        line((1.5, 9.2), (22.5, 9.2)),
        line((12, 2.5), (12, 9.2)),
    )
