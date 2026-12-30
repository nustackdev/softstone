"""A true ring and an arrow to the upper right."""
from softstone_icons.parts import *

LUCIDE = 'mars'
CATEGORY = 'people'
TAGS = 'male, man, gender, sex'
STATUS = 'approved'
CURVE = 'the known sign has a circle, with our curve the ring is a tile'
ALLOWED = {'thick': 'the shaft and both lines of the head meet in one corner'}


def draw():
    return Icon(
        line(*wheel(9.2, 14.8, 7.2), closed=True),
        line((14.3, 9.7), (20.6, 3.4)),
        line((14, 2.4), (21.6, 2.4, 2.2), (21.6, 10)),
        sign=True)
