"""A tack that stands: a cap, a neck that flares, a needle."""
from softstone_icons.parts import *

LUCIDE = 'pin'
CATEGORY = 'things'
TAGS = 'fix, keep, attach, thumbtack'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(3.6, 17, 1.4), (3.6, 13.4, 2), (7.6, 10.6, (2.4, 3)), (7.6, 1.5, .3)])),
        line((5.6, 2.5), (18.4, 2.5), ink=True),
        line((12, 16), (12, 22.8), ink=True),
    )
