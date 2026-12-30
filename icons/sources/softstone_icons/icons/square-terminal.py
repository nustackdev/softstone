"""A prompt and a cursor in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-terminal'
CATEGORY = 'status'
TAGS = 'console, shell, command line, code'
STATUS = 'approved'


def draw():
    return Icon(square(), line((6.8, 6.8), (10.8, 10.8, 1.8), (6.8, 14.8)), line((12.6, 15.8), (17.2, 15.8)))
