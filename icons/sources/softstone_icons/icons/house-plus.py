"""The house of house with a plus in the lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'house-plus'
CATEGORY = 'things'
TAGS = 'add home, new address, move in'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, 1, 3.8), (22.5, 9.9, 4), (22.5, 22.5, FIRM), (1.5, 22.5, FIRM), (1.5, 9.9, 4)]),
        line((8.1, 22.5), (8.1, 13, 2.8), (12, 13), filled=((8.1, 22.5), (8.1, 13, 2.8), (14.6, 13))),
        opening(box(9.1, 19, 14.9, 24, 0)),
        clear(box(13, 12, 27, 27, .8, 0, 0, 0)), badge('plus', 14, 14),
    )
