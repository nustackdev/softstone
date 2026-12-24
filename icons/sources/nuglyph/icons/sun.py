"""A round body and eight rays, all lines."""
from nuglyph.parts import *

LUCIDE = 'sun'
CATEGORY = 'things'
TAGS = 'light mode, day, bright, weather'
STATUS = 'draft'


def draw():
    rays = [turn([(12, 1.2), (12, 3.8)], 45 * k) for k in range(8)]
    return Icon(body(round_form(12, 12, 5.2)), [line(*r) for r in rays])
