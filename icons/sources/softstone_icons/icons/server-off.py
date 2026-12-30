"""Off: both units lean on the slash with their lower side, the white runs along its upper side only. The corner of the
lower unit that would lie loose behind it is left out. The lights are bars, one in each unit: a single dot is a sun."""
from softstone_icons.parts import *

LUCIDE = 'server-off'
CATEGORY = 'code'
TAGS = 'down, offline, host, disconnected'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 11, 3.6, 3.6, 2.4, 2.4)),
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        line((5.4, 17.75), (9, 17.75)), line((15.4, 6.25), (19, 6.25)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear([(12, 12), (24, 12), (24, 24)]), clear(box(17.4, 18.8, 24, 24, 0)),
        clear(box(0, 0, 5.2, 6.6, 0)), clear(box(4, 0, 7.4, 4, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
