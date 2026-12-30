"""The sign for a function in a plain sheet: a leaning stem that bends at both ends, and a bar."""
from softstone_icons.parts import *

LUCIDE = 'square-function'
CATEGORY = 'code'
TAGS = 'fx, formula, math, method, code'
STATUS = 'approved'


def draw():
    return Icon(
        square(),
        line((16.2, 6.2), (13, 6.2, 2.8), (11, 17.8, 2.8), (7.8, 17.8)),
        line((8.6, 11.2), (15.4, 11.2)),
    )
