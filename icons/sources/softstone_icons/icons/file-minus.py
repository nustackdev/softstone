"""A page with a minus."""
from nuglyph.parts import *

LUCIDE = 'file-minus'
CATEGORY = 'files'
TAGS = 'remove page, delete document, less'
STATUS = 'approved'


def draw():
    return Icon(page(), minus_mark(12, 15.4, 3.6))
