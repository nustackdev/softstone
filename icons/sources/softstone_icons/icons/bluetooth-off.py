"""Off: the slash takes the place of the long slant of the rune. The lower half leans on it, the upper bow is free."""
from softstone_icons.parts import *

LUCIDE = 'bluetooth-off'
CATEGORY = 'code'
TAGS = 'wireless, unpaired, disconnected, no connection'
STATUS = 'approved'
ALLOWED = {'thick': 'both slants cross the stem in one point'}


def draw():
    rune = [(6.2, 6.2), (17.2, 17.2, 1.5), (12, 22.4, 1.7), (12, 1.6, 1.7), (17.2, 6.8, 1.5), (6.2, 17.8)]
    return Icon(line(*rune, heavy=2.4), clear([(0, 0), (24, 24), (26.1, 21.9), (2.1, -2.1)]),
                clear(box(10.4, 7, 13.35, 10, 0)),
                line((2.6, 2.6), (21.4, 21.4), heavy=2.4), sign=True)
