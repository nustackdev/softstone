"""One bend and the same bend turned: a sheet and the edge of the one behind it."""
from softstone_icons.parts import *

LUCIDE = 'copy'
CATEGORY = 'files'
TAGS = 'duplicate, clone, clipboard'
STATUS = 'approved'


def draw():
    return Icon(body(box(5.5, 5.5, 22.5, 22.5, FIRM, FIRM, BIG, FIRM)), line((2.5, 17), (2.5, 2.5, 5.6), (17, 2.5)))
