"""The line and the dot of circle-alert in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-alert'
CATEGORY = 'status'
TAGS = 'warning, attention, problem, notice'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(body(edge), line((12, 6.6), (12, 13)), dot(12, 16.8))
