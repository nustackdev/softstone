"""The half sun of sunrise over two layers of haze."""
from softstone_icons.parts import *

LUCIDE = 'haze'
CATEGORY = 'things'
TAGS = 'fog, mist, smog, weather'
STATUS = 'approved'


def draw():
    rays = [(1.2, 12), (4.9, 12)], [(3, 4), (5.7, 6.7)], [(21, 4), (18.3, 6.7)], [(22.8, 12), (19.1, 12)]
    return Icon(
        body(box(6.8, 6.8, 17.2, 13.6, (6, 5.2), (5.2, 6), .85, .85)), opening(box(8.8, 11, 15.2, 15.2, 0)),
        line((1.6, 17.2), (22.4, 17.2)), line((1.6, 21.4), (22.4, 21.4)),
        line((12, 1), (12, 4.8)),
        [line(*ray) for ray in rays],
    )
