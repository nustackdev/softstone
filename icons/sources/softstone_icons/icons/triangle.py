"""A triangle with three soft points."""
from softstone_icons.parts import *

LUCIDE = 'triangle'
CATEGORY = 'status'
TAGS = 'shape, delta, up, geometry'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(12, 13.59, 27.4)))
