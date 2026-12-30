"""The a and the b of softstone display on one line, as in `whole-word`."""
from softstone_icons.parts import *

LUCIDE = 'case-lower'
CATEGORY = 'writing'
TAGS = 'lowercase, small letters, text, font'
STATUS = 'approved'


def draw():
    return Icon(
        line((3, 9.7, 4.2), (9.9, 9.7, .8), (9.9, 18.2, .8), (3, 18.2, 4.2), closed=True, heavy=2.5),
        line((14.1, 9.7, .8), (21, 9.7, 4.2), (21, 18.2, 4.2), (14.1, 18.2, .8), closed=True, heavy=2.5),
        line((14.1, 4.9), (14.1, 13.7), filled=((14.35, 4.9), (14.35, 13.7)), heavy=2.5),
        sign=True,
    )
