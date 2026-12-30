"""Three cards of colour, fanned out from one pin."""
from softstone_icons.parts import *

LUCIDE = 'swatch-book'
CATEGORY = 'layout'
TAGS = 'colour, samples, palette, theme'
STATUS = 'approved'


def draw():
    card = box(1.5, 1.5, 11.5, 22.5, 2.6, 2.6, 0, 5)
    fan = [turn(card, k, 6.5, 17.5) for k in (90, 45, 0)]
    edge = (12.5, 1), (12.5, 22.5)
    return Icon(
        body(fan[0]), clear(fan[1]), seam(*turn(edge, 45, 6.5, 17.5)), body(fan[1]), clear(fan[2]), seam(*edge),
        clear(box(-5, 0, 6.5, 27, 0)), clear(box(-5, 22.5, 27, 30, 0)),
        body(fan[2]), dot(6.5, 17.5),
    )
