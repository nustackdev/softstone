"""The arrow, turned down."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down'
CATEGORY = 'arrows'
TAGS = 'bottom, lower, descend'
STATUS = 'approved'


def draw():
    return Icon(arrow(90), sign=True)
