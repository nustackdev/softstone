"""Three dots."""
from nuglyph.parts import *

LUCIDE = 'ellipsis'
CATEGORY = 'signs'
TAGS = 'more, menu, options, actions'
STATUS = 'draft'


def draw():
    return Icon([dot(x, 12, 1.7) for x in (4, 12, 20)], sign=True)
