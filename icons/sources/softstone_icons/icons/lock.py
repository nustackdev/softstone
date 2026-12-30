"""Shut: the shackle stands in the body.
The shoulders are smaller than FIRM: the shackle stands on a flat top."""
from softstone_icons.parts import *

LUCIDE = 'lock'
CATEGORY = 'code'
TAGS = 'private, secure, closed, password'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 10.5, 21, 22.7, 2.4, 2.4, 5.8, 5.8)),
        line((8, 11.5), (8, 2.1, (5, 4)), (16, 2.1, (4, 5)), (16, 11.5), ink=True),
        line((12, 14.8), (12, 18.6)),
    )
