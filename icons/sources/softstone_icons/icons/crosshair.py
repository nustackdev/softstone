"""A ring and four ticks that cross it. Lucide keeps them inside, but then our ring is a tile with notches. All of it is
2.4 when filled, or the ticks are stumps."""
from softstone_icons.parts import *

LUCIDE = 'crosshair'
CATEGORY = 'status'
TAGS = 'aim, target, focus, locate'
STATUS = 'approved'


def draw():
    ticks = [line(*turn([(12, 1), (12, 8)], 90 * k), heavy=2.4) for k in range(4)]
    return Icon(line(*round_form(12, 12, 8), closed=True, heavy=2.4), ticks, sign=True)
