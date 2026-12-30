"""The cloud of cloud-rain and three drops that fall aslant."""
from softstone_icons.parts import *

LUCIDE = 'cloud-rain-wind'
CATEGORY = 'things'
TAGS = 'storm, downpour, weather, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        line((7.8, 17.4), (5.8, 21.4)),
        line((13, 17.4), (10.3, 22.8)),
        line((18.2, 17.4), (16.2, 21.4)),
    )
