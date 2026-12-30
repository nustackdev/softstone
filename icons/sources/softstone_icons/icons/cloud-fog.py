"""The cloud of cloud-rain on two layers of fog."""
from softstone_icons.parts import *

LUCIDE = 'cloud-fog'
CATEGORY = 'things'
TAGS = 'mist, weather, grey, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        line((3, 18.3), (17, 18.3)),
        line((7, 22), (21, 22)),
    )
