"""Three rows, each a dot and a line."""
from nuglyph.parts import *

LUCIDE = 'list'
CATEGORY = 'signs'
TAGS = 'items, bullets, rows'
STATUS = 'draft'


def draw():
    return Icon([(dot(3.4, y, 1.5), line((8, y), (21.5, y))) for y in (5, 12, 19)], sign=True)
