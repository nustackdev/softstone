"""Off: `egg` under the slash."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'egg-off'
CATEGORY = 'life'
TAGS = 'egg free, vegan, allergy, no eggs'
STATUS = 'approved'
CURVE = 'an egg has no sides, with our curve it is a weight'


def draw():
    return Icon(
        body([arc(12, 14, 8.7, 0, 180), Arc(12, 14, 8.7, 12.9, 180, 360)]),
        slash(),
    )
