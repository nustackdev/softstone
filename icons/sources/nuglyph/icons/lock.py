"""Shut: the shackle stands in the body."""
from nuglyph.parts import *

LUCIDE = 'lock'
CATEGORY = 'code'
TAGS = 'private, secure, closed, password'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 10.5, 21, 22.7, FIRM, FIRM, 5.8, 5.8)),
        line((7.8, 11.5), (7.8, 2.1, (5, 4.2)), (16.2, 2.1, (4.2, 5)), (16.2, 11.5), ink=True),
        line((12, 14.8), (12, 18.6)),
    )
