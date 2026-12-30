"""An x in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-x'
CATEGORY = 'status'
TAGS = 'unverified, rejected, invalid, denied'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(body(edge), x_mark(r=3.6))
