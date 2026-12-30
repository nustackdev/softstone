"""A long block: the cube of box, stretched to one side."""
from softstone_icons.parts import *

LUCIDE = 'cuboid'
CATEGORY = 'things'
TAGS = 'shape, geometry, 3d, brick, block'
STATUS = 'approved'


def draw():
    return Icon(
        body(blunt([(14.6, .7, 2.4), (22.6, 6.2, 2.4), (22.6, 14.9, 2.4), (9.4, 23.8, 0),
                    (1.4, 17.8, 2.4), (1.4, 9.1, 2.4)], 3, 2, 2.6)),
        line((2, 9.6), (9.4, 14.7, 1.4), (22, 6.7)),
        line((9.4, 14.4), (9.4, 21.6)),
    )
