"""A cup with a handle and steam."""
from softstone_icons.parts import *

LUCIDE = 'coffee'
CATEGORY = 'life'
TAGS = 'cup, break, drink, tea'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(2, 8.4, 17.6, 22.2, 1.6, 1.6, 6, 6)),
        line((17, 11), (21.6, 11, 3), (21.6, 17, 3), (16.8, 17), ink=True),
        [line((x, 1.6), (x, 5.9)) for x in (5.25, 9.75, 14.25)],
    )
