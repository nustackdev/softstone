"""The cloud of cloud-rain, two drops and three balls of ice."""
from softstone_icons.parts import *

LUCIDE = 'cloud-hail'
CATEGORY = 'things'
TAGS = 'ice, storm, weather, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        [line((x, 17.3), (x, 21.2)) for x in (8, 16)],
        [dot(x, y, 1.5) for x, y in ((4, 19.4), (12, 21.4), (20, 19.4))],
    )
