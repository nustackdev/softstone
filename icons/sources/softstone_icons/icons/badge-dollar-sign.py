"""The dollar of receipt in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-dollar-sign'
CATEGORY = 'status'
TAGS = 'price, money, paid, offer'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    s = [(15.9, 8.3), (8.3, 8.3, (3.2, 1.9)), (8.3, 12, (1.9, 3.2)), (15.7, 12, (3.2, 1.9)),
         (15.7, 15.7, (1.9, 3.2)), (8, 15.7)]
    return Icon(body(edge), line(*s), line((12, 5.9), (12, 8.3)), line((12, 15.7), (12, 18.1)))
