"""Three gusts, each ends in a curl."""
from softstone_icons.parts import *

LUCIDE = 'wind'
CATEGORY = 'things'
TAGS = 'air, breeze, weather, blow'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.6, 8), (13, 8, 2.8), (13, 2.2, 2.8), (8, 2.2, 2.2), (8, 4.8), heavy=2.4),
        line((1.6, 12.4), (21.7, 12.4, 3.4), (21.7, 5.4, 3.4), (16.8, 5.4, 2.4), (16.8, 8.4), heavy=2.4),
        line((1.6, 16.8), (16.6, 16.8, 2.4), (16.6, 21.7, 2.4), (11.6, 21.7, 2.2), (11.6, 19.7), heavy=2.4),
        sign=True,
    )
