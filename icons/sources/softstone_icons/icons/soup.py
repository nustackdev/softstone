"""A deep bowl on its foot with a spoon in it and steam above."""
from softstone_icons.parts import *

LUCIDE = 'soup'
CATEGORY = 'life'
TAGS = 'food, bowl, hot, dinner, meal, stew'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(4, 22.8, (7.6, 8.4)), (1.6, 11, 1.2)])),
        line((5.8, 21.8), (18.2, 21.8), ink=True),
        line((19.2, 11.6), (22, 4.4), ink=True),
        [line((x, 1.4), (x, 7.6), ink=True) for x in (5.5, 10, 14.5)],
    )
