"""The cloud of cloud, smaller, and the whole small sun of sun-moon above it, with five rays."""
from softstone_icons.parts import *

LUCIDE = 'cloud-sun'
CATEGORY = 'things'
TAGS = 'weather, partly cloudy, forecast, mild'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .68, .32, 9.26        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1, .5)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(round_form(14.5, 9.4, 3.5)),
        body(lobes),
        [line(*turn([(14.5, 1), (14.5, 4.1)], 90 * k, 14.5, 9.4)) for k in (0, 1)],
        [line(*turn([(14.5, .6), (14.5, 3.7)], 45 * k, 14.5, 9.4)) for k in (-1, 1, 3)],
    )
