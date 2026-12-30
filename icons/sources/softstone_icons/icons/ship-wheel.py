"""A ring with eight grips, a solid hub and its spokes."""
from softstone_icons.parts import *

LUCIDE = 'ship-wheel'
CATEGORY = 'things'
TAGS = 'helm, steering, captain, boat, rudder'
STATUS = 'approved'
CURVE = 'a helm turns, with our curve it is a tile with legs'


def draw():
    hub = dot(12, 12, ink=True)
    hub.points = wheel(12, 12, 2.6)
    return Icon(
        line(*wheel(12, 12, 6.9), closed=True, heavy=2.4), hub,
        [line(*turn([(12, 12), (12, 1.2)], 60 * k), heavy=2.4) for k in range(6)], sign=True,
    )
