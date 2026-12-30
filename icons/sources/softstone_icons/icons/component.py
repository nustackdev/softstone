"""Four tiles on their corners, the outer ones softer."""
from softstone_icons.parts import *

LUCIDE = 'component'
CATEGORY = 'code'
TAGS = 'parts, module, element, design system'
STATUS = 'approved'


def draw():
    d, r = 6.3, 4.9  # how far a tile stands from the middle, and half its diagonal
    tile = [(12, 12 - d - r, 2), (12 + r, 12 - d, 1.3), (12, 12 - d + r, 1.3), (12 - r, 12 - d, 1.3)]
    return Icon([body(turn(tile, 90 * k)) for k in range(4)])
