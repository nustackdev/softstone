"""A true ring on a cross."""
from softstone_icons.parts import *

LUCIDE = 'venus'
CATEGORY = 'people'
TAGS = 'female, woman, gender, sex'
STATUS = 'approved'
CURVE = 'the known sign has a circle, with our curve the ring is a tile'


def draw():
    return Icon(
        line(*wheel(12, 8.5, 6.5), closed=True),
        line((12, 14.8), (12, 23)),
        line((7.4, 19.2), (16.6, 19.2)),
        sign=True)
