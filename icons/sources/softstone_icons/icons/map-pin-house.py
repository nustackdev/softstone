"""The pin of map-pin-plus and a small house in front of it, with its door."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-house'
CATEGORY = 'things'
TAGS = 'home address, my place, delivery'
STATUS = 'approved'


def draw():
    return Icon(
        body(move(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))]), -1.8, 0)),
        hole(round_form(10.2, 9.8, 3.7)),
        opening([(10.2, 17), (12, 17), (12, 22), (10.2, 20.3)]),      # a square end beside the point
        over(body([(18.1, 13, 2.2), (23, 17.3, 2), (23, 22.8, 1.8), (13.2, 22.8, 1.8), (13.2, 17.3, 2)])),
        line((18.1, 19.4), (18.1, 22.8)),
    )
