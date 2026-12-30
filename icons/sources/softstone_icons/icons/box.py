"""A cube: a lid as flat as that of layers, and two sides."""
from softstone_icons.parts import *

LUCIDE = 'box'
CATEGORY = 'code'
TAGS = 'cube, block, object, 3d'
STATUS = 'approved'


def draw():
    return Icon(
        body(blunt([(12, .4, 3.4), (22, 6, 2.6), (22, 18, 2.6), (12, 23.8, 0), (2, 18, 2.6), (2, 6, 2.6)], 3, 2, 2.6)),
        line((2.6, 6.6), (12, 11.9, 2), (21.4, 6.6)),
        line((12, 11.5), (12, 22.4)),
    )
