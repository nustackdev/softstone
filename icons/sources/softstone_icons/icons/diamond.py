"""A square on its point, all four corners alike."""
from softstone_icons.parts import *

LUCIDE = 'diamond'
CATEGORY = 'status'
TAGS = 'shape, rhombus, geometry, decision'
STATUS = 'approved'


def draw():
    return Icon(body([turn([(12, .1, 3.4)], 90 * k)[0] for k in range(4)]))
