"""Off: the ring and the ticks of locate, struck through. As in heart-off the white runs along the upper side only."""
from softstone_icons.parts import *

LUCIDE = 'locate-off'
CATEGORY = 'things'
TAGS = 'no position, gps off, hidden'
STATUS = 'approved'


def draw():
    ticks = [line(*turn([(12, 1), (12, 5.4)], 90 * k), heavy=2.4) for k in range(4)]
    ring = line(*round_form(12, 12, 6.8), closed=True, heavy=2.4)
    return Icon(
        ring, ticks,
        clear([(0, 0), (24, 24), (26, 22), (2, -2)]),
        clear([(2, -2), (9.2, -2), (9.2, 5.2)]), clear([(26, 22), (18.8, 14.8), (26, 14.8)]),      # square ends
        line((2.6, 2.6), (21.4, 21.4), ink=True, heavy=2.4),
        sign=True,
    )
