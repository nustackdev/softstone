"""The corners of a frame around one round spot."""
from softstone_icons.parts import *

LUCIDE = 'focus'
CATEGORY = 'layout'
TAGS = 'centre, aim, concentrate, viewfinder'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 4, 3.4), body(round_form(12, 12, 3.7)), sign=True)
