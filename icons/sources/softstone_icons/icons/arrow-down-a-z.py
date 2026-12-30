"""An arrow down, beside it the A of softstone display over its Z, narrow.

Filled they are 2.4: thicker, the A has no white left."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-a-z'
CATEGORY = 'arrows'
TAGS = 'sort ascending, alphabetical, order, letters'
STATUS = 'approved'


def draw():
    letters = [
        line((15.3, 12), (16.8, 2.9, 1.4), (20.2, 2.9, 1.4), (21.7, 12)), line((16, 8.2), (21, 8.2)),
        clear(box(13, 11, 25, 13, 0)),
        line((15, 14.1), (21.1, 14.1, .5), (15.9, 21.1, .5), (22.2, 21.1)),
    ]
    for part in letters:
        part.more['heavy'] = 2.4
    return Icon(letters, arrow(90, x=7, y=12.1, long=20, wing=5, bend=2.6), sign=True)
