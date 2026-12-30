"""Three tiers that step out, on a short trunk."""
from softstone_icons.parts import *

LUCIDE = 'tree-pine'
CATEGORY = 'things'
TAGS = 'forest, nature, christmas, fir'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.4, 19.4, 2.4), (6.4, 14.2, .7), (3.3, 13.2, 1.9), (8.3, 8.6, .7), (5.2, 7.6, 1.9),
                     (12, .4, 2.6)])),
        line((12, 18.4), (12, 22.8), ink=True),
    )
