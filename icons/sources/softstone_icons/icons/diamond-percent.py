"""A percent sign in a square on its point. Its slant is steep, so both dots stand where the diamond is wide."""
from softstone_icons.parts import *

LUCIDE = 'diamond-percent'
CATEGORY = 'status'
TAGS = 'discount, sale, offer, deal'
STATUS = 'approved'


def draw():
    return Icon(
        body([turn([(12, .1, 3.4)], 90 * k)[0] for k in range(4)]),
        line((14.1, 7.6), (9.9, 16.4)), dot(8.35, 10.65, 1.2), dot(15.65, 13.35, 1.2),
    )
