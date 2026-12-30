"""Off: the bottle with its cap under the slash. The level goes, it would run into the slash."""
from softstone_icons.parts import *

LUCIDE = 'milk-off'
CATEGORY = 'life'
TAGS = 'dairy free, lactose free, no milk, allergy'
STATUS = 'approved'


def draw():
    bottle = mirror([(5.4, 22.7, 4.4), (5.4, 10.6, 3), (8.4, 6.6, 2), (8.4, 1.3, .3)])
    return Icon(body(bottle), line((6.8, 2.3), (17.2, 2.3), ink=True),
                opening(box(7, 3.3, 11, 7, 0)), clear(box(15, 13, 24, 15.2, 0)), slash())
