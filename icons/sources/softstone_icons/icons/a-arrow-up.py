"""The A of `case-sensitive`, and an arrow up as high as the letter."""
from softstone_icons.parts import *

LUCIDE = 'a-arrow-up'
CATEGORY = 'writing'
TAGS = 'larger text, increase font size, grow'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    sign = arrow(270, x=18, y=12.1, long=14.2, wing=4.2, bend=1.8)
    for part in sign:
        part.more['heavy'] = 2.5
    return Icon(
        line((1.59, 22), (6.75, 5.15), (11.91, 22), heavy=2.5),
        line((6.75, 6), (6.75, 9.8), filled=((6.75, 6), (6.75, 10.4)), heavy=2.5),
        line((3.6, 15.7), (9.9, 15.7), heavy=2.5),
        clear(box(-3, -3, 16, 5, 0)), clear(box(-3, 19.2, 13, 27, 0)),
        sign, sign=True,
    )
