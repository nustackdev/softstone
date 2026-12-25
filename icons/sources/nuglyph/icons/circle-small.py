"""A true circle, smaller than `circle`: it is nothing but its shape."""
from nuglyph.icon import disc
from nuglyph.parts import *

LUCIDE = 'circle-small'
CATEGORY = 'status'
TAGS = 'dot, bullet, point, radio'
STATUS = 'approved'
CURVE = 'the icon is the shape itself'


def draw():
    return Icon(disc(12, 12, 7))
