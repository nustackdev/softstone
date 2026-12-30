"""The slash of `circle-slash` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-slash'
CATEGORY = 'status'
TAGS = 'empty, none, divide, command'
STATUS = 'approved'


def draw():
    return Icon(square(), line((8.4, 15.6), (15.6, 8.4)))
