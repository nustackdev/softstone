"""An x in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-x'
CATEGORY = 'status'
TAGS = 'close, cancel, remove, error'
STATUS = 'approved'


def draw():
    return Icon(square(), x_mark(r=3.8))
