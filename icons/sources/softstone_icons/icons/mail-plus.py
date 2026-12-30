"""A letter with a plus."""
from softstone_icons.parts import *

LUCIDE = 'mail-plus'
CATEGORY = 'people'
TAGS = 'new email, compose, write'
STATUS = 'approved'


def draw():
    return Icon(envelope(12.4), clear(box(13, 14, 27, 27, 3.4, 0, 0, 0)),
                [line(*p.points, ink=True) for p in plus_mark(18.6, 19, 3.4)])
