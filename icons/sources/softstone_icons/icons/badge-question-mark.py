"""The question mark of circle-question-mark in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-question-mark'
CATEGORY = 'status'
TAGS = 'help, unknown, unverified, support'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((8.6, 7.3), (15.1, 7.3, 2.7), (15.1, 10.5, 1.9), (12, 11.4, 1.2), (12, 13.6)),
        dot(12, 16.6),
    )
