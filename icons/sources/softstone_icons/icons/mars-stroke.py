"""The sign of mars with a stroke across its arrow."""
from softstone_icons.parts import *

LUCIDE = 'mars-stroke'
CATEGORY = 'people'
TAGS = 'transgender, gender, male, sex'
STATUS = 'approved'
CURVE = 'the known sign has a circle, with our curve the ring is a tile'
ALLOWED = {'thick': 'the shaft and both lines of the head meet in one corner'}


def draw():
    return Icon(
        line(*wheel(8.4, 15.6, 6.4), closed=True),
        line((12.9, 11.1), (20.6, 3.4)),
        line((15.2, 2.4), (21.6, 2.4, 2.2), (21.6, 8.8)),
        line((13.1, 5.5), (18.5, 10.9)),
        sign=True)
