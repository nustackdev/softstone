"""The A of `case-sensitive` and the B of `bold` on one line."""
from softstone_icons.parts import *

LUCIDE = 'case-upper'
CATEGORY = 'writing'
TAGS = 'uppercase, capitals, text, font'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    return Icon(
        line((1.59, 22), (6.75, 5.15), (11.91, 22), heavy=2.5),
        line((6.75, 6), (6.75, 9.8), filled=((6.75, 6), (6.75, 10.4)), heavy=2.5),
        line((3.6, 15.7), (9.9, 15.7), heavy=2.5),
        clear(box(-3, -3, 16, 5, 0)), clear(box(-3, 19.2, 13, 27, 0)),
        line((14.8, 11.6), (20.2, 11.6, (2.6, 2.2)), (20.2, 6, (2.2, 2.6)), (14.8, 6, .6), (14.8, 18.2, .6),
             (21.4, 18.2, (3, 2.4)), (21.4, 11.6, (2.4, 3)), (14.8, 11.6), heavy=2.5),
        sign=True,
    )
