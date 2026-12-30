"""A hop cone: scales that lie over each other in tiers, hanging from its stalk."""
from softstone_icons.parts import *

LUCIDE = 'hop'
CATEGORY = 'things'
TAGS = 'beer, brewing, hops, plant, cone'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 1.2), (12, 5), ink=True),
        body(mirror([(12, 23.6, 3), (4, 19.4, 3.4), (1.9, 12.4, 3.4), (3.8, 3.2, (5.4, 5.4))])),
        line((3.8, 7.6), (7.8, 10.2, 1.4), (12, 7.2, 1.4), (16.2, 10.2, 1.4), (20.2, 7.6)),
        line((3, 11.8), (12, 16.8, 2), (21, 11.8)),
    )
