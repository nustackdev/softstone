"""A triangle with a right angle, firm where it stands and soft in both points."""
from softstone_icons.parts import *

LUCIDE = 'triangle-right'
CATEGORY = 'status'
TAGS = 'right angle, geometry, slope, shape'
STATUS = 'approved'


def draw():
    return Icon(body([(22.5, -1, 7), (22.5, 21, FIRM), (-1.4, 21, 7)]))
