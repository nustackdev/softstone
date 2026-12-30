"""The A and the a of softstone display on one line."""
from softstone_icons.parts import *

LUCIDE = 'case-sensitive'
CATEGORY = 'writing'
TAGS = 'capitals, letters, search, match case'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    return Icon(
        line((1.59, 22), (6.75, 5.15), (11.91, 22), heavy=2.5),
        line((6.75, 6), (6.75, 9.8), filled=((6.75, 6), (6.75, 10.4)), heavy=2.5),
        line((3.6, 15.7), (9.9, 15.7), heavy=2.5),
        clear(box(-3, -3, 16, 5, 0)),
        clear(box(-3, 19.2, 13, 27, 0)),
        line((14.6, 9.7, 4.2), (21.5, 9.7, .8), (21.5, 18.2, .8), (14.6, 18.2, 4.2), closed=True, heavy=2.5),
        sign=True,
    )
