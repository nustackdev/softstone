"""A round candy with its swirl on a stick."""
from softstone_icons.parts import *

LUCIDE = 'lollipop'
CATEGORY = 'life'
TAGS = 'candy, sweet, sugar, treat'
STATUS = 'approved'
CURVE = 'the swirl turns all the way, with our curve it stops at every side'


def draw():
    x, y = 10.2, 10.2
    swirl = [arc(x + 2.1, y, 2.1, 180, 0), arc(x, y, 4.2, 0, -180), (x - 4.2, y + 2.4)]
    return Icon(
        body(wheel(x, y, 9.2)),
        line(*swirl),
        line((16, 16), (22, 22), ink=True),
    )
