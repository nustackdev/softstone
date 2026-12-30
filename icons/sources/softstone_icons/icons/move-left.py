"""A long shaft with one small head, left. The shaft and head of move-horizontal."""
from softstone_icons.parts import *

LUCIDE = 'move-left'
CATEGORY = 'arrows'
TAGS = 'shift, slide, back'
STATUS = 'approved'


def draw():
    return Icon(arrow(180, long=20.4, wing=5, bend=2.6), sign=True)
