"""A short slash inside a round body, rising to the right. It does not touch the edge: that is ban."""
from softstone_icons.parts import *

LUCIDE = 'circle-slash'
CATEGORY = 'status'
TAGS = 'empty, none, null, skipped'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((8.4, 15.6), (15.6, 8.4)))
