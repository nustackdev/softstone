"""An open ring with four lines outside it."""
from softstone_icons.parts import *

LUCIDE = 'locate'
CATEGORY = 'things'
TAGS = 'my position, gps, find me, target'
STATUS = 'approved'


def draw():
    ticks = [line(*turn([(12, 1), (12, 5.4)], 90 * k), heavy=2.4) for k in range(4)]
    return Icon(line(*round_form(12, 12, 6.8), closed=True, heavy=2.4), ticks, sign=True)
