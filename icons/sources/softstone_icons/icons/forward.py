"""An arrow to the right, low and wide, the mirror of `reply`."""
from softstone_icons.parts import *

LUCIDE = 'forward'
CATEGORY = 'people'
TAGS = 'send on, share, email, pass on'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 19), (2.5, 11.5, (7, 10.5)), (20.7, 11.5)),
        line((15.8, 5.8), (21.5, 11.5, 2.4), (15.8, 17.2)),
        sign=True,
    )
