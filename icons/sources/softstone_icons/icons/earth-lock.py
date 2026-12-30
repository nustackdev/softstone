"""The earth with the lock of message-square-lock over its lower right corner. Two lands are left."""
from softstone_icons.parts import *

LUCIDE = 'earth-lock'
CATEGORY = 'things'
TAGS = 'private network, secure world, vpn, global security'
STATUS = 'approved'
CURVE = 'the earth is a ball, with our curve it is a window or a screen'


def draw():
    return Icon(
        body(wheel(12, 12, 10.5)),
        line((8, 2.4), (8, 7.2, 3), (15.4, 7.2, 3), (15.4, 11.4)),
        line((1.6, 11.6), (7, 11.6, 2.4), (7, 16.6, 2.4), (12.2, 16.6)),
        clear(box(11.5, 10.7, 27, 27, 1.2, 0, 0, 0)),
        body(box(13.4, 16.3, 22.6, 22.6, 1.6, 1.6, 2.4, 2.4)),
        line((15.7, 16.8), (15.7, 13.2, (2.4, 2.2)), (20.3, 13.2, (2.2, 2.4)), (20.3, 16.8), ink=True),
    )
