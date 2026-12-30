"""The hexagon with a round hole."""
from softstone_icons.parts import *

LUCIDE = 'bolt'
CATEGORY = 'things'
TAGS = 'nut, screw, hardware, hexagon, metal'
STATUS = 'approved'


def draw():
    half = [(12, 23.56, 2.6), (1.5, 17.5, 2.6), (1.5, 6.5, 2.6), (12, .44, 2.6)]
    return Icon(body(mirror(half)), hole(round_form(12, 12, 4.4)))
