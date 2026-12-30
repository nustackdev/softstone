"""A firm pair."""
from softstone_icons.parts import *

LUCIDE = 'brackets'
CATEGORY = 'code'
TAGS = 'array, list, square brackets, code'
STATUS = 'approved'


def draw():
    left = [(8.8, 2.6), (4, 2.6, 2.8), (4, 21.4, 2.8), (8.8, 21.4)]
    return Icon(line(*left), line(*turn(left, 180)), sign=True)
