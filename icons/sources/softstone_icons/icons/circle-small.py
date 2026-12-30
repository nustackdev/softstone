"""A true circle, smaller than `circle`: it is nothing but its shape."""
from softstone_icons.icon import disc
from softstone_icons.parts import *

LUCIDE = 'circle-small'
CATEGORY = 'status'
TAGS = 'dot, bullet, point, radio'
STATUS = 'approved'
CURVE = 'the icon is the shape itself'


def draw():
    return Icon(disc(12, 12, 7))
