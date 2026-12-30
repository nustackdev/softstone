"""The sign of division in a round body: a line between two dots."""
from softstone_icons.parts import *

LUCIDE = 'circle-divide'
CATEGORY = 'status'
TAGS = 'division, split, math, calculate'
STATUS = 'approved'


def draw():
    return Icon(circle(), minus_mark(r=4.6), dot(12, 7.4), dot(12, 16.6))
