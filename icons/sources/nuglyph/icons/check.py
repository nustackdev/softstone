"""The bend sits low, the long arm leans."""
from nuglyph.parts import *

LUCIDE = 'check'
CATEGORY = 'signs'
TAGS = 'done, yes, ok, confirm, accept'
STATUS = 'draft'


def draw():
    return Icon(line((3, 12.8), (9.4, 19, 3), (21, 5.9)), sign=True)
