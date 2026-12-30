"""The cloud of cloud-rain and in front of it the two arrows of refresh-cw, small and
the other way round, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'cloud-sync'
CATEGORY = 'things'
TAGS = 'synchronise, refresh, update, storage'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    x, y, r = 13, 17, 4.8        # the arrows of refresh-cw, small
    u, v = x - r, y - r * (math.sqrt(2) - 1)
    half = [line(arc(x, y, r, -18, -135), (u + .3, v - .3), ink=True),
            line((u, v - 4), (u, v, .8), (u + 4, v), ink=True)]
    return Icon(
        body(lobes),
        clear(box(u - 2.6, y - r - 2.75, x + r + 2.6, 27, 2, 7.4, 0, 0)),
        half, [line(*turn(p.points, 180, x, y), ink=True) for p in half],
    )
