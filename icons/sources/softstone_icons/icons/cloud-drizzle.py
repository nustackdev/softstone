"""The cloud of cloud-rain and five short drops in two rows."""
from softstone_icons.parts import *

LUCIDE = 'cloud-drizzle'
CATEGORY = 'things'
TAGS = 'light rain, weather, wet, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        [line((x, 17.3), (x, 20.6)) for x in (5, 12, 19)],
        [line((x, 19.7), (x, 23)) for x in (8.5, 15.5)],
    )
