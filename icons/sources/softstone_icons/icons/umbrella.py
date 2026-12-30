"""One dome on a stick with a hook."""
from softstone_icons.parts import *

LUCIDE = 'umbrella'
CATEGORY = 'life'
TAGS = 'rain, weather, insurance, protection, cover'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1, 14, 1.3), (3.2, 3, (8.6, 8.2))])),
        line((12, 1.4), (12, 4.6), ink=True),
        line((12, 13), (12, 21.6, 2.8), (17.4, 21.6, 2.8), (17.4, 18.2), ink=True),
    )
