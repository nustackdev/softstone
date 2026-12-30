"""A check in a seal with eight equal lobes, as in badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-check'
CATEGORY = 'status'
TAGS = 'verified, approved, certified, trusted'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(body(edge), check_mark(r=4.2))
