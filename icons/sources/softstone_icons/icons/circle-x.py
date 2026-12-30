"""An x in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-x'
CATEGORY = 'status'
TAGS = 'error, failed, close, cancel, remove'
STATUS = 'approved'


def draw():
    return Icon(circle(), x_mark(r=3.8))
