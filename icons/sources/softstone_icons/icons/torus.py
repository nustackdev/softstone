"""A ring seen a little from above, so its hole lies high and flat."""
from softstone_icons.parts import *

LUCIDE = 'torus'
CATEGORY = 'things'
TAGS = 'shape, geometry, 3d, ring, donut'
STATUS = 'approved'
CURVE = 'a ring seen from the side is an ellipse, with our curve it is a cushion'


def draw():
    return Icon(body(ellipse(12, 12, 11, 8.8)), hole(ellipse(12, 10.6, 4.8, 3)))
