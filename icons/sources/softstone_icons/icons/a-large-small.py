"""The A of `case-sensitive`, and a small one on the same foot."""
from softstone_icons.parts import *

LUCIDE = 'a-large-small'
CATEGORY = 'writing'
TAGS = 'font size, text size, letters, typography'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    return Icon(
        line((1.59, 22), (6.75, 5.15), (11.91, 22), heavy=2.5),
        line((6.75, 6), (6.75, 9.8), filled=((6.75, 6), (6.75, 10.4)), heavy=2.5),
        line((3.6, 15.7), (9.9, 15.7), heavy=2.5),
        clear(box(-3, -3, 16, 5, 0)), clear(box(-3, 19.2, 13, 27, 0)),
        line((15.1, 20.6), (16.9, 11.1, 1), (20.1, 11.1, 1), (21.9, 20.6), heavy=2.4),
        line((15.8, 16.8), (21.2, 16.8), heavy=2.4),
        clear(box(12, 19.2, 25, 27, 0)),
        sign=True,
    )
