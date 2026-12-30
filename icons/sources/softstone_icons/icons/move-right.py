"""A long shaft with one small head, right. The shaft and head of move-horizontal."""
from softstone_icons.parts import *

LUCIDE = 'move-right'
CATEGORY = 'arrows'
TAGS = 'shift, slide, forward'
STATUS = 'approved'


def draw():
    return Icon(arrow(0, long=20.4, wing=5, bend=2.6), sign=True)
