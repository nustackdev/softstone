"""The arrow, turned up."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up'
CATEGORY = 'arrows'
TAGS = 'send, top, raise'
STATUS = 'approved'


def draw():
    return Icon(arrow(270), sign=True)
