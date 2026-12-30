"""A shaft from corner to corner with one small head. The shaft and head of move-diagonal."""
from softstone_icons.parts import *

LUCIDE = 'move-down-left'
CATEGORY = 'arrows'
TAGS = 'shift, corner, drag'
STATUS = 'approved'


def draw():
    return Icon(arrow(135, long=25.6, wing=5, bend=2.6), sign=True)
