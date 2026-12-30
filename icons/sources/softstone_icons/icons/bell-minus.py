"""The minus stands at the height of the rim; only the right foot makes room for it, the clapper stays whole."""
from softstone_icons.parts import *

LUCIDE = 'bell-minus'
CATEGORY = 'people'
TAGS = 'fewer notifications, unsubscribe'
STATUS = 'approved'


def draw():
    return Icon(
        bell(clapper=False), clear(box(14.9, 14.5, 25, 25, 2, 0, 0, 0)), body(box(9, 16, 15, 22.3, .3, .3, 3, 3)),
        line((16.5, 17.5), (22.6, 17.5), ink=True, heavy=2.8),
    )
