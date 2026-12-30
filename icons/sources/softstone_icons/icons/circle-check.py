"""A check in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-check'
CATEGORY = 'status'
TAGS = 'done, success, ok, complete'
STATUS = 'approved'


def draw():
    return Icon(circle(), check_mark(r=4.6))
