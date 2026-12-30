"""One slant from corner to corner."""
from softstone_icons.parts import *

LUCIDE = 'slash'
CATEGORY = 'signs'
TAGS = 'divide, or, path, separator'
STATUS = 'approved'


def draw():
    return Icon(line((2.6, 21.4), (21.4, 2.6)), sign=True)
