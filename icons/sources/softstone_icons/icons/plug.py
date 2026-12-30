"""Two prongs, a round body and a cord."""
from softstone_icons.parts import *

LUCIDE = 'plug'
CATEGORY = 'code'
TAGS = 'power, electricity, connect, plugin, socket'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4.8, 7.5, 19.2, 17.4, 2.2, 2.2, 6, 6)),
        line((8.25, 1.5), (8.25, 8.5)), line((15.75, 1.5), (15.75, 8.5)),
        line((12, 16.4), (12, 22.8)),
    )
