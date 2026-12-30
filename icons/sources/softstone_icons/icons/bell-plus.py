"""The plus stands where `bell-minus` has its minus; only the right foot makes room for it."""
from softstone_icons.parts import *

LUCIDE = 'bell-plus'
CATEGORY = 'people'
TAGS = 'add reminder, subscribe, new alert'
STATUS = 'approved'


def draw():
    return Icon(
        bell(clapper=False), clear(box(14.9, 12.7, 25, 25, 2, 0, 0, 0)), body(box(9, 16, 15, 22.3, .3, .3, 3, 3)),
        [line(*p.points, ink=True, heavy=2.4) for p in plus_mark(19.8, 17.5, 3.1)],
    )
