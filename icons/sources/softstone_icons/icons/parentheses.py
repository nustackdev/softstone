"""A pair, each one long bend."""
from softstone_icons.parts import *

LUCIDE = 'parentheses'
CATEGORY = 'code'
TAGS = 'brackets, round, group, code, math'
STATUS = 'approved'


def draw():
    left = [(8.8, 1.9), (2.6, 12, 11.4), (8.8, 22.1)]
    return Icon(line(*left), line(*turn(left, 180)), sign=True)
