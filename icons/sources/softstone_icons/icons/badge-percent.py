"""A percent sign in the seal of badge. Its rings are dots, there is no room for a hole."""
from softstone_icons.parts import *

LUCIDE = 'badge-percent'
CATEGORY = 'status'
TAGS = 'discount, sale, offer, deal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(body(edge), line((15.8, 8.2), (8.2, 15.8)), dot(8.9, 9.1, 1.4), dot(15.1, 14.9, 1.4))
