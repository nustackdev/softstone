"""The A of softstone display over the line of `underline`."""
from softstone_icons.parts import *

LUCIDE = 'baseline'
CATEGORY = 'writing'
TAGS = 'text colour, font, letter, format'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    return Icon(
        line((5.8, 20.4), (12, 1.6), (18.2, 20.4), heavy=2.6), line((12, 2.6), (12, 7), heavy=2.6),
        line((8.1, 13), (15.9, 13), heavy=2.6),
        clear(box(3, -3, 21, 2.6, 0)), clear(box(3, 17.5, 21, 27, 0)),
        line((3, 21.5), (21, 21.5)),
        sign=True,
    )
