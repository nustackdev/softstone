"""A line and a dot in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-alert'
CATEGORY = 'status'
TAGS = 'warning, error, attention, problem'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.6), (12, 13)), dot(12, 16.8))
