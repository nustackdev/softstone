"""The a of softstone display with one bowl. One line draws it and runs on into the round that goes once about it."""
from softstone_icons.parts import *

LUCIDE = 'at-sign'
CATEGORY = 'people'
TAGS = 'email, mention, handle, address'
STATUS = 'approved'


def draw():
    return Icon(
        line((16, 16), (16, 7.5, .8), (7.5, 7.5, 4.2), (7.5, 16, 4.2), (21.5, 16, (3.6, 4.4)), (21.5, 2.5, (9, 9.5)),
             (2.5, 2.5, 9.5), (2.5, 21.5, 9.5), (17.8, 21.5), heavy=2.5),
        sign=True,
    )
