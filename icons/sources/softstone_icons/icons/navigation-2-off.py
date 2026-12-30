"""Off: the arrow head of navigation-2, struck through. The lower part leans on the slash."""
from softstone_icons.parts import *

LUCIDE = 'navigation-2-off'
CATEGORY = 'things'
TAGS = 'no direction, gps off, no location'
STATUS = 'approved'
ALLOWED = {'white': 'the notch runs into the slash at a flat angle, the white of the foot ends in a wedge'}


def draw():
    shape = [(12, -1.2, 3), (22.4, 24.2, 3), (12, 18.4, 1.4), (1.6, 24.2, 3)]
    white = blunt(blunt(grow(shape, -LINE), 3, .6, .7), 1, .6, .7)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.6, 2.4)
    return Icon(
        body(shape, white=white),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear([(11.4, 11.4), (30, 11.4), (30, 30)]),        # the right side would end in a claw
        clear([(24, 15), (30, 22), (22, 30), (15, 24)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
