"""A round body and one bent hand."""
from softstone_icons.parts import *

LUCIDE = 'clock'
CATEGORY = 'people'
TAGS = 'time, hour, recent, history'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (16.6, 15.4)))
