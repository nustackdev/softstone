"""A letter with an x in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'mail-x'
CATEGORY = 'people'
TAGS = 'failed, bounced, not sent, delete email'
STATUS = 'approved'


def draw():
    return Icon(envelope(12.4), clear(box(13, 14, 27, 27, 3.4, 0, 0, 0)),
                [line(*p.points, ink=True) for p in x_mark(18.6, 18.9, 2.7)])
