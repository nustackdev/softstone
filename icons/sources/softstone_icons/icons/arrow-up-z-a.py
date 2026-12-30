"""An arrow up, beside it the Z of softstone display over its A, narrow.

Filled they are 2.4: thicker, the A has no white left."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-z-a'
CATEGORY = 'arrows'
TAGS = 'sort ascending, reverse alphabetical, order, letters'
STATUS = 'approved'


def draw():
    letters = [
        line((15.3, 23.2), (16.8, 14.1, 1.4), (20.2, 14.1, 1.4), (21.7, 23.2)), line((16, 19.4), (21, 19.4)),
        clear(box(13, 22.2, 25, 24.2, 0)),
        line((15, 2.9), (21.1, 2.9, .5), (15.9, 9.9, .5), (22.2, 9.9)),
    ]
    for part in letters:
        part.more['heavy'] = 2.4
    return Icon(letters, arrow(270, x=7, y=11.9, long=20, wing=5, bend=2.6), sign=True)
