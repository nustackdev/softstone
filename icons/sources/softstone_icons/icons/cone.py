"""A cone seen a little from below: the back edge of its base shows."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'cone'
CATEGORY = 'things'
TAGS = 'shape, geometry, 3d, solid'
STATUS = 'approved'
CURVE = 'a round base seen from the side is an ellipse, with our curve it is a folded sheet'


def draw():
    base = Arc(12, 18, 10.2, 4.6, -14.72, 194.72)
    return Icon(
        body([(12, -.1, 3), base]),
        line(Arc(12, 18, 9.2, 3.6, 180, 360), filled=[Arc(12, 18, 8.4, 3.6, 212, 328)]),
    )
