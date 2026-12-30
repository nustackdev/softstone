"""The cloud of cloud, and a second one that looks out behind it."""
from softstone_icons.parts import *

LUCIDE = 'cloudy'
CATEGORY = 'things'
TAGS = 'overcast, weather, grey, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def cloud(k, x, y):
    """the cloud of cloud at the size k, from x, y"""
    return [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (1.1, .5)),
            arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]


def draw():
    return Icon(
        body(cloud(.74, 5.9, 1.2)), clear([(12.6, 10.2), (5.5, 4.6), (3, 8), (5, 12)]),
        over(body(cloud(.8, .2, 6.3))),
    )
