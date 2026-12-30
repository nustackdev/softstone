"""The cloud of cloud-rain and a bolt that comes out of it."""
from softstone_icons.parts import *

LUCIDE = 'cloud-lightning'
CATEGORY = 'things'
TAGS = 'thunder, storm, weather, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = .88, 1.44, -2.5        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.2, .6)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(lobes),
        opening(box(13, 12.8, 17.2, 16, 0)),
        over(line((13.4, 10.2), (9.4, 16.4, .8), (14.8, 16.4, .8), (10.8, 22.6))),
    )
