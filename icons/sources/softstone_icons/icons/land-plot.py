"""A plot in two parts seen from above, a flag stands in it."""
from softstone_icons.parts import *

LUCIDE = 'land-plot'
CATEGORY = 'things'
TAGS = 'property, real estate, field, terrain, site'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, 8.6, 3), (23.8, 15.6, 2.4), (12, 22.8, 3), (.2, 15.6, 2.4)]),
        line((19.1, 12.8), (7.3, 19.9)),
        over(line((11, 2), (11, 11.4))), body([(10, 1.2, 1), (18.4, 4.6, 1.6), (10, 8.4, 1)]),
    )
