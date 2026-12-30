"""A plus in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-plus'
CATEGORY = 'status'
TAGS = 'add, new, create, insert'
STATUS = 'approved'


def draw():
    return Icon(circle(), plus_mark(r=4.6))
