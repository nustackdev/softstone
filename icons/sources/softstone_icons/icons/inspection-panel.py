"""A plate with a screw in each corner."""
from softstone_icons.parts import *

LUCIDE = 'inspection-panel'
CATEGORY = 'layout'
TAGS = 'cover, access, hatch, screws'
STATUS = 'approved'


def draw():
    return Icon(square(6), [dot(x, y) for x in (7, 17) for y in (7, 17)])
