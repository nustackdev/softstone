"""Off: the heart, struck through. As in shield-off the lower part leans on the slash, the white runs along its upper
side only. It stands a little higher than heart, so its cleft stays whole."""
from softstone_icons.parts import *

LUCIDE = 'heart-off'
CATEGORY = 'things'
TAGS = 'unlike, dislike, remove, favourite'
STATUS = 'approved'


def draw():
    return Icon(
        body(move(mirror([
            (12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9),
        ]), 0, -1.5)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear([(-2, -2), (11, -2), (4.5, 4.5), (4.7, 4.7), (-2, 4.7)]),      # square ends beside the slash
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
