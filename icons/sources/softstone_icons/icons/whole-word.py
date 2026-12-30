"""The a and the b of softstone display, held by one bracket."""
from softstone_icons.parts import *

LUCIDE = 'whole-word'
CATEGORY = 'writing'
TAGS = 'word, search, match, letters'
STATUS = 'approved'


def draw():
    return Icon(
        line((3.5, 7, 4.2), (10.4, 7, .8), (10.4, 15.4, .8), (3.5, 15.4, 4.2), closed=True, heavy=2.5),
        line((14.2, 7, .8), (21.1, 7, 4.2), (21.1, 15.4, 4.2), (14.2, 15.4, .8), closed=True, heavy=2.5),
        line((14.2, 2.2), (14.2, 11), filled=((14.45, 2.2), (14.45, 11)), heavy=2.5),
        line((2.4, 18.6), (2.4, 21.6, 2), (21.6, 21.6, 2), (21.6, 18.6), heavy=2.5),
        sign=True,
    )
