"""Two sails on one mast over a hull."""
from softstone_icons.parts import *

LUCIDE = 'sailboat'
CATEGORY = 'things'
TAGS = 'boat, sailing, yacht, sea, regatta'
STATUS = 'approved'


def draw():
    left = [(4.8, 3.2, (5, 3.6)), (9.8, 3.2, .8), (9.8, 14.4, 1.2), (1.4, 14.4, 1.4)]
    right = [(11.8, 1.2, .8), (15.8, 1.2, (3, 7)), (22.8, 14.4, 1.6), (11.8, 14.4, 1.2)]
    return Icon(
        body(left, white=grow(left, -LINE, 1.4)), body(right, white=grow(right, -LINE, 1.4)),
        
        body(box(1.4, 16.4, 22.6, 22.7, 1.2, 1.2, 5.4, 5.4)),
    )
