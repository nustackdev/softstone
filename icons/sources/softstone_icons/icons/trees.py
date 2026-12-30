"""A round tree beside a taller fir."""
from softstone_icons.parts import *

LUCIDE = 'trees'
CATEGORY = 'things'
TAGS = 'forest, nature, woods, park'
STATUS = 'approved'


def draw():
    return Icon(
        line((16.8, 18), (16.8, 22.8), ink=True),
        body(mirror([(10.3, 19.4, 2.2), (13.4, 13, .7), (11.5, 12, 1.6), (16.8, 0, 3)], 16.8)),
        line((5.2, 17), (5.2, 22.8), ink=True),
        body([(2, 7.4, (5.4, 3.2)), (8.4, 7.4, (3.2, 5.4)), (9.6, 18, (5, 4.4)), (.8, 18, (4.4, 5))]),
    )
