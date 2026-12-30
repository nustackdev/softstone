"""Two squares without the part they share: two angles around a white middle."""
from softstone_icons.parts import *

LUCIDE = 'squares-exclude'
CATEGORY = 'status'
TAGS = 'xor, boolean, path, shape, difference'
STATUS = 'approved'


def draw():
    angle = [(1.5, 1.5, 3.4), (15.3, 1.5, 2.8), (15.3, 7.9, 2), (7.9, 7.9, .8), (7.9, 15.3, 2), (1.5, 15.3, 2.8)]
    return Icon(body(angle), body(turn(angle, 180)))
