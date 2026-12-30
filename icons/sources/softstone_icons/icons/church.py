"""A steep gable between two low aisles, the cross stands on its top."""
from softstone_icons.parts import *

LUCIDE = 'church'
CATEGORY = 'things'
TAGS = 'chapel, religion, worship, wedding, faith'
STATUS = 'approved'


def draw():
    nave = mirror([(5, 22.7, .3), (5, 12.2, 1.8), (12, 5.8, 2.6)])
    return Icon(
        line((12, 1.2), (12, 9), ink=True), line((9, 3.8), (15, 3.8), ink=True),
        body([(1, 22.7, 1.6), (1, 16.2, 1.8), (8, 13, 0), (8, 22.7, 0)]),
        body([(16, 22.7, 0), (16, 13, 0), (23, 16.2, 1.8), (23, 22.7, 1.6)]),
        clear(nave), body(nave),
        line((9.6, 22.7), (9.6, 16.8, 1.8), (14.4, 16.8, 1.8), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
