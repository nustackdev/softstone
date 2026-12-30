"""The cloud of cloud-rain and five round flakes in two rows."""
from softstone_icons.parts import *

LUCIDE = 'cloud-snow'
CATEGORY = 'things'
TAGS = 'winter, weather, cold, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        [dot(x, 18.6, 1.35) for x in (5, 12, 19)],
        [dot(x, 21.6, 1.35) for x in (8.5, 15.5)],
    )
