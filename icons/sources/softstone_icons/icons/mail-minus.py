"""A letter with a minus, in the clear corner of `mail-plus`."""
from softstone_icons.parts import *

LUCIDE = 'mail-minus'
CATEGORY = 'people'
TAGS = 'remove email, delete, unsubscribe'
STATUS = 'approved'


def draw():
    return Icon(envelope(12.4), clear(box(13, 14, 27, 27, 3.4, 0, 0, 0)), line((15.2, 19), (22, 19), ink=True))
