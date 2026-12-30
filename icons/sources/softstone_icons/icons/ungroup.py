"""Two tiles that stand apart, each on its own, and no frame around them."""
from softstone_icons.parts import *

LUCIDE = 'ungroup'
CATEGORY = 'layout'
TAGS = 'separate, apart, split, objects'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 2, 13, 10.5, 2.8)), body(box(11, 13.5, 22.5, 22, 2.8, 2.8, 3.8, 2.8)))
