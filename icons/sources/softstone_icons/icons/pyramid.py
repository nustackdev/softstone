"""Two sides of a pyramid that meet in the front edge."""
from softstone_icons.parts import *

LUCIDE = 'pyramid'
CATEGORY = 'things'
TAGS = 'shape, geometry, 3d, egypt'
STATUS = 'approved'
ALLOWED = {'thick': 'both sides and the front edge meet in the point', 'white': 'the two sides end narrow in the point'}


def draw():
    return Icon(
        body(blunt([(12, 24, 0), (1.1, 17, 2.4), (12, 0, 3), (22.9, 17, 2.4)], 0, 2.4, 2.6)),
        line((12, 2), (12, 21), filled=((12, 5.4), (12, 21.6))),
    )
