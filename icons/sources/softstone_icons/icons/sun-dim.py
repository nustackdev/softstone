"""The body of sun and eight dots in place of the rays."""
from softstone_icons.parts import *

LUCIDE = 'sun-dim'
CATEGORY = 'things'
TAGS = 'low brightness, darker, weak light'
STATUS = 'approved'


def draw():
    dots = [turn([(12, 12 - (9 + .4 * (k % 2)))], 45 * k)[0] for k in range(8)]
    return Icon(body(round_form(12, 12, 4.8)), [dot(x, y) for x, y in dots])
