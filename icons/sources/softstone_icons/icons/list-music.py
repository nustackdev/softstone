"""Three rows that make room for a note."""
from softstone_icons.parts import *

LUCIDE = 'list-music'
CATEGORY = 'signs'
TAGS = 'playlist, songs, queue, audio'
STATUS = 'approved'


def draw():
    parts = ([line((2.5, y), (x, y)) for y, x in ((5, 15.4), (12, 10.4), (19, 10.4))]
             + [line((20.5, 4), (20.5, 17.8), filled=((20.3, 4), (20.3, 17.8)))])
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(body(box(13.5, 14.7, 21.5, 22.1, (3.7, 4), 0, (3.7, 4), (4, 3.7))), parts, sign=True)
