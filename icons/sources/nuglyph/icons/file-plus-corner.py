"""A page with a plus in its lower right corner."""
from nuglyph.parts import *

LUCIDE = 'file-plus-corner'
CATEGORY = 'files'
TAGS = 'new file, add page, create document'
STATUS = 'draft'


def draw():
    return Icon(page(), badge('plus'))
