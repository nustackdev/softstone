"""A tall bin, its brim is the lid."""
from softstone_icons.parts import *

LUCIDE = 'trash-2'
CATEGORY = 'things'
TAGS = 'delete, remove, bin, garbage'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4, 4.6, 20, 22.7, .3, .3, 5.8, 5.8)),
        line((2, 5.6), (22, 5.6), ink=True),
        line((8.2, 5.6), (8.2, 2.1, 2.4), (15.8, 2.1, 2.4), (15.8, 5.6), ink=True),
        line((10, 10.4), (10, 17.8)),
        line((14, 10.4), (14, 17.8)),
    )
