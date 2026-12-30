"""The A of softstone display, and a check that starts at its foot."""
from softstone_icons.parts import *

LUCIDE = 'spell-check'
CATEGORY = 'writing'
TAGS = 'spelling, proofread, grammar, correct'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    return Icon(
        line((1.3, 19.4), (7.5, .6), (13.7, 19.4), heavy=2.6), line((7.5, 1.6), (7.5, 6), heavy=2.6),
        line((3.6, 12.2), (11.4, 12.2), heavy=2.6),
        clear(box(-3, -3, 16, 1.6, 0)), clear(box(-3, 16.6, 16, 27, 0)),
        line((11.4, 18.9), (14.5, 21.9, 1.6), (22.2, 13.6), heavy=2.6),
        sign=True,
    )
