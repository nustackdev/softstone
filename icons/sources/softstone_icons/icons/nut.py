"""An acorn: a broad cap with its stalk and the nut below."""
from softstone_icons.parts import *

LUCIDE = 'nut'
CATEGORY = 'things'
TAGS = 'acorn, food, seed, oak, squirrel'
STATUS = 'approved'


def nut():
    return [
        line((12, 1.2), (12, 4.4), ink=True),
        body(mirror([(12, 23.2, 1.2), (9, 21.8, 1.6), (4, 20.4, (3.4, 6.4)), (4, 10, .6)])),
        body(mirror([(1.4, 12, 2), (1.8, 3.2, (6.4, 7))])),
        seam((4, 13), (20, 13)),
    ]


def draw():
    return Icon(nut())
