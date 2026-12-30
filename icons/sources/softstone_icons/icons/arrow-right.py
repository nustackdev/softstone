"""A shaft and a head that bends at the tip."""
from softstone_icons.parts import *

LUCIDE = 'arrow-right'
CATEGORY = 'arrows'
TAGS = 'next, forward, go, continue'
STATUS = 'approved'


def draw():
    return Icon(arrow(), sign=True)
