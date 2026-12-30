"""A long shaft with one small head, up. The shaft and head of move-vertical."""
from softstone_icons.parts import *

LUCIDE = 'move-up'
CATEGORY = 'arrows'
TAGS = 'raise, reorder, shift'
STATUS = 'approved'


def draw():
    return Icon(arrow(270, long=20.4, wing=5, bend=2.6), sign=True)
