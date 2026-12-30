"""A high shell with a plate line on each side. Below it, in one piece, the belly, two short legs
and a raised head."""
from softstone_icons.parts import *

LUCIDE = 'turtle'
CATEGORY = 'life'
TAGS = 'tortoise, slow, animal, shell'
STATUS = 'approved'


def draw():
    shell = [(1, 14.8, 1.6), (2.4, 4.4, (6.6, 5.6)), (14.4, 4.4, (5.6, 6.6)), (15.8, 14.8, 1.6)]
    belly = [(2.4, 13), (15.2, 13), (15.2, 21.6, 1.4), (9.7, 21.6, 1.4), (9.7, 19, .6), (8, 19, .6), (8, 21.6, 1.4),
             (2.4, 21.6, 1.4)]
    return Icon(
        body([(17.4, 8.4, 2.6), (23, 8.4, 2.6), (23, 18.9, (5, 4.6)), (14, 18.9), (14, 16.6), (17.4, 16.6, 1)],
             white=[(19.4, 10.4, .7), (21, 10.4, .7), (21, 16.4, 1), (19.4, 17.4, .5)]),
        clear(belly), body(belly),
        clear(shell), body(shell),
        line((5.8, 13.8), (6.6, 8.8), hinge=(1.4, 0)), line((11, 13.8), (10.2, 8.8), hinge=(1.4, 0)),
        seam((1, 15.6), (15, 15.6)),
    )
