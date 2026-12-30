"""Off: the bubble of `message-square`, struck through. As in heart-off the lower part leans on the slash, the white
runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'message-square-off'
CATEGORY = 'people'
TAGS = 'mute, disabled, no comments, silent'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(
        bubble,
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear(box(-1, 0, 3.5, 4.9, 0)),
        clear(box(19.8, 16.4, 24, 19.6, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
