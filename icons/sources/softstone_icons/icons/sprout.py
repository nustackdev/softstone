"""Two leaves on a stem. Both sides of a leaf are one long bend from tip to tip."""
from softstone_icons.parts import *

LUCIDE = 'sprout'
CATEGORY = 'things'
TAGS = 'plant, grow, nature, seed'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1, 5.4, 1), (9.4, 4.4, (7.2, 7.2)), (12.6, 14, .4), (3, 15, (7.8, 7.4))]),
        body([(15.4, 2.4, (7.8, 7.2)), (23, 1, 1), (21.8, 11.4, (8, 8)), (11.4, 13.4, .4)]),
        line((12, 12.8), (12, 21.8), ink=True),
        line((5, 21.8), (19, 21.8)),
    )
