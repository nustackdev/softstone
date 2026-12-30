"""One box above two, on a bent line."""
from softstone_icons.parts import *

LUCIDE = 'network'
CATEGORY = 'code'
TAGS = 'tree, topology, hierarchy, lan'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.2, 16), (5.2, 12, 2.6), (18.8, 12, 2.6), (18.8, 16)),
        line((12, 8), (12, 12)),
        body(box(8.3, 1.5, 15.7, 8.9, 2)),
        body(box(1.5, 15.1, 8.9, 22.5, 2, 2, 2, 3)),
        body(box(15.1, 15.1, 22.5, 22.5, 2, 2, 3, 2)),
    )
