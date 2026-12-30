"""Two bodies."""
from softstone_icons.parts import *

LUCIDE = 'pause'
CATEGORY = 'media'
TAGS = 'stop, wait, break'
STATUS = 'approved'


def draw():
    return Icon(body(box(3.5, 2, 10, 22, 2.6)), body(box(14, 2, 20.5, 22, 2.6)))
