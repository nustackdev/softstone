"""A small cursor, and the ring of ban at its foot."""
from softstone_icons.parts import *

LUCIDE = 'mouse-pointer-ban'
CATEGORY = 'layout'
TAGS = 'no select, forbidden, not allowed, cursor'
STATUS = 'approved'


def draw():
    shape = [(.9, .9, 1.6), (16.4, 6.9, 1.6), (9.4, 9.4, .8), (6.9, 16.4, 1.6)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    far = 5.4 * REACH / math.sqrt(2)
    ring = line(*round_form(16.4, 16.4, 5.4), closed=True, heavy=2.4)
    return Icon(
        body(shape, white=white), clear(round_form(16.4, 16.4, 8.2)), ring,
        line((16.4 - far, 16.4 - far), (16.4 + far, 16.4 + far), heavy=2.4),
    )
