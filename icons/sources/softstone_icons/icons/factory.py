"""A chimney, a saw roof with two teeth, three windows."""
from softstone_icons.parts import *

LUCIDE = 'factory'
CATEGORY = 'things'
TAGS = 'industry, production, plant, manufacture'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 1.5, 2.6), (7.3, 1.5, 2.6), (7.3, 10.4, .8), (14.9, 5.4, 1.6), (14.9, 10.4, .8), (22.5, 5.4, 1.6),
              (22.5, 22.5, 5), (1.5, 22.5, FIRM)]),
        [dot(x, 16.6) for x in (7.2, 12, 16.8)],
    )
