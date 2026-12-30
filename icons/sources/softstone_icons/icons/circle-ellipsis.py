"""Three dots in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-ellipsis'
CATEGORY = 'status'
TAGS = 'more, menu, options, actions'
STATUS = 'approved'


def draw():
    return Icon(circle(), [dot(x, 12, 1.4) for x in (7.5, 12, 16.5)])
