"""Off: the bubble of `message-circle`, struck through. As in heart-off the lower part leans on the slash, the white
runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-off'
CATEGORY = 'people'
TAGS = 'mute, disabled, no comments, silent'
STATUS = 'approved'


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    return Icon(
        bubble,
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear(box(-1, 0, 3.9, 5.3, 0)),
        clear(box(19, 15.4, 24, 19.6, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
