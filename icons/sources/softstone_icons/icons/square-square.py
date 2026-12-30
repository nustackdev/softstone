"""A square in a plain sheet. When filled it stays a ring: solid white is `square-stop`."""
from softstone_icons.parts import *

LUCIDE = 'square-square'
CATEGORY = 'status'
TAGS = 'nested, inside, center, frame'
STATUS = 'approved'


def draw():
    return Icon(square(), line(*box(7, 7, 17, 17, 1.6), closed=True))
