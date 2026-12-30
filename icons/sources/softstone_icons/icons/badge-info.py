"""The dot and the line of info in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-info'
CATEGORY = 'status'
TAGS = 'information, about, details, notice'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(body(edge), dot(12, 7.2), line((12, 11), (12, 17.4)))
