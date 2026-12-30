"""The closed book with three bars of sound on its cover."""
from softstone_icons.parts import *

LUCIDE = 'book-audio'
CATEGORY = 'writing'
TAGS = 'audiobook, listen, sound, podcast'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        [line((x, 9.5 - half), (x, 9.5 + half)) for x, half in ((8, 2.2), (12, 4.2), (16, 2.2))],
    )
