"""Two slices of bread cut to a point, and cheese that hangs out between them."""
from softstone_icons.parts import *

LUCIDE = 'sandwich'
CATEGORY = 'life'
TAGS = 'food, lunch, toast, bread, snack'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.4, 5.4, 2), (12, .3, 4), (22.6, 5.4, 2), (22.6, 10.6, 1.4), (1.4, 10.6, 1.4)]),
        body(box(1.4, 16.2, 22.6, 22.8, 1, 1, 3, 3)),
        over(line((1.4, 13.4), (8.2, 13.4, 1.4), (12, 17.6, 1.6), (15.8, 13.4, 1.4), (22.6, 13.4))),
    )
