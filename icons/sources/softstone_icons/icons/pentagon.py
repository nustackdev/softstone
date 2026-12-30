"""Five equal corners, one of them on top."""
from softstone_icons.parts import *

LUCIDE = 'pentagon'
CATEGORY = 'status'
TAGS = 'shape, geometry, polygon, five'
STATUS = 'approved'


def draw():
    corner = [(12, .7, 2.6)]
    return Icon(body([turn(corner, 72 * k, 12, 12.5)[0] for k in range(5)]))
