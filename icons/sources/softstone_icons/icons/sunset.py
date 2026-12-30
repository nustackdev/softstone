"""The half sun of sunrise, and the arrow comes down."""
from softstone_icons.parts import *

LUCIDE = 'sunset'
CATEGORY = 'things'
TAGS = 'evening, dusk, night, weather'
STATUS = 'approved'


def draw():
    rays = [(1.2, 16.8), (4.9, 16.8)], [(3, 8.8), (5.7, 11.5)], [(21, 8.8), (18.3, 11.5)], [(22.8, 16.8), (19.1, 16.8)]
    return Icon(
        body(box(6.8, 11.6, 17.2, 18.4, (6, 5.2), (5.2, 6), .85, .85)), opening(box(8.8, 15.8, 15.2, 20, 0)),
        line((1.6, 21.8), (22.4, 21.8)),
        line((12, 1.2), (12, 8.4)), line((7.4, 4.4), (12, 9, 2.4), (16.6, 4.4)),
        [line(*ray) for ray in rays],
    )
