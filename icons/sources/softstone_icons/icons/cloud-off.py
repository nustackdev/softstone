"""Off: the cloud, a little smaller, so the slash stands out at both ends. As in lucide
the lower half leans on the slash."""
from softstone_icons.parts import *

LUCIDE = 'cloud-off'
CATEGORY = 'code'
TAGS = 'offline, no sync, disconnected, not saved'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .9, 1.3, -.1        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.3, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear([(4, 0), (8.6, 0), (8.6, 6), (8, 6)]), clear(box(18.2, 14.6, 25, 17.6, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
