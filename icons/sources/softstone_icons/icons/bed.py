"""A bed from the side: headboard, pillow, blanket and two feet."""
from softstone_icons.parts import *

LUCIDE = 'bed'
CATEGORY = 'life'
TAGS = 'sleep, hotel, room, rest, furniture'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.2, 8, 22.8, 18, .6, 5, .6, .6)),
        line((2.2, 3.6), (2.2, 20.8), ink=True),
        line((21.8, 16), (21.8, 20.8), ink=True),
        line((8.4, 8), (8.4, 18), hinge=(0, 2.4)),
    )
