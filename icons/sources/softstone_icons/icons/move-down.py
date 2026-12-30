"""A long shaft with one small head, down. The shaft and head of move-vertical."""
from softstone_icons.parts import *

LUCIDE = 'move-down'
CATEGORY = 'arrows'
TAGS = 'lower, reorder, shift'
STATUS = 'approved'


def draw():
    return Icon(arrow(90, long=20.4, wing=5, bend=2.6), sign=True)
